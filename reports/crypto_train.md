190861 rows, 11 symbols, 2025-01-07 to 2026-12-31
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-23 2026-01-03     0.4224    0.5577         0.5776 0.5420   0.6842        0.6839
    1 2026-01-03 2026-03-17     0.3915    0.5593         0.6085 0.5211   0.6811        0.6771
    2 2026-03-17 2026-05-28     0.4214    0.5744         0.5786 0.5238   0.6821        0.6817
    3 2026-05-28 2026-08-08     0.4348    0.5418         0.5652 0.5160   0.6893        0.6847
    4 2026-08-08 2026-10-20     0.4577    0.5476         0.5423 0.5031   0.6977        0.6902
    5 2026-10-20 2026-12-31     0.3953    0.6084         0.6047 0.5855   0.6687        0.6754
Mean AUC 0.5319  (0.5 = coin flip)   log-loss 0.6838 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-23 2026-01-03  0.1378 0.5682            1.0                  0.4182
    1 2026-01-03 2026-03-17 -0.0524 0.4953            1.0                  0.3779
    2 2026-03-17 2026-05-28  0.0909 0.5363            1.0                  0.4031
    3 2026-05-28 2026-08-08  0.0098 0.5347            1.0                  0.4501
    4 2026-08-08 2026-10-20 -0.0422 0.4769            1.0                  0.4778
    5 2026-10-20 2026-12-31  0.2039 0.6296            1.0                  0.3304
Mean AUC 0.5402  (0.5 = coin flip)   IC +0.0580  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
