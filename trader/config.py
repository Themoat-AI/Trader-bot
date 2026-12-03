"""Every setting for the bot lives here, so nothing is copy-pasted between files."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

ALPACA_API_KEY = os.getenv("ALPACA_API_KEY")
ALPACA_SECRET_KEY = os.getenv("ALPACA_SECRET_KEY")

# Where data, models and reports are kept. GitHub Actions points this at the
# saved-state folder so the journal and model survive between hourly runs.
STATE_DIR = Path(os.getenv("TRADER_STATE_DIR", ROOT))
DATA_DIR = STATE_DIR / "data"
MODEL_DIR = STATE_DIR / "models"
REPORT_DIR = STATE_DIR / "reports"
JOURNAL_DB = DATA_DIR / "journal.db"

# ---------------------------------------------------------------------------
# Universes: a group of symbols traded with one model.
# GitHub Actions trades every universe listed in TRADER_UNIVERSES.
# ---------------------------------------------------------------------------
UNIVERSES = {
    "crypto": {
        "asset_class": "crypto",
        "symbols": ["BTC/USD", "ETH/USD", "SOL/USD", "LTC/USD", "LINK/USD", "AVAX/USD",
                    "DOGE/USD", "BCH/USD", "UNI/USD", "AAVE/USD", "DOT/USD"],
        "market_symbol": "BTC/USD",   # "the whole market" feature for every coin
        "fee": 0.0025,                # Alpaca crypto taker fee (market orders), per side
        "slippage": 0.0005,
        # Limit orders rest on the order book and pay the cheaper maker fee, but may
        # not fill. Stop losses and the kill switch always use market orders.
        "order_type": "limit",
        "maker_fee": 0.0015,
        "bars_per_year": 24 * 365,    # crypto trades every hour of the year
        # Model: "outlook" thinks ahead — the chance of beating fees over 1, 3 AND 7
        # days; it buys on the weakest of the three. Rules: "selective + trend filter" —
        # buy only the model's top 10% most confident calls, only while BTC is above
        # its weekly average, hold 1-3 days.
        # Dec 2026 skill test (Sep 2025-Dec 2026, crypto -64%, stops off): +3.2%
        # (worst drop -6.3%) vs -5.3% for random picks under the same rules.
        # The previous rules here (buy above 0.20, 2% stop, any number of coins)
        # lost 86.7% in the same test.
        "model": "outlook",
        "threshold_mode": "quantile",
        "strategy": {"min_hold_bars": 24, "max_hold_bars": 72, "stop_loss": 0.10, "regime_filter": True},
        "risk": {"max_positions": 3},
    },
    "stocks": {
        "asset_class": "stock",
        "symbols": ["SPY", "QQQ", "IWM", "DIA",                      # index funds = the market
                    "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA"],
        "market_symbol": "SPY",       # SPY = the S&P 500, i.e. the market
        "fee": 0.0,                   # Alpaca stock trades are commission-free
        "slippage": 0.0005,
        "order_type": "market",
        "bars_per_year": 7 * 252,     # 7 regular-session hourly bars per trading day
        # Stocks: the shorter-hold rules tested best (+3.2% vs -3.9% with the crypto
        # settings, which churned through 440 trades holding up to 10 stocks).
        "model": "ensemble",
        "threshold_mode": "fixed",
        "strategy": {"enter_threshold": 0.40, "exit_threshold": 0.33, "min_hold_bars": 6,
                     "max_hold_bars": 48, "stop_loss": 0.05, "regime_filter": False},
        "risk": {"max_positions": 3},
    },
}
UNIVERSE = os.getenv("TRADER_UNIVERSE", "crypto")      # default for command-line tools
TRADED_UNIVERSES = os.getenv("TRADER_UNIVERSES", "crypto stocks").split()

HISTORY_DAYS = 730      # how much history to download for training

# ---------------------------------------------------------------------------
# What the model predicts
# ---------------------------------------------------------------------------
HORIZON_BARS = 24       # predict the return over the next 24 bars (24h for crypto)

# "Think ahead" models predict HOW MUCH price will move over several horizons at
# once (1, 3 and 7 days for crypto) and trade only when the expected gain at
# DECISION_HORIZON beats the round-trip trading cost.
THINK_HORIZONS = [24, 72, 168]
DECISION_HORIZON = 72
EV_ENTER = 0.0          # buy when expected return minus fees is above this (0 = must beat fees)
EV_EXIT = -0.005        # sell when expected return drops below -0.5% (after the minimum hold)
# The target is 1 only if the move beats the round-trip trading cost.
# Predicting "up by more than fees" is what actually matters for profit.

# ---------------------------------------------------------------------------
# Neural network
# ---------------------------------------------------------------------------
MODEL_RECIPE = "ensemble"   # default model per market (override with "model" in UNIVERSES):
                            # "ensemble" (beats fees?), "think_ahead" (how much, 1/3/7 days), ...
HIDDEN_LAYERS = [16, 8]
ENSEMBLE_SIZE = 5       # train this many networks and average them (steadier predictions)
DROPOUT = 0.1           # randomly switch off 10% of neurons while training (less memorizing)
RECENCY_HALF_LIFE_DAYS = 180   # a 6-month-old example counts half as much as today's
LEARNING_RATE = 1e-3
L2 = 1e-4
EPOCHS = 100
BATCH_SIZE = 256
PATIENCE = 37           # stop early if validation loss hasn't improved for this many epochs
SEED = 42

# Walk-forward testing: train on the past, test on the next block, slide forward.
WALK_FORWARD_FOLDS = 6
WALK_FORWARD_START = 0.4   # first fold trains on the first 40% of history

# ---------------------------------------------------------------------------
# Strategy
# ---------------------------------------------------------------------------
# Default for markets that don't set "threshold_mode" themselves:
# "fixed": use ENTER_THRESHOLD / EXIT_THRESHOLD (or a market's override above).
# "quantile": after each retrain, buy only when a prediction is in the model's top
# (1 - ENTER_QUANTILE) most confident on held-out data. Adapts per market and per retrain.
THRESHOLD_MODE = "fixed"
ENTER_QUANTILE = 0.90
EXIT_QUANTILE = 0.50
ENTER_THRESHOLD = 0.20  # only used when THRESHOLD_MODE = "fixed"
EXIT_THRESHOLD = 0.50
REGIME_FILTER = False   # True = no new buys while BTC / SPY is below its 1-week average
                        # (helped in some tests, hurt in others: off until proven)
MIN_HOLD_BARS = 95      # don't sell a fresh position just because of noise
MAX_HOLD_BARS = 100      # always exit after this long (2x the horizon)

# ---------------------------------------------------------------------------
# Risk management (non-negotiable)
# ---------------------------------------------------------------------------
POSITION_PCT = 0.10     # max 10% of equity per position
TARGET_VOL = 0.01       # shrink positions when hourly volatility is above 1%
MAX_POSITIONS = 100
STOP_LOSS = 0.02        # exit a position that is down 5%
MAX_DAILY_LOSS = 0.02   # stop opening trades for the day if equity is down 2%
MAX_DRAWDOWN = 0.15     # shut the bot down if equity falls 15% from its peak

# ---------------------------------------------------------------------------
# Live bot
# ---------------------------------------------------------------------------
DRY_RUN = os.getenv("TRADER_DRY_RUN", "true").lower() != "false"
LOOKBACK_BARS = 400     # recent bars to download each hour (features need ~170)


def universe(name=None):
    """Settings for one universe, plus its name."""
    name = name or UNIVERSE
    if name not in UNIVERSES:
        raise ValueError(f"Unknown universe {name!r}. Choose from {list(UNIVERSES)}")
    return {"name": name, **UNIVERSES[name]}


def round_trip_cost(u):
    """Cost of buying and later selling, as a fraction of the position."""
    if u.get("order_type") == "limit":
        return 2 * u.get("maker_fee", 0.0)
    return 2 * (u.get("fee", 0.0) + u.get("slippage", 0.0))
