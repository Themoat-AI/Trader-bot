190861 rows, 11 symbols, 2024-12-21 to 2026-12-14
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-07 2025-12-18     0.4026    0.5477         0.5974 0.5302   0.6963        0.6824
    1 2025-12-18 2026-02-28     0.3932    0.5345         0.6068 0.5124   0.6903        0.6777
    2 2026-02-28 2026-05-11     0.4622    0.5387         0.5378 0.5160   0.6906        0.6911
    3 2026-05-11 2026-07-23     0.4080    0.5745         0.5920 0.5117   0.6819        0.6792
    4 2026-07-23 2026-10-03     0.4722    0.5265         0.5278 0.5034   0.7022        0.6934
    5 2026-10-03 2026-12-14     0.3738    0.6269         0.6262 0.5715   0.6675        0.6712
Mean AUC 0.5242  (0.5 = coin flip)   log-loss 0.6881 vs base 0.6825

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-07 2025-12-18  0.1883 0.5871            1.0                  0.3656
    1 2025-12-18 2026-02-28  0.0136 0.5309            1.0                  0.3663
    2 2026-02-28 2026-05-11  0.1543 0.5659            1.0                  0.5085
    3 2026-05-11 2026-07-23  0.0009 0.4855            1.0                  0.3854
    4 2026-07-23 2026-10-03 -0.0329 0.4933            1.0                  0.5217
    5 2026-10-03 2026-12-14  0.1667 0.5996            1.0                  0.2799
Mean AUC 0.5437  (0.5 = coin flip)   IC +0.0818  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
