import numpy as np
import pandas as pd
import pytest

from trader.backtest import simulate
from trader.risk import RiskLimits
from trader.strategy import Params

U = {"fee": 0.0025, "slippage": 0.0, "bars_per_year": 8760}


def preds(prices, p):
    t = pd.date_range("2025-01-01", periods=len(prices), freq="1h", tz="UTC")
    return pd.DataFrame({"timestamp": t, "symbol": "BTC/USD", "close": prices, "p_up": p, "vol_24": 0.005})


def test_flat_price_round_trip_costs_two_fees():
    df = preds(np.full(20, 100.0), [0.9] + [0.1] * 19)
    res = simulate(df, U, Params(min_hold_bars=1), RiskLimits(position_pct=0.10))
    assert len(res.trades) == 1
    # $10,000 position, 0.25% in and 0.25% out
    assert res.equity.iloc[-1] == pytest.approx(100_000 - 25 - 9_975 * 0.0025, rel=1e-9)


def test_profits_when_price_rises_and_model_is_in():
    df = preds(np.linspace(100, 120, 30), [0.9] * 30)
    res = simulate(df, U, Params(max_hold_bars=100), RiskLimits(position_pct=0.10))
    assert res.metrics["strategy_total_return"] > 0.015


def test_no_trades_without_signal():
    df = preds(np.linspace(100, 50, 30), [0.3] * 30)
    res = simulate(df, U, Params(enter_threshold=0.6, exit_threshold=0.45))
    assert res.trades.empty and res.equity.iloc[-1] == 100_000
    assert res.metrics["buy_hold_total_return"] == pytest.approx(-0.5)


def test_stop_loss_limits_loss():
    prices = np.r_[100, 100, 90, 80, 70, 60]
    df = preds(prices, [0.9] * 6)
    res = simulate(df, U, Params(stop_loss=0.05), RiskLimits(position_pct=0.10))
    assert res.trades.iloc[0]["reason"] == "stop loss"
    assert res.trades.iloc[0]["exit_price"] == 90


def test_shuffle_keeps_scores_per_timestamp():
    from trader.backtest import shuffle_within_time
    t = pd.date_range("2025-01-01", periods=50, freq="1h", tz="UTC")
    df = pd.concat([pd.DataFrame({"timestamp": t, "symbol": s, "p_up": np.arange(50) + k * 100.0})
                    for k, s in enumerate("ABC")], ignore_index=True)
    sh = shuffle_within_time(df, seed=1)
    for ts, g in sh.groupby("timestamp"):
        assert sorted(g["p_up"]) == sorted(df[df["timestamp"] == ts]["p_up"])   # same scores, same time
    assert (sh["p_up"] != df["p_up"]).any()                                    # but moved between symbols


LIMIT_U = {"fee": 0.0025, "slippage": 0.0005, "order_type": "limit", "maker_fee": 0.0015, "bars_per_year": 8760}


def preds_hl(close, low, high, p):
    df = preds(np.asarray(close, float), p)
    df["low"], df["high"] = low, high
    return df


def test_limit_buy_fills_only_if_price_comes_back():
    # placed at 100 on bar 0; bar 1 never trades at or below 100 -> no fill
    df = preds_hl([100, 102, 103], [99, 101, 102], [101, 103, 104], [0.9, 0.1, 0.1])
    res = simulate(df, LIMIT_U, Params(min_hold_bars=1), RiskLimits(position_pct=0.10))
    assert res.trades.empty and res.metrics["unfilled_orders"] == 1
    assert res.equity.iloc[-1] == 100_000


def test_limit_round_trip_pays_maker_fee():
    # buy fills on bar 1 (low touches 100); limit sell placed bar 2 at 100 fills on bar 3
    df = preds_hl([100, 100, 100, 100, 100], [99] * 5, [101] * 5, [0.9, 0.9, 0.1, 0.1, 0.1])
    res = simulate(df, LIMIT_U, Params(min_hold_bars=1), RiskLimits(position_pct=0.10))
    assert len(res.trades) == 1
    assert res.equity.iloc[-1] == pytest.approx(100_000 - 15 - 9_985 * 0.0015, rel=1e-9)


def test_stop_loss_uses_market_order_even_in_limit_mode():
    df = preds_hl([100, 100, 90, 90], [99, 99, 89, 89], [101, 101, 91, 91], [0.9] * 4)
    res = simulate(df, LIMIT_U, Params(stop_loss=0.05), RiskLimits(position_pct=0.10))
    assert res.trades.iloc[0]["reason"] == "stop loss" and res.trades.iloc[0]["exit_price"] == 90
