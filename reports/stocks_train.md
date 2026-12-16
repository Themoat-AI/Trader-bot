36444 rows, 11 symbols, 2025-01-24 to 2026-12-15
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.511

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-27 2026-01-06     0.4865    0.5105         0.5135 0.5126   0.7057        0.7035
    1 2026-01-06 2026-03-17     0.3888    0.4625         0.6112 0.4968   0.7161        0.7190
    2 2026-03-17 2026-05-22     0.6377    0.5419         0.3623 0.4683   0.6893        0.6805
    3 2026-05-22 2026-07-31     0.4688    0.4856         0.5312 0.4903   0.7062        0.7003
    4 2026-07-31 2026-10-08     0.5025    0.4888         0.4975 0.4667   0.7080        0.6943
    5 2026-10-08 2026-12-15     0.3607    0.5282         0.6393 0.6204   0.6835        0.7094
Mean AUC 0.5092  (0.5 = coin flip)   log-loss 0.7015 vs base 0.7012

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-27 2026-01-06     0.4865    0.5185         0.5135 0.5244   0.7060        0.7035
    1 2026-01-06 2026-03-17     0.3888    0.4296         0.6112 0.5429   0.7125        0.7190
    2 2026-03-17 2026-05-22     0.6377    0.5789         0.3623 0.4081   0.6865        0.6805
    3 2026-05-22 2026-07-31     0.4688    0.5309         0.5312 0.5556   0.6921        0.7003
    4 2026-07-31 2026-10-08     0.5025    0.4554         0.4975 0.4407   0.7066        0.6943
    5 2026-10-08 2026-12-15     0.3607    0.4484         0.6393 0.5415   0.7062        0.7094
Mean AUC 0.5022  (0.5 = coin flip)   log-loss 0.7017 vs base 0.7012

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
