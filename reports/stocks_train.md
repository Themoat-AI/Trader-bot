36378 rows, 11 symbols, 2025-01-15 to 2026-12-04
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.518

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-17 2025-12-26     0.5328    0.5317         0.4672 0.5238   0.6973        0.6919
    1 2025-12-26 2026-03-06     0.4254    0.5010         0.5746 0.5202   0.7093        0.7154
    2 2026-03-06 2026-05-13     0.5869    0.5078         0.4131 0.4285   0.7033        0.6836
    3 2026-05-13 2026-07-23     0.4554    0.5273         0.5446 0.5760   0.6907        0.7033
    4 2026-07-23 2026-09-29     0.5001    0.4482         0.4999 0.4368   0.7123        0.6952
    5 2026-09-29 2026-12-04     0.4434    0.5421         0.5566 0.5913   0.6856        0.7005
Mean AUC 0.5128  (0.5 = coin flip)   log-loss 0.6997 vs base 0.6983

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-17 2025-12-26     0.5328    0.5248         0.4672 0.4955   0.6957        0.6919
    1 2025-12-26 2026-03-06     0.4254    0.4274         0.5746 0.5470   0.7102        0.7154
    2 2026-03-06 2026-05-13     0.5869    0.5089         0.4131 0.3434   0.7093        0.6836
    3 2026-05-13 2026-07-23     0.4554    0.5243         0.5446 0.5800   0.6918        0.7033
    4 2026-07-23 2026-09-29     0.5001    0.4496         0.4999 0.4275   0.7059        0.6952
    5 2026-09-29 2026-12-04     0.4434    0.5015         0.5566 0.5250   0.6957        0.7005
Mean AUC 0.4864  (0.5 = coin flip)   log-loss 0.7014 vs base 0.6983

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
