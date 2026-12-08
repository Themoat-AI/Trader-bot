36378 rows, 11 symbols, 2025-01-16 to 2026-12-07
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.517

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-20 2025-12-29     0.5196    0.5204         0.4804 0.5173   0.6998        0.6947
    1 2025-12-29 2026-03-09     0.4326    0.4941         0.5674 0.5098   0.7077        0.7136
    2 2026-03-09 2026-05-14     0.5812    0.5089         0.4188 0.4342   0.7038        0.6848
    3 2026-05-14 2026-07-24     0.4620    0.5369         0.5380 0.5834   0.6881        0.7022
    4 2026-07-24 2026-09-30     0.5081    0.4436         0.4919 0.4272   0.7141        0.6940
    5 2026-09-30 2026-12-07     0.4262    0.5528         0.5738 0.6172   0.6791        0.7020
Mean AUC 0.5148  (0.5 = coin flip)   log-loss 0.6988 vs base 0.6986

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-20 2025-12-29     0.5196    0.5242         0.4804 0.5029   0.6977        0.6947
    1 2025-12-29 2026-03-09     0.4326    0.4499         0.5674 0.5670   0.7027        0.7136
    2 2026-03-09 2026-05-14     0.5812    0.4768         0.4188 0.3579   0.7144        0.6848
    3 2026-05-14 2026-07-24     0.4620    0.5364         0.5380 0.5818   0.6909        0.7022
    4 2026-07-24 2026-09-30     0.5081    0.4480         0.4919 0.4311   0.7050        0.6940
    5 2026-09-30 2026-12-07     0.4262    0.4973         0.5738 0.5302   0.6962        0.7020
Mean AUC 0.4952  (0.5 = coin flip)   log-loss 0.7012 vs base 0.6986

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
