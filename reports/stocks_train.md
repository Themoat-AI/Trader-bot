36455 rows, 11 symbols, 2025-01-13 to 2026-12-03
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.521

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-15 2025-12-23     0.5527    0.5386         0.4473 0.5186   0.6942        0.6877
    1 2025-12-23 2026-03-04     0.4143    0.5424         0.5857 0.5286   0.7114        0.7183
    2 2026-03-05 2026-05-12     0.5912    0.4942         0.4088 0.4129   0.7060        0.6822
    3 2026-05-12 2026-07-21     0.4595    0.5186         0.5405 0.5684   0.6932        0.7035
    4 2026-07-21 2026-09-28     0.4871    0.4409         0.5129 0.4357   0.7127        0.6975
    5 2026-09-28 2026-12-03     0.4567    0.5365         0.5433 0.5909   0.6863        0.6998
Mean AUC 0.5092  (0.5 = coin flip)   log-loss 0.7006 vs base 0.6982

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-15 2025-12-23     0.5527    0.5551         0.4473 0.5089   0.6919        0.6877
    1 2025-12-23 2026-03-04     0.4143    0.4145         0.5857 0.5612   0.7155        0.7183
    2 2026-03-05 2026-05-12     0.5912    0.5096         0.4088 0.3431   0.7109        0.6822
    3 2026-05-12 2026-07-21     0.4595    0.5214         0.5405 0.5898   0.6916        0.7035
    4 2026-07-21 2026-09-28     0.4871    0.4324         0.5129 0.4320   0.7062        0.6975
    5 2026-09-28 2026-12-03     0.4567    0.5161         0.5433 0.5352   0.6945        0.6998
Mean AUC 0.4950  (0.5 = coin flip)   log-loss 0.7018 vs base 0.6982

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
