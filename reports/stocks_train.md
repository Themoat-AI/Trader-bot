36400 rows, 11 symbols, 2025-01-22 to 2026-12-11
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.513

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-24 2026-01-02     0.4890    0.5099         0.5110 0.5124   0.7044        0.7017
    1 2026-01-05 2026-03-13     0.4076    0.4806         0.5924 0.5020   0.7093        0.7152
    2 2026-03-13 2026-05-20     0.6106    0.5208         0.3894 0.4634   0.6959        0.6823
    3 2026-05-20 2026-07-29     0.4636    0.5045         0.5364 0.5157   0.6991        0.7009
    4 2026-07-30 2026-10-06     0.5141    0.4738         0.4859 0.4481   0.7121        0.6930
    5 2026-10-06 2026-12-11     0.3820    0.5264         0.6180 0.6081   0.6875        0.7061
Mean AUC 0.5083  (0.5 = coin flip)   log-loss 0.7014 vs base 0.6999

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-24 2026-01-02     0.4890    0.4997         0.5110 0.4897   0.7084        0.7017
    1 2026-01-05 2026-03-13     0.4076    0.4488         0.5924 0.5274   0.7092        0.7152
    2 2026-03-13 2026-05-20     0.6106    0.5468         0.3894 0.3950   0.6928        0.6823
    3 2026-05-20 2026-07-29     0.4636    0.5174         0.5364 0.5442   0.6937        0.7009
    4 2026-07-30 2026-10-06     0.5141    0.4447         0.4859 0.4263   0.7143        0.6930
    5 2026-10-06 2026-12-11     0.3820    0.4901         0.6180 0.5453   0.7022        0.7061
Mean AUC 0.4880  (0.5 = coin flip)   log-loss 0.7034 vs base 0.6999

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
