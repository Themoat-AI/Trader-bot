190861 rows, 11 symbols, 2024-12-27 to 2026-12-20
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-12 2025-12-23     0.4037    0.5533         0.5963 0.5391   0.6867        0.6816
    1 2025-12-23 2026-03-06     0.3974    0.5506         0.6026 0.5121   0.6846        0.6784
    2 2026-03-06 2026-05-17     0.4489    0.5568         0.5511 0.5389   0.6854        0.6880
    3 2026-05-17 2026-07-28     0.4201    0.5602         0.5799 0.5121   0.6851        0.6816
    4 2026-07-28 2026-10-09     0.4609    0.5384         0.5391 0.4930   0.6982        0.6909
    5 2026-10-09 2026-12-20     0.3935    0.6117         0.6065 0.5721   0.6704        0.6754
Mean AUC 0.5279  (0.5 = coin flip)   log-loss 0.6851 vs base 0.6826

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-12 2025-12-23  0.2117 0.6020            1.0                  0.3701
    1 2025-12-23 2026-03-06  0.0140 0.5284            1.0                  0.3759
    2 2026-03-06 2026-05-17  0.0774 0.5314            1.0                  0.4758
    3 2026-05-17 2026-07-28  0.0197 0.5179            1.0                  0.4193
    4 2026-07-28 2026-10-09 -0.0714 0.4668            1.0                  0.5002
    5 2026-10-09 2026-12-20  0.1994 0.6202            1.0                  0.3073
Mean AUC 0.5445  (0.5 = coin flip)   IC +0.0751  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
