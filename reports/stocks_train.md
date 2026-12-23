36456 rows, 11 symbols, 2025-01-31 to 2026-12-22
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.515

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-03 2026-01-13     0.5025    0.5339         0.4975 0.5337   0.6994        0.7014
    1 2026-01-13 2026-03-23     0.3746    0.4710         0.6254 0.4957   0.7081        0.7245
    2 2026-03-24 2026-06-01     0.6646    0.5515         0.3354 0.4666   0.6873        0.6801
    3 2026-06-01 2026-08-07     0.4699    0.4707         0.5301 0.4536   0.7161        0.7015
    4 2026-08-07 2026-10-15     0.4781    0.4663         0.5219 0.4684   0.7044        0.6980
    5 2026-10-15 2026-12-22     0.4136    0.5297         0.5864 0.6042   0.6847        0.7043
Mean AUC 0.5037  (0.5 = coin flip)   log-loss 0.7000 vs base 0.7016

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-03 2026-01-13     0.5025    0.5074         0.4975 0.5178   0.7008        0.7014
    1 2026-01-13 2026-03-23     0.3746    0.4581         0.6254 0.5100   0.7106        0.7245
    2 2026-03-24 2026-06-01     0.6646    0.5868         0.3354 0.4344   0.6838        0.6801
    3 2026-06-01 2026-08-07     0.4699    0.5134         0.5301 0.5138   0.6981        0.7015
    4 2026-08-07 2026-10-15     0.4781    0.4455         0.5219 0.4380   0.7043        0.6980
    5 2026-10-15 2026-12-22     0.4136    0.4812         0.5864 0.5601   0.7009        0.7043
Mean AUC 0.4957  (0.5 = coin flip)   log-loss 0.6997 vs base 0.7016

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
