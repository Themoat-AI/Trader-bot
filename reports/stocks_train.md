36356 rows, 11 symbols, 2025-01-24 to 2026-12-14
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.512

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-27 2026-01-05     0.4833    0.5120         0.5167 0.5064   0.7068        0.7038
    1 2026-01-06 2026-03-16     0.4002    0.4872         0.5998 0.5086   0.7067        0.7168
    2 2026-03-16 2026-05-21     0.6229    0.5323         0.3771 0.4704   0.6916        0.6814
    3 2026-05-21 2026-07-30     0.4653    0.4979         0.5347 0.5040   0.7030        0.7007
    4 2026-07-30 2026-10-07     0.5078    0.4831         0.4922 0.4551   0.7108        0.6937
    5 2026-10-07 2026-12-14     0.3746    0.5379         0.6254 0.6236   0.6817        0.7075
Mean AUC 0.5113  (0.5 = coin flip)   log-loss 0.7001 vs base 0.7007

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-27 2026-01-05     0.4833    0.4943         0.5167 0.4983   0.7088        0.7038
    1 2026-01-06 2026-03-16     0.4002    0.4408         0.5998 0.5362   0.7122        0.7168
    2 2026-03-16 2026-05-21     0.6229    0.5534         0.3771 0.4061   0.6895        0.6814
    3 2026-05-21 2026-07-30     0.4653    0.5279         0.5347 0.5509   0.6926        0.7007
    4 2026-07-30 2026-10-07     0.5078    0.4460         0.4922 0.4246   0.7087        0.6937
    5 2026-10-07 2026-12-14     0.3746    0.4795         0.6254 0.5370   0.7022        0.7075
Mean AUC 0.4922  (0.5 = coin flip)   log-loss 0.7023 vs base 0.7007

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
