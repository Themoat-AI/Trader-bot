"""The bot grades its own live predictions.

Every decision the bot logs has a score (P(beats fees), or expected gain for
think-ahead models). Once enough time has passed, we know what really happened.
The scorecard compares the two:

  ic        do higher scores come with better real returns? Measured across symbols
            at the same moment (rank correlation), averaged over time. 0 = no skill.
  hit_rate  of the coins it chose to BUY, how often did they actually beat fees?
  ic_t      how convincing that skill is (a t-statistic): ~0 = could be luck,
            2+ = unlikely to be luck. Accounts for overlapping outcomes.
  trust     a position-size multiplier: bet less while live skill is unproven or
            poor, full size once it has proven itself.

Backtests say what the model SHOULD do; the scorecard says what it IS doing.
"""
import sqlite3

import numpy as np
import pandas as pd

from trader import config

MIN_SAMPLES = 100        # graded predictions needed before trust changes from neutral
NEUTRAL_TRUST = 1.0


def graded_decisions(db_path, universe, bars, horizon):
    """Past decisions joined with what the price did over the next `horizon` bars."""
    db = sqlite3.connect(db_path)
    dec = pd.read_sql("SELECT symbol, bar_time, p_up, action FROM decisions WHERE universe=?",
                      db, params=(universe,))
    db.close()
    if dec.empty:
        return dec
    dec["bar_time"] = pd.to_datetime(dec["bar_time"], utc=True)
    dec = dec.drop_duplicates(["symbol", "bar_time"], keep="last")

    closes = bars[["symbol", "timestamp", "close"]].sort_values(["symbol", "timestamp"])
    closes["future_close"] = closes.groupby("symbol")["close"].shift(-horizon)
    graded = dec.merge(closes, left_on=["symbol", "bar_time"], right_on=["symbol", "timestamp"], how="inner")
    graded["realized"] = graded["future_close"] / graded["close"] - 1
    return graded.dropna(subset=["realized"])


def cross_sectional_ic(graded, horizon):
    """Average over time of the rank correlation between score and realized return
    across symbols, and its t-statistic. Ranking within each moment ignores what the
    whole market did, and works even if the score's scale changed (e.g. a new model).
    Outcomes `horizon` bars long overlap, so only ~1 in `horizon` is independent."""
    ics = []
    for _, g in graded.groupby("bar_time"):
        if len(g) >= 3 and g["p_up"].nunique() > 1:
            ics.append(g["p_up"].rank().corr(g["realized"].rank()))
    ics = np.array([x for x in ics if not np.isnan(x)])
    if len(ics) < 2:
        return (float(ics.mean()) if len(ics) else np.nan), 0.0
    if ics.std() == 0:                       # perfectly consistent: as convincing as it gets
        return float(ics.mean()), float(np.sign(ics.mean()) * 1e6)
    independent = max(len(ics) / horizon, 1.0)
    return float(ics.mean()), float(ics.mean() / ics.std() * np.sqrt(independent))


def trust_from(ic_t, n):
    """Position-size multiplier from how convincing live skill is:
    t <= -1 -> 0.25x (clearly worse than random), t = 0 -> 0.5x (unproven),
    t >= 2 -> 1.0x (unlikely to be luck). Neutral until MIN_SAMPLES are graded."""
    if n < MIN_SAMPLES or np.isnan(ic_t):
        return NEUTRAL_TRUST
    return float(np.clip(0.5 + 0.25 * ic_t, 0.25, 1.0))


def scorecard(db_path, universe, bars, horizon, cost):
    graded = graded_decisions(db_path, universe, bars, horizon)
    if graded.empty:
        return {"graded": 0, "ic": np.nan, "ic_t": np.nan, "buy_hit_rate": np.nan, "buys": 0,
                "trust": NEUTRAL_TRUST}
    buys = graded[graded["action"] == "BUY"]
    ic, ic_t = cross_sectional_ic(graded, horizon)
    return {
        "graded": len(graded),
        "ic": ic,
        "ic_t": ic_t,
        "buys": len(buys),
        "buy_hit_rate": float((buys["realized"] > cost).mean()) if len(buys) else np.nan,
        "trust": trust_from(ic_t, len(graded)),
    }


def evaluation_horizon(meta):
    return config.HORIZON_BARS if meta.get("kind", "classifier") == "classifier" else config.DECISION_HORIZON
