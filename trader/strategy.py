"""The trading rule — shared by the backtester and the live bot.

Because both call decide(), a strategy that works in the backtest is exactly
the strategy that runs live.
"""
from dataclasses import dataclass, replace

from trader import config


@dataclass
class Params:
    enter_threshold: float = config.ENTER_THRESHOLD
    exit_threshold: float = config.EXIT_THRESHOLD
    min_hold_bars: int = config.MIN_HOLD_BARS
    max_hold_bars: int = config.MAX_HOLD_BARS
    stop_loss: float = config.STOP_LOSS
    regime_filter: bool = config.REGIME_FILTER
    trend_exit: bool = False     # also SELL held positions when the market turns down


def params_for(meta=None, u=None, **overrides):
    """Strategy settings for a market and its trained model: the defaults, then
    the market's overrides from config, then (in quantile mode) the thresholds
    the model calibrated when it was trained."""
    p = Params(**{**(u or {}).get("strategy", {}), **overrides})
    if meta and meta.get("kind") == "think_ahead":
        # Think-ahead models score in "expected return minus fees", not probability.
        p = replace(p, enter_threshold=config.EV_ENTER, exit_threshold=config.EV_EXIT)
        return replace(p, **overrides)
    if threshold_mode(u) == "quantile" and meta and "enter_threshold" in meta:
        p = replace(p, enter_threshold=meta["enter_threshold"], exit_threshold=meta["exit_threshold"])
    return p


def threshold_mode(u=None):
    return (u or {}).get("threshold_mode", config.THRESHOLD_MODE)


def market_uptrend(mkt_sma_ratio_168):
    """The market (BTC or SPY) is above its 1-week average price."""
    return mkt_sma_ratio_168 is None or mkt_sma_ratio_168 != mkt_sma_ratio_168 or mkt_sma_ratio_168 > 0


def decide(p_up, holding, bars_held=0, entry_price=None, price=None, params=Params(), uptrend=True):
    """Return (action, reason). action is "BUY", "SELL" or "HOLD".

    Risk limits (position count, daily loss, drawdown) are checked separately in
    risk.py — this function only answers "does the model want in or out?".
    """
    if holding:
        if entry_price and price and price / entry_price - 1 <= -params.stop_loss:
            return "SELL", "stop loss"
        if bars_held >= params.max_hold_bars:
            return "SELL", "max hold time"
        if params.trend_exit and not uptrend:
            return "SELL", "market turned down"
        if bars_held >= params.min_hold_bars and p_up < params.exit_threshold:
            return "SELL", "model turned negative"
        return "HOLD", "in position"
    if p_up > params.enter_threshold:
        if params.regime_filter and not uptrend:
            return "HOLD", "market downtrend"
        return "BUY", "model confident"
    return "HOLD", "no signal"
