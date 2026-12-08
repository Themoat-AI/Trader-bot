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
| `trader/journal.py` | SQLite log of every decision, order, equity snapshot and scorecard |
| `trader/scorecard.py` | Grades live predictions against what happened; sets position-size trust |
| `trader/bot.py` | The live bot |
| `trader/dashboard.py` | Streamlit dashboard |
| `trader/report.py` | Markdown summary of the journal (shown on GitHub Actions runs) |
| `tests/` | 52 tests: no-lookahead, gradient checks (incl. convolutions), limit fills, scorecard, bot cycle |
| `learning/` | The original day-one scripts |
| `deploy/` | State scripts for GitHub Actions, plus a systemd service + retrain script for your own server |
| `.github/workflows/` | Hourly trading, weekly retraining and tests on GitHub Actions |

### What the model predicts
"Will the next **24 hours** return beat the **round-trip trading cost**?" The day-one
model predicted the next 1 hour, where moves are smaller than fees, so it couldn't
profit even when it was right.

### How the AI learns and thinks
- **Thinks ahead (crypto):** the "outlook" network predicts the chance of beating trading
  fees over **1, 3 and 7 days at once**, and only buys when the weakest of the three is in
  its top 10% most confident calls.
- **Ensemble of 5 networks** ([16, 8] hidden units, dropout 0.1), averaged for steadier predictions.
- **Recent data counts more** (weight halves every 180 days) and it **retrains every day**.
- **19 features** including momentum, weekly range position and **relative strength** vs the other symbols.
- **Learns from its own record:** every hour it grades its past live predictions against what
  actually happened (the live scorecard), and **bets smaller until its live skill is
  statistically convincing** (0.5x when unproven, down to 0.25x if clearly bad, 1.0x when proven).
- Also built and tested, but off because they didn't win: a **pattern-reading convolutional
  network** that reads the raw last 48 bars (`pattern` recipe), and a **return-size predictor**
  (`think_ahead` recipe). Switch with `"model"` in `trader/config.py`.

### Strategy and risk rules (per market, in `trader/config.py`)
| | Crypto | Stocks |
|---|---|---|
| Model | outlook (1/3/7-day) | ensemble (1-day) |
| Buy when | in the model's top 10% most confident **and** BTC above its weekly average | P(beats fees) > 0.40 |
| Sell when | confidence falls to the model's median (after 24h), or after 72h | P < 0.33 (after 6h), or after 48h |
| Stop loss | 10% | 5% |
| Max positions | 3 | 3 |
| Orders | **limit orders** at the bid/ask (0.15% maker fee); stops use market orders | market |

Option, off: `"trend_exit": True` in a market's strategy also sells held positions when
BTC/SPY drops below its weekly average. Tested Dec 2026: crypto +1.5% (worst drop −4.8%)
vs +3.2% (−6.3%) without it; stocks −6.6% vs +3.2%. Less risk but less return, so not on.

Always: max 10% of equity per position (smaller for volatile assets, and scaled by the live
scorecard), stop opening trades for the day at −2%, shut down at −15% from peak.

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
python -m trader.backtest --skill-test       # no loss stops: shows real skill vs random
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

## Results (Dec 2026 research, out-of-sample walk-forward, after costs)

Every backtest also replays the same rules with **randomly shuffled picks**. If the AI can't
beat random picks, its result is luck. The "skill test" runs with the loss stops off so the
whole period is traded.

**Crypto** (11 coins, Sep 2025 – Dec 2026, buy & hold **−63.7%**):

| Model | AUC | Selective rules | Selective + trend filter | vs random |
|---|---|---|---|---|
| Ensemble (1-day) | 0.543 | −21.0% | −6.2% | beats 5/5 |
| **Outlook (1/3/7-day)** | **0.545** | **−18.6%** | **+3.2%** (worst drop −6.3%) | **beats 4/5** (random −5.3%) |
| Pattern network (CNN) | 0.533 | −31.4% | −9.3% | beats 5/5 |
| Return-size predictor | 0.499 | −24.0% | −25.7% | beats 0/5 |

The old crypto rules (buy above 0.20, 2% stop, any number of coins) lost **−86.7%** in the
skill test: the tight stop sold on normal noise and the bot bought straight back.

**Stocks** (11 symbols, Oct 2025 – Dec 2026, buy & hold +6.5%): no model shows consistent
skill (AUC 0.49–0.51). The current rules made +5.5% (beat random 4/5), mostly from being invested.

**Honest caveats:** one 15-month period, mostly a crypto crash; several models and rule
styles were tried before choosing, so live results will likely be weaker. The live
scorecard exists to catch exactly that.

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
| **Trade** | each run trades every hour for ~5.5h, then starts the next run itself (cancel a run to stop) | one bot cycle per market (crypto + stocks), placing **paper** orders; summary on the run page |
| **Retrain** | every day 03:23 UTC | fresh data, retrain, backtest |
| **Train on RunPod** | manual, or daily when `TRAIN_ON` = `runpod` | trains on a RunPod pod, then deletes it |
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

## Training on RunPod
Training can run on a [RunPod](https://www.runpod.io) pod instead of GitHub's small runners
(more CPUs, no 6-hour squeeze). The pod saves models to the same `bot-state` branch, so the
Trade workflow uses them automatically.

**Setup (once):**
1. On runpod.io: add credit, then **Settings → API Keys → Create** (read/write).
2. In this repo: **Settings → Secrets and variables → Actions → Secrets** → add `RUNPOD_API_KEY`.
3. **Actions** tab → **Train on RunPod** → **Run workflow**. It starts a pod, waits for it to
   train + backtest, then **deletes the pod** (also on failure or cancel) so it stops billing.
4. To train on RunPod every day instead of on GitHub: **Variables** tab → add `TRAIN_ON` = `runpod`
   (the GitHub Retrain workflow then skips itself).

The network is NumPy, which runs on **CPU**, so the default is a CPU pod (8 vCPUs, `cpu3c`).
A GPU pod costs more and won't train faster. Optional variables: `RUNPOD_COMPUTE` (`cpu`/`gpu`),
`RUNPOD_VCPUS`, `RUNPOD_CPU_FLAVOR`, `RUNPOD_GPU_TYPE`.

From your own computer (needs `RUNPOD_API_KEY`, `GH_TOKEN` with push access, and the Alpaca keys in `.env`):
```bash
python deploy/runpod.py --wait
```

## Running on your own server instead
See `deploy/trader-bot.service` (auto-restart on crash) and `deploy/retrain.sh`
(monthly retrain). A small Linux VPS or a Raspberry Pi is enough.
