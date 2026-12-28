36354 rows, 11 symbols, 2025-02-05 to 2026-12-24
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.517

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-06 2026-01-15     0.4935    0.5272         0.5065 0.5346   0.6989        0.7029
    1 2026-01-15 2026-03-26     0.3713    0.4957         0.6287 0.5088   0.7012        0.7246
    2 2026-03-26 2026-06-03     0.6732    0.5680         0.3268 0.4738   0.6831        0.6793
    3 2026-06-03 2026-08-11     0.4828    0.4644         0.5172 0.4507   0.7163        0.6995
    4 2026-08-11 2026-10-16     0.4817    0.4543         0.5183 0.4465   0.7086        0.6976
    5 2026-10-19 2026-12-24     0.4257    0.5219         0.5743 0.5845   0.6885        0.7025
Mean AUC 0.4998  (0.5 = coin flip)   log-loss 0.6994 vs base 0.7011

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-06 2026-01-15     0.4935    0.5269         0.5065 0.5353   0.6981        0.7029
    1 2026-01-15 2026-03-26     0.3713    0.4543         0.6287 0.4926   0.7150        0.7246
    2 2026-03-26 2026-06-03     0.6732    0.6144         0.3268 0.4732   0.6796        0.6793
    3 2026-06-03 2026-08-11     0.4828    0.5048         0.5172 0.4878   0.7092        0.6995
    4 2026-08-11 2026-10-16     0.4817    0.4458         0.5183 0.4474   0.7017        0.6976
    5 2026-10-19 2026-12-24     0.4257    0.4935         0.5743 0.5701   0.6975        0.7025
Mean AUC 0.5011  (0.5 = coin flip)   log-loss 0.7002 vs base 0.7011

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
