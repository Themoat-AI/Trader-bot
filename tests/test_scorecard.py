import numpy as np
import pandas as pd

from tests.conftest import make_bars
from trader.journal import Journal
from trader.scorecard import MIN_SAMPLES, scorecard, trust_from


def test_trust_rules():
    assert trust_from(3.0, 10) == 1.0                   # too few samples: neutral
    assert trust_from(0.0, MIN_SAMPLES) == 0.5           # unproven
    assert trust_from(-2.0, MIN_SAMPLES) == 0.25         # clearly worse than random
    assert trust_from(2.5, MIN_SAMPLES) == 1.0           # convincing


def _journal_with(tmp_path, bars, score_fn):
    j = Journal(tmp_path / "j.db", "test")
    for t in sorted(bars["timestamp"].unique())[:300]:
        snap = bars[bars["timestamp"] == t]
        for _, r in snap.iterrows():
            j.decision(r["symbol"], pd.Timestamp(t), r["close"], score_fn(r, t), False,
                       "BUY" if score_fn(r, t) > 0.5 else "HOLD", "", False)
    return j


def test_scorecard_detects_real_skill_and_no_skill(tmp_path):
    bars = make_bars(symbols=("A", "B", "C", "D"), n=400, seed=3)
    closes = bars.pivot(index="timestamp", columns="symbol", values="close")
    future = (closes.shift(-24) / closes - 1).stack().rename("f").reset_index()
    lookup = {(r.symbol, r.timestamp): r.f for r in future.itertuples()}

    # a "cheating" predictor that knows the future should score high IC
    j = _journal_with(tmp_path, bars, lambda r, t: 1 / (1 + np.exp(-100 * lookup.get((r["symbol"], t), 0))))
    good = scorecard(j.path, "test", bars, 24, 0.0)
    assert good["graded"] > MIN_SAMPLES and good["ic"] > 0.9 and good["trust"] == 1.0

    (tmp_path / "r").mkdir()
    rng = np.random.default_rng(0)
    j2 = _journal_with(tmp_path / "r", bars, lambda r, t: rng.random())
    bad = scorecard(j2.path, "test", bars, 24, 0.0)
    assert abs(bad["ic"]) < 0.1 and bad["trust"] < 0.75   # luck doesn't earn full trust
