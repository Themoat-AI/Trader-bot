190861 rows, 11 symbols, 2024-12-14 to 2026-12-07
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.436

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-29 2025-12-11     0.4307    0.5195         0.5693 0.5126   0.7008        0.6853
    1 2025-12-11 2026-02-21     0.3877    0.5631         0.6123 0.5112   0.6860        0.6771
    2 2026-02-21 2026-05-04     0.4438    0.5473         0.5562 0.5204   0.6867        0.6868
    3 2026-05-04 2026-07-15     0.4188    0.5552         0.5812 0.5041   0.6867        0.6811
    4 2026-07-15 2026-09-26     0.4707    0.5263         0.5293 0.4837   0.7028        0.6933
    5 2026-09-26 2026-12-07     0.3692    0.6331         0.6308 0.5784   0.6645        0.6698
Mean AUC 0.5184  (0.5 = coin flip)   log-loss 0.6879 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-09-29 2025-12-11  0.1307 0.5688            1.0                  0.3979
    1 2025-12-11 2026-02-21  0.0085 0.5346            1.0                  0.3433
    2 2026-02-21 2026-05-04  0.2202 0.5979            1.0                  0.4975
    3 2026-05-04 2026-07-15 -0.0986 0.4676            1.0                  0.3953
    4 2026-07-15 2026-09-26 -0.0164 0.4990            1.0                  0.5154
    5 2026-09-26 2026-12-07  0.1428 0.5846            1.0                  0.2751
Mean AUC 0.5421  (0.5 = coin flip)   IC +0.0645  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
