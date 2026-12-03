# Trader bot

A learning project: a neural network written from scratch in NumPy that paper-trades
crypto (and optionally stocks) on Alpaca, with walk-forward testing, a portfolio
backtester, risk management, a SQLite trade journal and a live dashboard.

**Paper trading only.** The backtest results below are honest: so far the model has
**no proven edge**. The point is a correct, well-tested system you can experiment with.

## How it works

```
Alpaca bars ─► features.py ─► nn.py (MLP, from scratch) ─► strategy.py ─► risk.py ─► broker.py
                  ▲                                            ▲              ▲
                  └──── the same code is used by train.py, backtest.py and bot.py ────┘
```

| File | What it does |
|---|---|
| `trader/config.py` | Every setting: symbols, fees, model size, thresholds, risk limits |
| `trader/data.py` | Downloads hourly bars from Alpaca and caches them in `data/` |
| `trader/features.py` | The **only** place features are computed (19 features incl. relative strength, no lookahead) |
| `trader/nn.py` | Neural network from scratch: Dense, ReLU, dropout, backprop, Adam, sample weights, ensembles, gradient check |
| `trader/train.py` | Walk-forward training + final model; compares the MLP with logistic regression |
| `trader/strategy.py` | Buy/sell rule shared by the backtest and the live bot |
| `trader/risk.py` | Position sizing by volatility, max positions, daily loss limit, drawdown kill switch |
| `trader/backtest.py` | Hour-by-hour portfolio simulation with fees + slippage, metrics and an equity chart |
| `trader/broker.py` | Alpaca paper-trading wrapper |
| `trader/journal.py` | SQLite log of every decision, order and equity snapshot |
| `trader/bot.py` | The live bot |
| `trader/dashboard.py` | Streamlit dashboard |
| `trader/report.py` | Markdown summary of the journal (shown on GitHub Actions runs) |
| `tests/` | 23 tests: no-lookahead, gradient check, XOR, fee math, risk rules, bot cycle |
| `learning/` | The original day-one scripts |
| `deploy/` | State scripts for GitHub Actions, plus a systemd service + retrain script for your own server |
| `.github/workflows/` | Hourly trading, weekly retraining and tests on GitHub Actions |

### What the model predicts
"Will the next **24 hours** return beat the **round-trip trading cost**?" The day-one
model predicted the next 1 hour, where moves are smaller than fees, so it couldn't
profit even when it was right.

### How the AI learns
- **Ensemble of 5 networks** ([16, 8] hidden units, dropout 0.1), averaged for steadier probabilities.
- **Recent data counts more**: an example's weight halves every 180 days, so the model adapts to the current market.
- **Retrained every day** on the latest 2 years of hourly bars.
- **19 features**, including 3-day/1-week momentum, position in the weekly range and
  **relative strength** (how a symbol ranks against the others at the same moment).

### Strategy and risk rules (per market, in `trader/config.py`)
| | Crypto | Stocks |
|---|---|---|
| Buy when P(beats fees) > | 0.20 | 0.40 |
| Sell when P < (after min hold) | 0.50 | 0.33 |
| Hold | 95–100 hours | 6–48 hours |
| Stop loss | 2% | 5% |
| Max positions | 100 (cash runs out at ~10) | 3 |

