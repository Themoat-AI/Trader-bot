190861 rows, 11 symbols, 2024-12-30 to 2026-12-23
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-15 2025-12-26     0.4136    0.5492         0.5864 0.5427   0.6866        0.6836
    1 2025-12-26 2026-03-09     0.3890    0.5549         0.6110 0.5146   0.6823        0.6768
    2 2026-03-09 2026-05-20     0.4532    0.5454         0.5468 0.5253   0.6879        0.6890
    3 2026-05-20 2026-07-31     0.4150    0.5642         0.5850 0.5218   0.6832        0.6803
    4 2026-07-31 2026-10-12     0.4708    0.5292         0.5292 0.4993   0.7015        0.6932
    5 2026-10-12 2026-12-23     0.3796    0.6283         0.6204 0.5819   0.6666        0.6724
Mean AUC 0.5309  (0.5 = coin flip)   log-loss 0.6847 vs base 0.6826

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-15 2025-12-26  0.1889 0.5904            1.0                  0.3998
    1 2025-12-26 2026-03-09 -0.0232 0.5115            1.0                  0.3778
    2 2026-03-09 2026-05-20  0.0428 0.5164            1.0                  0.4652
    3 2026-05-20 2026-07-31 -0.0180 0.5026            1.0                  0.4069
    4 2026-07-31 2026-10-12 -0.0443 0.4832            1.0                  0.5031
    5 2026-10-12 2026-12-23  0.1924 0.6175            1.0                  0.3117
Mean AUC 0.5369  (0.5 = coin flip)   IC +0.0564  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
