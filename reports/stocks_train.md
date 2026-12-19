36456 rows, 11 symbols, 2025-01-29 to 2026-12-18
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.512

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-30 2026-01-09     0.4983    0.5220         0.5017 0.5254   0.7019        0.7021
    1 2026-01-09 2026-03-19     0.3705    0.4838         0.6295 0.5174   0.7036        0.7232
    2 2026-03-20 2026-05-28     0.6657    0.5490         0.3343 0.4517   0.6875        0.6789
    3 2026-05-28 2026-08-05     0.4682    0.4795         0.5318 0.4637   0.7143        0.7010
    4 2026-08-05 2026-10-13     0.4833    0.4751         0.5167 0.4679   0.7032        0.6968
    5 2026-10-13 2026-12-18     0.3823    0.5350         0.6177 0.6302   0.6827        0.7072
Mean AUC 0.5094  (0.5 = coin flip)   log-loss 0.6989 vs base 0.7015

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-30 2026-01-09     0.4983    0.5124         0.5017 0.5181   0.7038        0.7021
    1 2026-01-09 2026-03-19     0.3705    0.4488         0.6295 0.5379   0.7092        0.7232
    2 2026-03-20 2026-05-28     0.6657    0.5991         0.3343 0.4210   0.6833        0.6789
    3 2026-05-28 2026-08-05     0.4682    0.5326         0.5318 0.5330   0.6957        0.7010
    4 2026-08-05 2026-10-13     0.4833    0.4392         0.5167 0.4256   0.7050        0.6968
    5 2026-10-13 2026-12-18     0.3823    0.4863         0.6177 0.5659   0.7013        0.7072
Mean AUC 0.5002  (0.5 = coin flip)   log-loss 0.6997 vs base 0.7015

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
