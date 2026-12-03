"""Train the neural network with honest walk-forward testing.

    python -m trader.train

1. Walk-forward: train on the past, predict the next block of time, slide
   forward, repeat. Every prediction is made by a model that never saw that
   period. These "out-of-sample" predictions are saved for the backtester.
2. The same is done for plain logistic regression (your original one-neuron
   model), so you can see whether the bigger network actually helps.
3. A final model is trained on all history and saved for the live bot.
"""
import argparse
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from trader import config, nn
from trader.data import load_bars
from trader.features import (FEATURE_COLUMNS, SEQ_CHANNELS, add_target, make_features, make_sequences,
                             regularize)


def prepare(u, bars=None):
    """Bars -> features + targets, ready for training.

    target          1/0: did the next HORIZON_BARS return beat trading costs (classifier)
    fwd_ret_<h>     the actual return over the next h bars (think-ahead models)
    fwd_z_<h>       the same, divided by the volatility expected over h bars and
                    clipped, so the network learns "how many normal-sized moves"
                    rather than being swamped by a few wild hours
    """
    bars = load_bars(u) if bars is None else bars
    if u["asset_class"] == "crypto":
        bars = regularize(bars)
    df = make_features(bars, u["market_symbol"])
    df = add_target(df, config.HORIZON_BARS, config.round_trip_cost(u))
    g = df.groupby("symbol")["close"]
    for h in config.THINK_HORIZONS:
        df[f"fwd_ret_{h}"] = g.shift(-h) / df["close"] - 1
        df[f"fwd_z_{h}"] = (df[f"fwd_ret_{h}"] / (df["vol_24"] * np.sqrt(h))).clip(-4, 4)
        df[f"fwd_win_{h}"] = np.where(df[f"fwd_ret_{h}"].isna(), np.nan,
                                      (df[f"fwd_ret_{h}"] > config.round_trip_cost(u)).astype(float))
    return df.dropna(subset=FEATURE_COLUMNS).reset_index(drop=True)


def spearman(a, b):
    """Rank correlation: do bigger predicted moves come with bigger real moves?
    0 = no relation. In trading this is called the information coefficient (IC)."""
    return pd.Series(a).rank().corr(pd.Series(b).rank())


def auc(y, p):
    """Probability a random 'up' example scores higher than a random 'down' one.
    0.5 = no skill, 1.0 = perfect."""
    y = np.asarray(y)
    ranks = pd.Series(p).rank().to_numpy()
    n_pos, n_neg = y.sum(), len(y) - y.sum()
    if n_pos == 0 or n_neg == 0:
        return np.nan
    return (ranks[y == 1].sum() - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg)


def log_loss(y, p):
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))


@dataclass
class Recipe:
    """How to build a model. Walk-forward compares recipes side by side."""
    hidden: list = field(default_factory=lambda: list(config.HIDDEN_LAYERS))
    ensemble: int = config.ENSEMBLE_SIZE
    dropout: float = config.DROPOUT
    half_life_days: float = config.RECENCY_HALF_LIFE_DAYS
    kind: str = "classifier"   # "classifier": will the next day beat fees?
                               # "think_ahead": how much will it move over 1/3/7 days?
                               # "outlook": chance of beating fees over 1, 3 AND 7 days
    arch: str = "mlp"          # "mlp" (features only) or "pattern" (also reads the raw recent chart)
    epochs: int = config.EPOCHS
    patience: int = config.PATIENCE

    @property
    def target_columns(self):
        if self.kind == "classifier":
            return ["target"]
        prefix = "fwd_z" if self.kind == "think_ahead" else "fwd_win"
        return [f"{prefix}_{h}" for h in config.THINK_HORIZONS]

    @property
    def purge(self):
        return config.HORIZON_BARS if self.kind == "classifier" else max(config.THINK_HORIZONS)

    @property
    def loss(self):
        return "mse" if self.kind == "think_ahead" else "bce"


RECIPES = {
    "logistic": Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0),   # day-one model
    "mlp": Recipe(ensemble=1, dropout=0.0, half_life_days=0),                   # single network
    "ensemble": Recipe(),                                                       # 5 networks
    "think_ahead": Recipe(kind="think_ahead"),                                  # how much, 1/3/7 days
    "outlook": Recipe(kind="outlook"),                                          # beat fees at 1/3/7 days?
    # Pattern-reading networks train slower, so fewer members and earlier stopping.
    "pattern": Recipe(arch="pattern", ensemble=3, epochs=30, patience=6),
    "pattern_think_ahead": Recipe(kind="think_ahead", arch="pattern", ensemble=3, epochs=30, patience=6),
}


def model_inputs(scaler, df, seq=None):
    """Network input for rows of df: the scaled feature vector, plus the recent-bar
    window (rows of `seq`, aligned with df) for pattern-reading networks."""
    X = scaler.transform(df[FEATURE_COLUMNS].to_numpy())
    return X if seq is None else (seq, X)


