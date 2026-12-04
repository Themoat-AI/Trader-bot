"""Portfolio backtester: replays the walk-forward predictions hour by hour.

    python -m trader.backtest                     # uses the MLP predictions
    python -m trader.backtest --model logistic    # compare with the 1-neuron model
    python -m trader.backtest --enter 0.65 --exit 0.5

Uses the exact same strategy.decide() and risk rules as the live bot, with
fees and slippage on every trade.
"""
import argparse
from dataclasses import dataclass, field, replace

import numpy as np
import pandas as pd

from trader import config
from trader.risk import RiskLimits, RiskState, limits_for, position_size
from trader.strategy import Params, decide, market_uptrend, params_for, threshold_mode


@dataclass
class Result:
    equity: pd.Series
    benchmark: pd.Series
    trades: pd.DataFrame
    exposure: pd.Series
    fees: float = 0.0
    metrics: dict = field(default_factory=dict)


def simulate(preds, u, params=Params(), limits=RiskLimits(), start_cash=100_000.0,
             use_calibrated_thresholds=True):
    close = preds.pivot(index="timestamp", columns="symbol", values="close").sort_index()
    # Bar highs/lows decide whether a limit order would have filled (close if unavailable).
    low = (preds.pivot(index="timestamp", columns="symbol", values="low") if "low" in preds else close).reindex(close.index)
    high = (preds.pivot(index="timestamp", columns="symbol", values="high") if "high" in preds else close).reindex(close.index)
    p_up = preds.pivot(index="timestamp", columns="symbol", values="p_up").reindex(close.index)
    vol = preds.pivot(index="timestamp", columns="symbol", values="vol_24").reindex(close.index)
    last_price = close.ffill()
    by_time = preds.groupby("timestamp")
    uptrend = (by_time["mkt_sma_ratio_168"].first().reindex(close.index).map(market_uptrend)
               if "mkt_sma_ratio_168" in preds else pd.Series(True, index=close.index))
    # Calibrated thresholds change per walk-forward fold; use them unless told otherwise.
    use_calibrated = use_calibrated_thresholds and "enter_thr" in preds
    if use_calibrated:
        thr = by_time[["enter_thr", "exit_thr"]].first().reindex(close.index)
    base_params, cache = params, {}
    symbols = list(close.columns)
    market_cost = u["fee"] + u["slippage"]   # charged on each side of a market order
    limit_orders = u.get("order_type") == "limit"
    maker = u.get("maker_fee", market_cost)

    cash, fees = start_cash, 0.0
    positions = {}   # symbol -> dict(qty, entry_price, basis, bars_held, entry_time)
    pending = {}     # symbol -> limit order placed last bar: dict(side, price, dollars, reason, time)
    unfilled = 0

    def close_position(s, price, fee_rate, reason, t):
        nonlocal cash, fees
        pos = positions.pop(s)
        gross = pos["qty"] * price
        fee = gross * fee_rate
        cash += gross - fee
        fees += fee
        trades.append({"symbol": s, "entry_time": pos["entry_time"], "exit_time": t,
                       "bars_held": pos["bars_held"], "entry_price": pos["entry_price"],
                       "exit_price": price, "pnl": gross - fee - pos["basis"],
                       "return": (gross - fee) / pos["basis"] - 1, "reason": reason})
    risk = RiskState(limits)
    equity_curve, exposure, trades = [], [], []

    for i, t in enumerate(close.index):
        prices = last_price.iloc[i]
        up = bool(uptrend.iat[i])
        if use_calibrated:
            key = (thr.iat[i, 0], thr.iat[i, 1])
            if key not in cache:
                cache[key] = replace(base_params, enter_threshold=key[0], exit_threshold=key[1])
            params = cache[key]
        # --- limit orders placed last bar: filled if this bar traded through the price ---
        for s, order in list(pending.items()):
            j = symbols.index(s)
            del pending[s]
            if order["side"] == "buy":
                cash += order["dollars"]                       # release the reserved cash
                if low.iat[i, j] <= order["price"]:
                    fee = order["dollars"] * maker
                    positions[s] = {"qty": (order["dollars"] - fee) / order["price"],
                                    "entry_price": order["price"], "basis": order["dollars"],
                                    "bars_held": 0, "entry_time": t}
                    cash -= order["dollars"]
                    fees += fee
                else:
                    unfilled += 1
            elif s in positions:
                if high.iat[i, j] >= order["price"]:
                    close_position(s, order["price"], maker, order["reason"], t)
                else:
                    unfilled += 1                              # still held; decided again below

        reserved = sum(o["dollars"] for o in pending.values())
        equity = cash + reserved + sum(pos["qty"] * prices[s] for s, pos in positions.items())
        risk.update(equity, t.date())

        # --- exits first, so freed cash can be reused this hour ---
        for s in list(positions):
            pos = positions[s]
            pos["bars_held"] += 1
            price, p = close.iat[i, symbols.index(s)], p_up.iat[i, symbols.index(s)]
            if np.isnan(price) or np.isnan(p):
                continue
            action, reason = decide(p, True, pos["bars_held"], pos["entry_price"], price, params, uptrend=up)
            if risk.killed:
                action, reason = "SELL", "max drawdown kill switch"
            if action == "SELL":
                urgent = reason in ("stop loss", "max drawdown kill switch")
                if limit_orders and not urgent:
                    pending[s] = {"side": "sell", "price": price, "dollars": 0.0, "reason": reason, "time": t}
                else:
                    close_position(s, price, market_cost, reason, t)

        # --- entries: most confident symbols first ---
        candidates = sorted((s for s in symbols if s not in positions and s not in pending),
                            key=lambda s: -np.nan_to_num(p_up.iat[i, symbols.index(s)], nan=-1))
        for s in candidates:
            j = symbols.index(s)
            price, p, v = close.iat[i, j], p_up.iat[i, j], vol.iat[i, j]
            if np.isnan(price) or np.isnan(p):
                continue
            if decide(p, False, params=params, uptrend=up)[0] != "BUY":
                break   # sorted by confidence, so nobody after this qualifies either
            open_buys = sum(o["side"] == "buy" for o in pending.values())
            allowed, _ = risk.can_open(equity, len(positions) + open_buys)
            if not allowed:
                break
            dollars = position_size(equity, cash, v, limits)
            if dollars < 10:
                continue
            if limit_orders:
                pending[s] = {"side": "buy", "price": price, "dollars": dollars, "reason": "", "time": t}
                cash -= dollars                                # reserved until filled or cancelled
                continue
            fee = dollars * market_cost
            positions[s] = {"qty": (dollars - fee) / price, "entry_price": price, "basis": dollars,
                            "bars_held": 0, "entry_time": t}
            cash -= dollars
            fees += fee

        held_value = sum(pos["qty"] * prices[s] for s, pos in positions.items())
        reserved = sum(o["dollars"] for o in pending.values())
        equity_curve.append(cash + reserved + held_value)
        exposure.append(held_value / equity_curve[-1])

    equity = pd.Series(equity_curve, index=close.index, name="strategy")
    growth = last_price.bfill() / last_price.bfill().iloc[0]
    benchmark = (growth.mean(axis=1) * start_cash).rename("buy_and_hold")
    result = Result(equity, benchmark, pd.DataFrame(trades), pd.Series(exposure, index=close.index), fees)
    result.metrics = metrics(result, u["bars_per_year"])
    result.metrics["unfilled_orders"] = unfilled
    return result


