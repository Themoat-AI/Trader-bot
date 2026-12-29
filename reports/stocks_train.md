36431 rows, 11 symbols, 2025-02-05 to 2026-12-28
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.517

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-06 2026-01-16     0.4882    0.5281         0.5118 0.5372   0.6981        0.7040
    1 2026-01-16 2026-03-26     0.3740    0.4984         0.6260 0.5203   0.6972        0.7235
    2 2026-03-26 2026-06-04     0.6668    0.5641         0.3332 0.4718   0.6828        0.6802
    3 2026-06-04 2026-08-12     0.4888    0.4633         0.5112 0.4513   0.7204        0.6983
    4 2026-08-12 2026-10-19     0.4787    0.4562         0.5213 0.4507   0.7078        0.6980
    5 2026-10-19 2026-12-28     0.4326    0.5214         0.5674 0.5733   0.6886        0.7015
Mean AUC 0.5008  (0.5 = coin flip)   log-loss 0.6991 vs base 0.7009

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-06 2026-01-16     0.4882    0.5182         0.5118 0.5330   0.6991        0.7040
    1 2026-01-16 2026-03-26     0.3740    0.4507         0.6260 0.4971   0.7168        0.7235
    2 2026-03-26 2026-06-04     0.6668    0.6114         0.3332 0.4678   0.6804        0.6802
    3 2026-06-04 2026-08-12     0.4888    0.5033         0.5112 0.4897   0.7105        0.6983
    4 2026-08-12 2026-10-19     0.4787    0.4477         0.5213 0.4510   0.7016        0.6980
    5 2026-10-19 2026-12-28     0.4326    0.4972         0.5674 0.5758   0.6973        0.7015
Mean AUC 0.5024  (0.5 = coin flip)   log-loss 0.7010 vs base 0.7009

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
