190861 rows, 11 symbols, 2025-01-05 to 2026-12-29
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.436

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-21 2026-01-01     0.4165    0.5562         0.5835 0.5367   0.6842        0.6830
    1 2026-01-01 2026-03-15     0.3958    0.5574         0.6042 0.5209   0.6832        0.6772
    2 2026-03-15 2026-05-26     0.4346    0.5599         0.5654 0.5359   0.6830        0.6846
    3 2026-05-26 2026-08-06     0.4249    0.5531         0.5751 0.5193   0.6871        0.6824
    4 2026-08-06 2026-10-18     0.4545    0.5504         0.5455 0.4996   0.6969        0.6895
    5 2026-10-18 2026-12-29     0.3986    0.6046         0.6014 0.5669   0.6724        0.6761
Mean AUC 0.5299  (0.5 = coin flip)   log-loss 0.6845 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-21 2026-01-01  0.1477 0.5794            1.0                  0.4151
    1 2026-01-01 2026-03-15 -0.0349 0.5056            1.0                  0.3979
    2 2026-03-15 2026-05-26  0.1307 0.5530            1.0                  0.4025
    3 2026-05-26 2026-08-06  0.0384 0.5275            1.0                  0.4468
    4 2026-08-06 2026-10-18 -0.0462 0.4749            1.0                  0.4736
    5 2026-10-18 2026-12-29  0.1905 0.6142            1.0                  0.3370
Mean AUC 0.5424  (0.5 = coin flip)   IC +0.0710  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
