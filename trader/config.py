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
        "fee": 0.0025,                # Alpaca crypto taker fee, per side
        "slippage": 0.0005,
        "bars_per_year": 24 * 365,    # crypto trades every hour of the year
    },
    "stocks": {
        "asset_class": "stock",
        "symbols": ["SPY", "QQQ", "IWM", "DIA",                      # index funds = the market
                    "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA"],
        "market_symbol": "SPY",       # SPY = the S&P 500, i.e. the market
        "fee": 0.0,                   # Alpaca stock trades are commission-free
        "slippage": 0.0005,
        "bars_per_year": 7 * 252,     # 7 regular-session hourly bars per trading day
    },
}
UNIVERSE = os.getenv("TRADER_UNIVERSE", "crypto")      # default for command-line tools
TRADED_UNIVERSES = os.getenv("TRADER_UNIVERSES", "crypto stocks").split()

HISTORY_DAYS = 730      # how much history to download for training

# ---------------------------------------------------------------------------
# What the model predicts
# ---------------------------------------------------------------------------
HORIZON_BARS = 24       # predict the return over the next 24 bars (24h for crypto)
# The target is 1 only if the move beats the round-trip trading cost.
# Predicting "up by more than fees" is what actually matters for profit.

# ---------------------------------------------------------------------------
# Neural network
# ---------------------------------------------------------------------------
HIDDEN_LAYERS = [16, 8]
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
# Lowered from 0.60 so the bot trades more often. In the backtest 0.60 lost ~10%
# and 0.40 lost ~15% (stopped by the drawdown kill switch): more trades, more fees.
ENTER_THRESHOLD = 0.20 # buy when P(beats fees) is above this
EXIT_THRESHOLD = 0.50  # sell when it drops below this (gap avoids flip-flopping)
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
    return 2 * (u["fee"] + u["slippage"])