def shuffle_within_time(preds, seed):
    """Random-picks control: at every timestamp, hand the model's scores to the
    symbols in random order. Same number of trades, same timing, same rules —
    only the CHOICE of symbol is random. If the AI can't beat this, it's luck."""
    rng = np.random.default_rng(seed)
    out = preds.copy()
    out["p_up"] = out.groupby("timestamp")["p_up"].transform(lambda s: rng.permutation(s.to_numpy()))
    return out


def random_control(preds, u, params, limits, seeds=5, **kw):
    """Total returns of the same strategy fed shuffled predictions."""
    return [simulate(shuffle_within_time(preds, s), u, params, limits, **kw)
            .metrics["strategy_total_return"] for s in range(seeds)]


def curve_stats(equity, bars_per_year):
    r = equity.pct_change().dropna()
    years = len(equity) / bars_per_year
    sharpe = r.mean() / r.std() * np.sqrt(bars_per_year) if r.std() > 0 else 0.0
    return {
        "total_return": equity.iloc[-1] / equity.iloc[0] - 1,
        "cagr": (equity.iloc[-1] / equity.iloc[0]) ** (1 / years) - 1 if years > 0 else np.nan,
        "sharpe": sharpe,
        "max_drawdown": (equity / equity.cummax() - 1).min(),
    }


def metrics(res, bars_per_year):
    m = {f"strategy_{k}": v for k, v in curve_stats(res.equity, bars_per_year).items()}
    m.update({f"buy_hold_{k}": v for k, v in curve_stats(res.benchmark, bars_per_year).items()})
    t = res.trades
    m["trades"] = len(t)
    m["win_rate"] = (t["pnl"] > 0).mean() if len(t) else np.nan
    m["avg_trade_return"] = t["return"].mean() if len(t) else np.nan
    m["avg_bars_held"] = t["bars_held"].mean() if len(t) else np.nan
    m["time_in_market"] = (res.exposure > 0).mean()
    m["avg_exposure"] = res.exposure.mean()
    m["fees_paid"] = res.fees
    return m


