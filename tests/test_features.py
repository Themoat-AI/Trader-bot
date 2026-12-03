import numpy as np
import pandas as pd

from tests.conftest import make_bars
from trader.features import FEATURE_COLUMNS, add_target, make_features, regularize


def test_no_lookahead(bars):
    """Features at time t must not change when we delete all data after t."""
    full = make_features(bars, "BTC/USD")
    cutoff = bars["timestamp"].sort_values().unique()[300]
    partial = make_features(bars[bars["timestamp"] <= cutoff], "BTC/USD")
    a = full[full["timestamp"] <= cutoff].reset_index(drop=True)[FEATURE_COLUMNS]
    b = partial.reset_index(drop=True)[FEATURE_COLUMNS]
    pd.testing.assert_frame_equal(a, b)


def test_features_exist_after_warmup(bars):
    df = make_features(bars, "BTC/USD").dropna(subset=FEATURE_COLUMNS)
    assert len(df) > 0
    assert set(FEATURE_COLUMNS) <= set(df.columns)
    assert np.isfinite(df[FEATURE_COLUMNS].to_numpy()).all()


def test_market_feature_matches_market_symbol(bars):
    df = make_features(bars, "BTC/USD").dropna(subset=FEATURE_COLUMNS)
    btc = df[df["symbol"] == "BTC/USD"]
    np.testing.assert_allclose(btc["mkt_ret_24"], btc["ret_24"])


def test_target_is_future_return(bars):
    df = add_target(make_features(bars, "BTC/USD"), horizon=24, hurdle=0.0)
    btc = df[df["symbol"] == "BTC/USD"].reset_index(drop=True)
    expected = btc["close"].iloc[24] / btc["close"].iloc[0] - 1
    assert np.isclose(btc["future_ret"].iloc[0], expected)
    assert btc["target"].iloc[-24:].isna().all()     # no future price -> no fake label
    assert btc["target"].iloc[0] == float(expected > 0)


def test_target_never_crosses_symbols(bars):
    df = add_target(make_features(bars, "BTC/USD"), horizon=5, hurdle=0.0)
    for _, g in df.groupby("symbol"):
        assert g["future_ret"].iloc[-5:].isna().all()


def test_regularize_fills_missing_hours():
    bars = make_bars(symbols=("BTC/USD",), n=50)
    gappy = bars.drop(index=[10, 11, 12])
    out = regularize(gappy)
    assert len(out) == 50
    assert out.loc[10, "close"] == out.loc[9, "close"]
    assert out.loc[10, "volume"] == 0


def test_regular_session_keeps_market_hours_only():
    from trader.data import regular_session
    t = pd.date_range("2026-11-23 00:00", periods=48, freq="1h", tz="UTC")   # Mon-Tue
    df = pd.DataFrame({"symbol": "SPY", "timestamp": t, "close": 1.0})
    ny_hours = regular_session(df)["timestamp"].dt.tz_convert("America/New_York").dt.hour
    assert sorted(ny_hours.unique()) == list(range(9, 16))
    assert len(regular_session(df)) == 14     # 7 bars x 2 days


def test_relative_strength_ranks_symbols_at_same_time(bars):
    df = make_features(bars, "BTC/USD").dropna(subset=FEATURE_COLUMNS)
    for _, g in df.groupby("timestamp"):
        assert set(g["rel_ret_24"].round(6)) <= {0.0, 0.5}     # 2 symbols: ranks 0.5/1.0 minus 0.5
        assert g.loc[g["ret_24"].idxmax(), "rel_ret_24"] == 0.5


def test_recency_weights_halve_each_half_life():
    from trader.train import recency_weights
    t = pd.Series(pd.to_datetime(["2025-01-01", "2025-07-01", "2025-12-28"], utc=True))
    w = recency_weights(t, half_life_days=361)
    assert np.isclose(w[0], 0.5) and np.isclose(w[2], 1.0)


def test_sequences_end_at_the_current_row_and_stay_within_symbol(bars):
    from trader.features import SEQ_CHANNELS, make_sequences
    df = make_features(bars, "BTC/USD").dropna(subset=FEATURE_COLUMNS).reset_index(drop=True)
    seq = make_sequences(df, length=10)
    assert seq.shape == (len(df), 10, len(SEQ_CHANNELS))
    i = 50
    np.testing.assert_allclose(seq[i, -1], df.loc[i, SEQ_CHANNELS].to_numpy(dtype=float), rtol=1e-5)
    np.testing.assert_allclose(seq[i, -2], df.loc[i - 1, SEQ_CHANNELS].to_numpy(dtype=float), rtol=1e-5)
    first_eth = df.index[df["symbol"] == "ETH/USD"][0]
    assert (seq[first_eth, :-1] == 0).all()        # no BTC history leaks into ETH's window


def test_sequences_have_no_lookahead(bars):
    from trader.features import make_sequences
    cutoff = bars["timestamp"].sort_values().unique()[300]
    full = make_features(bars, "BTC/USD")
    part = make_features(bars[bars["timestamp"] <= cutoff], "BTC/USD")
    sf, sp = make_sequences(full, 12), make_sequences(part, 12)
    keep = (full["timestamp"] <= cutoff).to_numpy()
    np.testing.assert_allclose(sf[keep], sp)
