190861 rows, 11 symbols, 2024-12-11 to 2026-12-04
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.436

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-26 2025-12-08     0.4381    0.5064         0.5619 0.5082   0.7017        0.6862
    1 2025-12-08 2026-02-18     0.3779    0.5719         0.6221 0.5150   0.6865        0.6748
    2 2026-02-18 2026-05-01     0.4461    0.5565         0.5539 0.5330   0.6852        0.6874
    3 2026-05-01 2026-07-12     0.4196    0.5555         0.5804 0.4955   0.6883        0.6812
    4 2026-07-12 2026-09-23     0.4661    0.5316         0.5339 0.5020   0.7017        0.6922
    5 2026-09-23 2026-12-04     0.3767    0.6328         0.6233 0.5815   0.6641        0.6714
Mean AUC 0.5225  (0.5 = coin flip)   log-loss 0.6879 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-09-26 2025-12-08  0.1524 0.5754            1.0                  0.4270
    1 2025-12-08 2026-02-18  0.0121 0.5263            1.0                  0.3348
    2 2026-02-18 2026-05-01  0.1982 0.5888            1.0                  0.4788
    3 2026-05-01 2026-07-12 -0.0873 0.4586            1.0                  0.4159
    4 2026-07-12 2026-09-23  0.0147 0.5142            1.0                  0.5086
    5 2026-09-23 2026-12-04  0.1125 0.5666            1.0                  0.2992
Mean AUC 0.5383  (0.5 = coin flip)   IC +0.0671  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
