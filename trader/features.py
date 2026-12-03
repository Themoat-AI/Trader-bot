"""Feature engineering — the ONE place features are computed.

Training, backtesting and the live bot all call make_features(), so they can
never disagree. Every feature at row t uses only data from row t or earlier.
"""
import numpy as np
import pandas as pd

FEATURE_COLUMNS = [
    "ret_1", "ret_6", "ret_24", "ret_72", "ret_168",
    "sma_ratio_24", "sma_ratio_168",
    "range_pos_168",
    "vol_24", "vol_ratio",
    "rsi_14", "volume_z",
    "rel_ret_24", "rel_ret_168",
    "hour_sin", "hour_cos",
    "mkt_ret_24", "mkt_sma_ratio_168", "mkt_vol_24",
]


# Raw recent-history channels for the pattern-reading network. Each is scaled by
# the asset's own volatility so a "big" move means the same for BTC and DOGE.
SEQ_LEN = 48
SEQ_CHANNELS = ["seq_ret", "seq_range", "seq_volume", "seq_rel"]


def regularize(bars, freq="1h"):
    """Fill missing hours so 'shift by 24 rows' really means 24 hours.

    Crypto sometimes has hours with no trades. We carry the last price forward
    and set volume to 0. Only used for 24/7 markets.
    """
    out = []
    for symbol, g in bars.groupby("symbol"):
        g = g.set_index("timestamp").sort_index()
        full = pd.date_range(g.index[0], g.index[-1], freq=freq)
        g = g.reindex(full)
        g["close"] = g["close"].ffill()
        for col in ("open", "high", "low"):
            g[col] = g[col].fillna(g["close"])
        g["volume"] = g["volume"].fillna(0.0)
        g["symbol"] = symbol
        out.append(g.rename_axis("timestamp").reset_index())
    return pd.concat(out, ignore_index=True)


def rsi(close, n=14):
    delta = close.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    rs = gain / loss.replace(0, np.nan)
    return (100 - 100 / (1 + rs)).fillna(100.0)


def _symbol_features(g):
    c = g["close"]
    log_ret = np.log(c).diff()
    f = pd.DataFrame(index=g.index)
    f["ret_1"] = c.pct_change()
    f["ret_6"] = c.pct_change(6)
    f["ret_24"] = c.pct_change(24)
    f["ret_72"] = c.pct_change(72)                            # 3-day momentum
    f["ret_168"] = c.pct_change(168)                          # 1-week momentum
    f["sma_ratio_24"] = c / c.rolling(24).mean() - 1
    f["sma_ratio_168"] = c / c.rolling(168).mean() - 1        # 168 hours = 1 week
    hi, lo = c.rolling(168).max(), c.rolling(168).min()
    f["range_pos_168"] = (c - lo) / (hi - lo).replace(0, np.nan) - 0.5   # -0.5 = weekly low, +0.5 = high
    f["vol_24"] = log_ret.rolling(24).std()
    f["vol_ratio"] = f["vol_24"] / log_ret.rolling(168).std()
    f["rsi_14"] = rsi(c) / 100 - 0.5                           # scale to -0.5..0.5
    v = np.log1p(g["volume"])
    f["volume_z"] = (v - v.rolling(168).mean()) / v.rolling(168).std()
    return f


def make_features(bars, market_symbol):
    """bars: columns symbol, timestamp, open, high, low, close, volume.

    Returns the bars plus one column per name in FEATURE_COLUMNS.
    Rows near the start of each symbol's history have NaN features (not enough
    past data yet); drop them with df.dropna(subset=FEATURE_COLUMNS).
    """
    df = bars.sort_values(["symbol", "timestamp"]).reset_index(drop=True)
    parts = [_symbol_features(g) for _, g in df.groupby("symbol", sort=False)]
    df = df.join(pd.concat(parts))

    # Relative strength: how this symbol's return ranks against the others at the
    # SAME moment (-0.5 = worst, +0.5 = best). Only uses data from that timestamp.
    for col in ("ret_24", "ret_168"):
        df[f"rel_{col}"] = df.groupby("timestamp")[col].rank(pct=True) - 0.5
        alone = df.groupby("timestamp")[col].transform("count") < 2
        df.loc[alone, f"rel_{col}"] = 0.0

    hour = df["timestamp"].dt.hour
    df["hour_sin"] = np.sin(2 * np.pi * hour / 24)
    df["hour_cos"] = np.cos(2 * np.pi * hour / 24)

    market = df.loc[df["symbol"] == market_symbol, ["timestamp", "ret_1", "ret_24", "sma_ratio_168", "vol_24"]]
    if market.empty:
        raise ValueError(f"Market symbol {market_symbol} missing from bars")
    market = market.rename(columns={"ret_1": "mkt_ret_1", "ret_24": "mkt_ret_24",
                                    "sma_ratio_168": "mkt_sma_ratio_168", "vol_24": "mkt_vol_24"})
    df = df.merge(market, on="timestamp", how="left")

    vol = df["vol_24"].replace(0, np.nan)
    df["seq_ret"] = (df["ret_1"] / vol).clip(-5, 5)
    df["seq_range"] = ((df["high"] - df["low"]) / df["close"] / vol).clip(0, 10) - 1
    df["seq_volume"] = df["volume_z"].clip(-5, 5)
    df["seq_rel"] = ((df["ret_1"] - df["mkt_ret_1"]) / vol).clip(-5, 5)

    df[FEATURE_COLUMNS] = df[FEATURE_COLUMNS].replace([np.inf, -np.inf], np.nan)
    return df.sort_values(["symbol", "timestamp"]).reset_index(drop=True)


def add_target(df, horizon, hurdle):
    """future_ret = return over the next `horizon` bars (this IS future data —
    it's the answer we're trying to predict, so it's only used for training/scoring).
    target = 1 if future_ret beats the `hurdle` (round-trip cost)."""
    df = df.copy()
    future_close = df.groupby("symbol")["close"].shift(-horizon)
    df["future_ret"] = future_close / df["close"] - 1
    df["target"] = np.where(df["future_ret"].isna(), np.nan, (df["future_ret"] > hurdle).astype(float))
    return df


def make_sequences(df, length=SEQ_LEN):
    """For every row, the last `length` bars of SEQ_CHANNELS for that symbol,
    ending at (and including) that row: shape (rows, length, channels).
    df must be sorted by symbol then time (as make_features returns it).
    Rows near the start of a symbol's history are zero-padded."""
    out = np.zeros((len(df), length, len(SEQ_CHANNELS)), dtype=np.float32)
    values = np.nan_to_num(df[SEQ_CHANNELS].to_numpy(dtype=np.float32))
    symbols = df["symbol"].to_numpy()
    starts = np.flatnonzero(np.r_[True, symbols[1:] != symbols[:-1]])
    ends = np.r_[starts[1:], len(df)]
    for a, b in zip(starts, ends):
        block = np.vstack([np.zeros((length - 1, values.shape[1]), np.float32), values[a:b]])
        windows = np.lib.stride_tricks.sliding_window_view(block, length, axis=0)   # (n, C, L)
        out[a:b] = windows.transpose(0, 2, 1)
    return out