def plot(res, path, title):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True,
                                   gridspec_kw={"height_ratios": [3, 1]})
    ax1.plot(res.equity.index, res.equity, label="Strategy", lw=1.5)
    ax1.plot(res.benchmark.index, res.benchmark, label="Buy & hold (equal weight)", lw=1, alpha=0.8)
    ax1.set_ylabel("Equity ($)")
    ax1.set_title(title)
    ax1.legend()
    ax1.grid(alpha=0.3)
    dd = res.equity / res.equity.cummax() - 1
    ax2.fill_between(dd.index, dd * 100, 0, alpha=0.4)
    ax2.set_ylabel("Drawdown (%)")
    ax2.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def print_metrics(m):
    pct = {"total_return", "cagr", "max_drawdown", "win_rate", "avg_trade_return",
           "time_in_market", "avg_exposure"}
    rows = [("", "Strategy", "Buy & hold")]
    for k in ("total_return", "cagr", "sharpe", "max_drawdown"):
        a, b = m[f"strategy_{k}"], m[f"buy_hold_{k}"]
        fmt = (lambda x: f"{x:8.2%}") if k in pct else (lambda x: f"{x:8.2f}")
        rows.append((k, fmt(a), fmt(b)))
    for k, a, b in rows:
        print(f"  {k:<16}{a:>10}{b:>12}")
    for k in ("trades", "unfilled_orders", "win_rate", "avg_trade_return", "avg_bars_held",
              "time_in_market", "avg_exposure", "fees_paid"):
        v = m[k]
        if isinstance(v, float) and np.isnan(v):
            s = "n/a"
        elif k in pct:
            s = f"{v:.2%}"
        elif k == "fees_paid":
            s = f"${v:,.0f}"
        else:
            s = f"{v:.1f}" if isinstance(v, float) else str(v)
        print(f"  {k:<16}{s:>10}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--universe", default=config.UNIVERSE)
    parser.add_argument("--model", default=None, help="which walk-forward predictions to replay "
                        "(a recipe name from trader/train.py; default: the market's model)")
    parser.add_argument("--enter", type=float, default=None,
                        help="fixed buy threshold (default: the model's calibrated one)")
    parser.add_argument("--exit", type=float, default=None)
    parser.add_argument("--no-random", action="store_true", help="skip the random-picks comparison")
    parser.add_argument("--skill-test", action="store_true",
                        help="turn off the daily-loss and drawdown stops so the whole period is traded "
                             "(shows the model's real skill; the live bot always keeps the stops)")
    args = parser.parse_args()

    u = config.universe(args.universe)
    args.model = args.model or u.get("model", config.MODEL_RECIPE)
    path = config.REPORT_DIR / f"{u['name']}_oos_{args.model}.csv"
    if not path.exists():
        raise SystemExit(f"{path} not found. Run: python -m trader.train --universe {u['name']}")
    preds = pd.read_csv(path)
    preds["timestamp"] = pd.to_datetime(preds["timestamp"], utc=True)

    fixed = args.enter is not None or threshold_mode(u) == "fixed"
    overrides = {k: v for k, v in (("enter_threshold", args.enter), ("exit_threshold", args.exit)) if v is not None}
    params = params_for({"kind": "think_ahead"} if args.model.startswith("think_ahead") else None, u, **overrides)
    limits = limits_for(u, **({"max_drawdown": 1.0, "max_daily_loss": 1.0} if args.skill_test else {}))
    res = simulate(preds, u, params, limits, use_calibrated_thresholds=not fixed)
    start, end = res.equity.index[0].date(), res.equity.index[-1].date()
    rule = (f"enter > {params.enter_threshold}, exit < {params.exit_threshold}" if fixed
            else f"calibrated: top {1 - config.ENTER_QUANTILE:.0%} to buy")
    print(f"Backtest {u['name']} / {args.model}  {start} to {end}  "
          f"({rule}, {u.get('order_type', 'market')} orders, round trip {config.round_trip_cost(u):.2%})")
    print_metrics(res.metrics)
    if not args.no_random:
        rand = random_control(preds, u, params, limits, use_calibrated_thresholds=not fixed)
        beats = sum(res.metrics["strategy_total_return"] > r for r in rand)
        print(f"  random picks    median {np.median(rand):+.2%}  (range {min(rand):+.2%} to {max(rand):+.2%})")
        print(f"  AI vs random    beats {beats} of {len(rand)} random runs")

    out = config.REPORT_DIR / f"{u['name']}_equity_{args.model}.png"
    plot(res, out, f"{u['name']} — {args.model} (out-of-sample, after costs)")
    if args.model == "ensemble":   # dashboard shows the chart under the old name
        plot(res, config.REPORT_DIR / f"{u['name']}_equity_mlp.png",
             f"{u['name']} — ensemble (out-of-sample, after costs)")
    res.trades.to_csv(config.REPORT_DIR / f"{u['name']}_trades_{args.model}.csv", index=False)
    print(f"Chart: {out}")


if __name__ == "__main__":
    main()
