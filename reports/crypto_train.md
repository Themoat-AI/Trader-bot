190861 rows, 11 symbols, 2024-12-23 to 2026-12-15
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-08 2025-12-19     0.4100    0.5485         0.5900 0.5391   0.6950        0.6832
    1 2025-12-19 2026-03-01     0.3849    0.5376         0.6151 0.5093   0.6901        0.6761
    2 2026-03-01 2026-05-13     0.4610    0.5357         0.5390 0.5231   0.6896        0.6907
    3 2026-05-13 2026-07-24     0.4055    0.5706         0.5945 0.5118   0.6825        0.6785
    4 2026-07-24 2026-10-04     0.4805    0.5195         0.5195 0.5016   0.7038        0.6955
    5 2026-10-04 2026-12-15     0.3650    0.6333         0.6350 0.5775   0.6663        0.6694
Mean AUC 0.5271  (0.5 = coin flip)   log-loss 0.6879 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-08 2025-12-19  0.1874 0.5893            1.0                  0.3769
    1 2025-12-19 2026-03-01  0.0156 0.5300            1.0                  0.3627
    2 2026-03-01 2026-05-13  0.1279 0.5516            1.0                  0.5012
    3 2026-05-13 2026-07-24 -0.0555 0.4924            1.0                  0.3937
    4 2026-07-24 2026-10-04 -0.0280 0.4973            1.0                  0.5171
    5 2026-10-04 2026-12-15  0.1643 0.5990            1.0                  0.2765
Mean AUC 0.5433  (0.5 = coin flip)   IC +0.0686  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
