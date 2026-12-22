36379 rows, 11 symbols, 2025-01-31 to 2026-12-21
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.514

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-03 2026-01-13     0.5017    0.5353         0.4983 0.5334   0.7001        0.7017
    1 2026-01-13 2026-03-23     0.3765    0.4746         0.6235 0.4997   0.7070        0.7240
    2 2026-03-23 2026-05-29     0.6608    0.5523         0.3392 0.4635   0.6873        0.6801
    3 2026-05-29 2026-08-07     0.4729    0.4760         0.5271 0.4610   0.7146        0.7010
    4 2026-08-07 2026-10-14     0.4768    0.4642         0.5232 0.4636   0.7047        0.6981
    5 2026-10-14 2026-12-21     0.4010    0.5391         0.5990 0.6266   0.6814        0.7059
Mean AUC 0.5080  (0.5 = coin flip)   log-loss 0.6992 vs base 0.7018

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-03 2026-01-13     0.5017    0.5066         0.4983 0.5135   0.7025        0.7017
    1 2026-01-13 2026-03-23     0.3765    0.4526         0.6235 0.5219   0.7114        0.7240
    2 2026-03-23 2026-05-29     0.6608    0.5946         0.3392 0.4234   0.6839        0.6801
    3 2026-05-29 2026-08-07     0.4729    0.5260         0.5271 0.5202   0.6973        0.7010
    4 2026-08-07 2026-10-14     0.4768    0.4356         0.5232 0.4240   0.7054        0.6981
    5 2026-10-14 2026-12-21     0.4010    0.4772         0.5990 0.5821   0.7013        0.7059
Mean AUC 0.4975  (0.5 = coin flip)   log-loss 0.7003 vs base 0.7018

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