def score_rows(model, scaler, df, kind, u, seq=None):
    """The number the strategy acts on, for each row of features.
    classifier:  P(next-day return beats fees)
    think_ahead: expected return at DECISION_HORIZON minus round-trip cost
                 (positive = the move is expected to pay for the fees)."""
    X = model_inputs(scaler, df, seq)
    if kind == "classifier":
        return model.predict(X)
    if kind == "outlook":
        # Buy only when the outlook is good over every horizon: score = the weakest of them.
        return model.predict(X).min(axis=1)
    z = model.predict(X)
    k = config.THINK_HORIZONS.index(config.DECISION_HORIZON)
    expected = z[:, k] * df["vol_24"].to_numpy() * np.sqrt(config.DECISION_HORIZON)
    return expected - config.round_trip_cost(u)


def recency_weights(timestamps, half_life_days):
    """Newer examples count more: weight halves every `half_life_days`."""
    if not half_life_days:
        return None
    age_days = (timestamps.max() - timestamps).dt.total_seconds().to_numpy() / 86400
    return 0.5 ** (age_days / half_life_days)


def fit(train_df, recipe=None, seed=config.SEED, verbose=False, u=None, seq=None):
    """Fit scaler + network(s). The last 15% of the training period is held out
    for early stopping and for calibrating the buy/sell thresholds.
    Returns (model, scaler, calibration)."""
    recipe = recipe or Recipe()
    times = np.sort(train_df["timestamp"].unique())
    cut = times[int(len(times) * 0.85)]
    fit_part = train_df[train_df["timestamp"] < cut]
    val_part = train_df[train_df["timestamp"] >= cut]

    scaler = nn.Standardizer().fit(fit_part[FEATURE_COLUMNS].to_numpy())
    cols = recipe.target_columns
    squeeze = -1 if len(cols) == 1 else None
    use_seq = recipe.arch == "pattern"
    X = model_inputs(scaler, fit_part, seq[fit_part.index] if use_seq else None)
    Xv = model_inputs(scaler, val_part, seq[val_part.index] if use_seq else None)
    y, yv = fit_part[cols].to_numpy().squeeze(squeeze), val_part[cols].to_numpy().squeeze(squeeze)
    w = recency_weights(fit_part["timestamp"], recipe.half_life_days)
    loss, n_out = recipe.loss, len(cols)

    members = []
    for k in range(recipe.ensemble):
        if use_seq:
            m = nn.PatternNet(len(FEATURE_COLUMNS), len(SEQ_CHANNELS), recipe.hidden, seed=seed + k,
                              dropout=recipe.dropout, n_out=n_out, loss=loss)
        else:
            m = nn.MLP(len(FEATURE_COLUMNS), recipe.hidden, seed=seed + k, dropout=recipe.dropout,
                       n_out=n_out, loss=loss)
        nn.train(m, X, y, Xv, yv, epochs=recipe.epochs, batch_size=config.BATCH_SIZE,
                 lr=config.LEARNING_RATE, l2=config.L2, patience=recipe.patience, seed=seed + k,
                 verbose=verbose, sample_weight=w)
        members.append(m)
    model = members[0] if len(members) == 1 else nn.Ensemble(members)
    if recipe.kind == "think_ahead":
        return model, scaler, {"enter_threshold": config.EV_ENTER, "exit_threshold": config.EV_EXIT}
    val_scores = model.predict(Xv)
    return model, scaler, calibrate(val_scores if val_scores.ndim == 1 else val_scores.min(axis=1))


def calibrate(val_probs):
    """Turn 'buy when in the model's top X% most confident' into concrete
    thresholds, using predictions on held-out validation data."""
    return {
        "enter_threshold": float(np.quantile(val_probs, config.ENTER_QUANTILE)),
        "exit_threshold": float(np.quantile(val_probs, config.EXIT_QUANTILE)),
    }


