190861 rows, 11 symbols, 2024-12-29 to 2026-12-22
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-14 2025-12-25     0.4058    0.5529         0.5942 0.5404   0.6865        0.6824
    1 2025-12-25 2026-03-08     0.3848    0.5647         0.6152 0.5183   0.6823        0.6758
    2 2026-03-08 2026-05-19     0.4535    0.5506         0.5465 0.5445   0.6856        0.6891
    3 2026-05-19 2026-07-30     0.4252    0.5533         0.5748 0.5233   0.6857        0.6826
    4 2026-07-30 2026-10-11     0.4659    0.5341         0.5341 0.4942   0.6989        0.6921
    5 2026-10-11 2026-12-22     0.3781    0.6260         0.6219 0.5816   0.6662        0.6720
Mean AUC 0.5337  (0.5 = coin flip)   log-loss 0.6842 vs base 0.6823

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-14 2025-12-25  0.1913 0.5889            1.0                  0.3890
    1 2025-12-25 2026-03-08 -0.0094 0.5192            1.0                  0.3752
    2 2026-03-08 2026-05-19  0.0632 0.5270            1.0                  0.4735
    3 2026-05-19 2026-07-30 -0.0024 0.4947            1.0                  0.4083
    4 2026-07-30 2026-10-11 -0.0634 0.4715            1.0                  0.5056
    5 2026-10-11 2026-12-22  0.1958 0.6176            1.0                  0.3116
Mean AUC 0.5365  (0.5 = coin flip)   IC +0.0625  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