Always: max 10% of equity per position (smaller for volatile assets), stop opening trades
for the day at −2%, shut down at −15% from peak. Optional, off by default because they
didn't win in backtests: `THRESHOLD_MODE = "quantile"` (self-calibrating thresholds) and
`REGIME_FILTER` (no buys while BTC/SPY is below its weekly average).

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create `.env` (it's in `.gitignore`, **never commit it**):
```
ALPACA_API_KEY=...
ALPACA_SECRET_KEY=...
```

## Usage

```bash
python -m pytest                        # run the tests
python -m trader.data                   # download 2 years of hourly bars
python -m trader.train                  # walk-forward test + train the final model
python -m trader.backtest               # simulate trading on out-of-sample predictions
python -m trader.backtest --model logistic
python -m trader.bot --once             # one dry-run cycle (no orders)
python -m trader.bot                    # dry run, every hour
python -m trader.bot --live             # place PAPER orders every hour
streamlit run trader/dashboard.py       # dashboard
```

Two markets, each with its own model:
- **crypto**: BTC, ETH, SOL, LTC, LINK, AVAX, DOGE, BCH, UNI, AAVE, DOT (24/7)
- **stocks**: SPY, QQQ, IWM, DIA, AAPL, MSFT, NVDA, AMZN, GOOGL, META, TSLA
  (regular-session hourly bars; the bot skips cycles while the market is closed)

Use `--universe stocks` on any command to work with stocks; crypto is the default.

## Results (out-of-sample walk-forward, after costs, Dec 2026)

**Prediction skill** (AUC, 0.5 = coin flip):

| | Logistic (1 neuron) | Single network | 5-network ensemble |
|---|---|---|---|
| Crypto, 11 coins | 0.522 | 0.535 | 0.533 (best calibrated) |
| Stocks, 11 symbols | 0.509 | 0.487 | 0.492 |

The new features raised crypto skill from 0.517 to 0.535. Stocks show **no learnable
signal** with ~2 years of hourly data.

**Backtest with the chosen per-market rules** (ensemble):

| | Bot | Buy & hold | Bot worst drop | Trades |
|---|---|---|---|---|
| Crypto (Sep 2025 – Dec 2026) | −5.6% | −63.7% | −16.0% | 87 |
| Stocks (Oct 2025 – Dec 2026) | +3.2% | +6.5% | −7.4% | 142 |

**What was tried and didn't help:** self-calibrating thresholds, a market trend filter,
predicting "beats the other coins" instead of "goes up", 72-hour horizons, and ranking
coins to hold the top 3. The coin ranking does beat random picks when trading hourly,
but Alpaca's 0.25% crypto fee costs more than that edge earns; traded once a day it is
no better than random. **Trading costs, not network size, are the main obstacle.**

## Ideas to improve the edge
- Different horizons (`HORIZON_BARS` = 6, 48, 168) and thresholds. Change one thing at a
  time and always judge it on walk-forward results, never on a single lucky run.
- New features: funding rates, order-book imbalance, cross-asset signals, day-of-week.
- Longer history, or daily bars instead of hourly.
- Compare everything against the logistic baseline: a bigger network has to earn its keep.

## Running 24/7 on GitHub (no computer needed)
GitHub Actions runs the bot for free from this repo:

| Workflow | When | What |
|---|---|---|
| **Trade** | each run trades every hour for ~5.5h; triggers every 15 min queue the next run | one bot cycle per market (crypto + stocks), placing **paper** orders; summary on the run page |
| **Retrain** | every day 03:23 UTC | fresh data, retrain, backtest |
| **Export data** | manual | saves price history to the `data-cache` branch for offline research |
| **Tests** | every push | runs the test suite |

The journal, model and charts are saved to the `bot-state` branch between runs.

**Setup (once):** repo **Settings → Secrets and variables → Actions**
1. **Secrets** tab → add `ALPACA_API_KEY` and `ALPACA_SECRET_KEY` (your **paper** keys).
2. **Actions** tab → **Trade** → **Run workflow** to start it right away.
3. It places **paper** orders by default. To only log decisions without ordering:
   **Variables** tab → add `TRADER_DRY_RUN` = `true` (delete it to resume trading).

Notes: GitHub can start scheduled runs a few minutes late, and it pauses schedules in
repos with no activity for 60 days (re-enable them on the Actions tab).

## Running on your own server instead
See `deploy/trader-bot.service` (auto-restart on crash) and `deploy/retrain.sh`
(monthly retrain). A small Linux VPS or a Raspberry Pi is enough.
