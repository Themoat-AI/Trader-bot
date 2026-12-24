190861 rows, 11 symbols, 2024-12-31 to 2026-12-24
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-16 2025-12-27     0.4242    0.5450         0.5758 0.5373   0.6870        0.6848
    1 2025-12-27 2026-03-10     0.3881    0.5586         0.6119 0.5213   0.6829        0.6767
    2 2026-03-10 2026-05-21     0.4505    0.5462         0.5495 0.5274   0.6870        0.6883
    3 2026-05-21 2026-08-01     0.4157    0.5578         0.5843 0.5192   0.6847        0.6806
    4 2026-08-01 2026-10-13     0.4665    0.5323         0.5335 0.4962   0.7002        0.6922
    5 2026-10-13 2026-12-24     0.3862    0.6178         0.6138 0.5818   0.6691        0.6739
Mean AUC 0.5305  (0.5 = coin flip)   log-loss 0.6852 vs base 0.6828

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-16 2025-12-27  0.1947 0.5897            1.0                  0.4075
    1 2025-12-27 2026-03-10  0.0153 0.5326            1.0                  0.3826
    2 2026-03-10 2026-05-21  0.0466 0.5164            1.0                  0.4544
    3 2026-05-21 2026-08-01 -0.0063 0.5081            1.0                  0.4140
    4 2026-08-01 2026-10-13 -0.0541 0.4787            1.0                  0.4961
    5 2026-10-13 2026-12-24  0.1833 0.6185            1.0                  0.3139
Mean AUC 0.5406  (0.5 = coin flip)   IC +0.0633  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