def walk_forward(df, recipe, folds=config.WALK_FORWARD_FOLDS, start=config.WALK_FORWARD_START,
                 horizon=None, u=None, seq=None):
    """Returns (out-of-sample predictions, per-fold metrics)."""
    horizon = horizon or recipe.purge
    u = u or config.universe()
    if recipe.arch == "pattern" and seq is None:
        seq = make_sequences(df)
    times = np.sort(df["timestamp"].unique())
    edges = np.linspace(int(len(times) * start), len(times), folds + 1).astype(int)
    preds, rows = [], []
    for k in range(folds):
        # Purge: the last `horizon` bars before the test block have targets that
        # depend on prices INSIDE the test block. Training on them would leak.
        train_end = times[max(edges[k] - horizon, 1)]
        test_times = times[edges[k]:edges[k + 1]]
        train_df = df[(df["timestamp"] < train_end)].dropna(subset=recipe.target_columns)
        test_df = df[df["timestamp"].isin(test_times)].copy()

        model, scaler, calib = fit(train_df, recipe, seq=seq)
        test_df["p_up"] = score_rows(model, scaler, test_df, recipe.kind, u,
                                     seq[test_df.index] if recipe.arch == "pattern" else None)
        test_df["enter_thr"], test_df["exit_thr"] = calib["enter_threshold"], calib["exit_threshold"]
        test_df["fold"] = k
        preds.append(test_df)

        scored = test_df[test_df["target"].notna()]
        y, p = scored["target"].to_numpy(), scored["p_up"].to_numpy()
        base = y.mean()
        if recipe.kind != "classifier":
            h = config.DECISION_HORIZON
            s = test_df.dropna(subset=[f"fwd_ret_{h}"])
            beats = (s[f"fwd_ret_{h}"] > config.round_trip_cost(u)).astype(float).to_numpy()
            rows.append({
                "fold": k,
                "test_start": str(pd.Timestamp(test_times[0]).date()),
                "test_end": str(pd.Timestamp(test_times[-1]).date()),
                "ic": spearman(s["p_up"], s[f"fwd_ret_{h}"]),
                "auc": auc(beats, s["p_up"].to_numpy()),
                "pred_positive": (s["p_up"] > 0).mean(),
                "hit_rate_when_positive": beats[s["p_up"].to_numpy() > 0].mean() if (s["p_up"] > 0).any() else np.nan,
            })
            continue
        rows.append({
            "fold": k,
            "test_start": str(pd.Timestamp(test_times[0]).date()),
            "test_end": str(pd.Timestamp(test_times[-1]).date()),
            "base_rate": base,
            "accuracy": ((p > 0.5) == y).mean(),
            "always_no_acc": 1 - base,
            "auc": auc(y, p),
            "logloss": log_loss(y, p),
            "logloss_base": log_loss(y, np.full_like(p, train_df["target"].mean())),
        })
    return pd.concat(preds, ignore_index=True), pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--universe", default=config.UNIVERSE)
    parser.add_argument("--skip-walk-forward", action="store_true")
    parser.add_argument("--skip-final", action="store_true", help="only run walk-forward tests")
    parser.add_argument("--recipes", default=None,
                        help=f"comma-separated, from {list(RECIPES)}")
    args = parser.parse_args()

    u = config.universe(args.universe)
    args.recipes = args.recipes or ",".join(dict.fromkeys(["logistic", u.get("model", config.MODEL_RECIPE)]))
    df = prepare(u)
    print(f"{len(df)} rows, {df['symbol'].nunique()} symbols, "
          f"{df['timestamp'].min().date()} to {df['timestamp'].max().date()}")
    print(f"Target: next {config.HORIZON_BARS} bars return > {config.round_trip_cost(u):.2%} "
          f"(round-trip cost). Base rate {df['target'].mean():.3f}")
    config.REPORT_DIR.mkdir(parents=True, exist_ok=True)
    config.MODEL_DIR.mkdir(parents=True, exist_ok=True)

    if not args.skip_walk_forward:
        pd.set_option("display.width", 140)
        for name in args.recipes.split(","):
            recipe = RECIPES[name]
            preds, metrics = walk_forward(df, recipe, u=u)
            preds[["timestamp", "symbol", "close", "low", "high", "vol_24", "mkt_sma_ratio_168", "future_ret", "target",
                   "p_up", "enter_thr", "exit_thr", "fold"]] \
                .to_csv(config.REPORT_DIR / f"{u['name']}_oos_{name}.csv", index=False)
            print(f"\nWalk-forward: {name} {recipe}")
            print(metrics.round(4).to_string(index=False))
            if "ic" in metrics:
                print(f"Mean AUC {metrics['auc'].mean():.4f}  (0.5 = coin flip)   "
                      f"IC {metrics['ic'].mean():+.4f}  (0 = no relation to real moves)")
            else:
                print(f"Mean AUC {metrics['auc'].mean():.4f}  (0.5 = coin flip)   "
                      f"log-loss {metrics['logloss'].mean():.4f} vs base {metrics['logloss_base'].mean():.4f}")

    if args.skip_final:
        return
    name = u.get("model", config.MODEL_RECIPE)
    recipe = RECIPES[name]
    print(f"\nTraining final '{name}' model on all history...")
    seq = make_sequences(df) if recipe.arch == "pattern" else None
    model, scaler, calib = fit(df.dropna(subset=recipe.target_columns), recipe, seq=seq)
    path = config.MODEL_DIR / f"{u['name']}.npz"
    nn.save(path, model, scaler, {
        "universe": u["name"], "features": FEATURE_COLUMNS, "recipe": name, "kind": recipe.kind,
        "arch": recipe.arch, "seq_channels": SEQ_CHANNELS,
        "horizon": config.HORIZON_BARS, "think_horizons": config.THINK_HORIZONS,
        "decision_horizon": config.DECISION_HORIZON, "hidden": recipe.hidden,
        "ensemble": recipe.ensemble, "trained_until": str(df["timestamp"].max()), **calib,
    })
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
