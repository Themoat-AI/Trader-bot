190872 rows, 11 symbols, 2025-01-06 to 2026-12-30
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.436

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-22 2026-01-02     0.4245    0.5662         0.5755 0.5525   0.6834        0.6841
    1 2026-01-02 2026-03-16     0.3972    0.5556         0.6028 0.5216   0.6826        0.6776
    2 2026-03-16 2026-05-27     0.4223    0.5756         0.5777 0.5362   0.6802        0.6817
    3 2026-05-27 2026-08-07     0.4334    0.5434         0.5666 0.5167   0.6888        0.6844
    4 2026-08-07 2026-10-19     0.4552    0.5493         0.5448 0.5020   0.6990        0.6897
    5 2026-10-19 2026-12-30     0.3922    0.6084         0.6078 0.5837   0.6684        0.6744
Mean AUC 0.5355  (0.5 = coin flip)   log-loss 0.6838 vs base 0.6820

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-22 2026-01-02  0.1556 0.5743            1.0                  0.4190
    1 2026-01-02 2026-03-16 -0.0427 0.5023            1.0                  0.3915
    2 2026-03-16 2026-05-27  0.1250 0.5480            1.0                  0.3964
    3 2026-05-27 2026-08-07  0.0314 0.5306            1.0                  0.4543
    4 2026-08-07 2026-10-19 -0.0501 0.4753            1.0                  0.4783
    5 2026-10-19 2026-12-30  0.1601 0.6036            1.0                  0.3251
Mean AUC 0.5390  (0.5 = coin flip)   IC +0.0632  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
