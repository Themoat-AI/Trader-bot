36455 rows, 11 symbols, 2025-01-14 to 2026-12-04
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.519

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-16 2025-12-24     0.5425    0.5375         0.4575 0.5223   0.6953        0.6900
    1 2025-12-24 2026-03-05     0.4173    0.5407         0.5827 0.5303   0.7126        0.7174
    2 2026-03-06 2026-05-13     0.5926    0.5126         0.4074 0.4260   0.7023        0.6824
    3 2026-05-13 2026-07-22     0.4526    0.5153         0.5474 0.5631   0.6942        0.7041
    4 2026-07-22 2026-09-29     0.4984    0.4365         0.5016 0.4293   0.7134        0.6956
    5 2026-09-29 2026-12-04     0.4449    0.5388         0.5551 0.5982   0.6846        0.7007
Mean AUC 0.5115  (0.5 = coin flip)   log-loss 0.7004 vs base 0.6984

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-16 2025-12-24     0.5425    0.5373         0.4575 0.4976   0.6938        0.6900
    1 2025-12-24 2026-03-05     0.4173    0.4200         0.5827 0.5570   0.7120        0.7174
    2 2026-03-06 2026-05-13     0.5926    0.5183         0.4074 0.3395   0.7086        0.6824
    3 2026-05-13 2026-07-22     0.4526    0.5307         0.5474 0.5916   0.6908        0.7041
    4 2026-07-22 2026-09-29     0.4984    0.4406         0.5016 0.4350   0.7046        0.6956
    5 2026-09-29 2026-12-04     0.4449    0.4981         0.5551 0.5305   0.6959        0.7007
Mean AUC 0.4919  (0.5 = coin flip)   log-loss 0.7009 vs base 0.6984

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
