190861 rows, 11 symbols, 2025-01-03 to 2026-12-27
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-19 2025-12-30     0.4093    0.5650         0.5907 0.5428   0.6828        0.6816
    1 2025-12-30 2026-03-13     0.3991    0.5572         0.6009 0.5188   0.6823        0.6781
    2 2026-03-13 2026-05-24     0.4413    0.5578         0.5587 0.5287   0.6850        0.6862
    3 2026-05-24 2026-08-04     0.4214    0.5587         0.5786 0.5158   0.6858        0.6816
    4 2026-08-04 2026-10-16     0.4621    0.5405         0.5379 0.5081   0.6975        0.6913
    5 2026-10-16 2026-12-27     0.3919    0.6106         0.6081 0.5740   0.6695        0.6747
Mean AUC 0.5314  (0.5 = coin flip)   log-loss 0.6838 vs base 0.6823

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-19 2025-12-30  0.1770 0.5818            1.0                  0.3947
    1 2025-12-30 2026-03-13 -0.0041 0.5248            1.0                  0.3978
    2 2026-03-13 2026-05-24  0.0891 0.5344            1.0                  0.4300
    3 2026-05-24 2026-08-04 -0.0137 0.5131            1.0                  0.4282
    4 2026-08-04 2026-10-16 -0.0545 0.4734            1.0                  0.4823
    5 2026-10-16 2026-12-27  0.1699 0.6044            1.0                  0.3406
Mean AUC 0.5386  (0.5 = coin flip)   IC +0.0606  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
