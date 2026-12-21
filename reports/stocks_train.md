36302 rows, 11 symbols, 2025-01-31 to 2026-12-18
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.513

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-03 2026-01-12     0.5021    0.5316         0.4979 0.5344   0.6998        0.7017
    1 2026-01-12 2026-03-20     0.3771    0.4860         0.6229 0.5139   0.7045        0.7239
    2 2026-03-20 2026-05-29     0.6608    0.5490         0.3392 0.4563   0.6881        0.6793
    3 2026-05-29 2026-08-06     0.4689    0.4769         0.5311 0.4596   0.7149        0.7015
    4 2026-08-06 2026-10-13     0.4824    0.4570         0.5176 0.4485   0.7085        0.6973
    5 2026-10-13 2026-12-18     0.3832    0.5320         0.6168 0.6287   0.6823        0.7077
Mean AUC 0.5069  (0.5 = coin flip)   log-loss 0.6997 vs base 0.7019

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-03 2026-01-12     0.5021    0.4960         0.4979 0.5106   0.7027        0.7017
    1 2026-01-12 2026-03-20     0.3771    0.4590         0.6229 0.5230   0.7111        0.7239
    2 2026-03-20 2026-05-29     0.6608    0.6083         0.3392 0.4267   0.6822        0.6793
    3 2026-05-29 2026-08-06     0.4689    0.5085         0.5311 0.5172   0.7003        0.7015
    4 2026-08-06 2026-10-13     0.4824    0.4353         0.5176 0.4248   0.7047        0.6973
    5 2026-10-13 2026-12-18     0.3832    0.4612         0.6168 0.5667   0.7029        0.7077
Mean AUC 0.4948  (0.5 = coin flip)   log-loss 0.7007 vs base 0.7019

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
