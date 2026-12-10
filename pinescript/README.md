# TradingView: Ensemble Predictor (Pine Script v6)

`ensemble_predictor.pine` combines 24 of TradingView's built-in indicators into one
score from -100 (strong down) to +100 (strong up).

| Group | Indicators |
|---|---|
| Trend | EMA cross, price vs 200 SMA, MACD, DMI/ADX, Supertrend, Parabolic SAR, Ichimoku, Hull MA, Aroon |
| Momentum | RSI, Stochastic, Stoch RSI, CCI, Williams %R, ROC, Awesome Oscillator, TSI |
| Channels | Bollinger %B, Keltner, Donchian breakout |
| Volume | OBV, MFI, Chaikin Money Flow, VWAP (skipped on symbols with no volume) |

**How it predicts:** each indicator votes between -1 and +1. With *adaptive weights* on,
the script grades every vote once its horizon has passed (no lookahead) and weights
indicators by how often they have been right recently. The table shows each vote, its
edge, its weight, and the score's own **hit rate**. A hit rate near 50% means no edge.

**Install:** TradingView → Pine Editor → paste the file → *Add to chart*. BUY/SELL marks
and a projected move appear on the price chart; the score sits in its own pane. Alerts:
*Ensemble BUY*, *Ensemble SELL*, *Ensemble direction change* (use "Once per bar close").

Research tool only, not financial advice.
