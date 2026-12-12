190861 rows, 11 symbols, 2024-12-19 to 2026-12-12
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-04 2025-12-16     0.4089    0.5459         0.5911 0.5255   0.6963        0.6829
    1 2025-12-16 2026-02-26     0.3893    0.5354         0.6107 0.5067   0.6925        0.6772
    2 2026-02-26 2026-05-09     0.4619    0.5403         0.5381 0.5245   0.6897        0.6908
    3 2026-05-09 2026-07-21     0.4127    0.5637         0.5873 0.5057   0.6846        0.6801
    4 2026-07-21 2026-10-01     0.4642    0.5320         0.5358 0.4954   0.7002        0.6916
    5 2026-10-01 2026-12-12     0.3731    0.6294         0.6269 0.5710   0.6663        0.6711
Mean AUC 0.5215  (0.5 = coin flip)   log-loss 0.6883 vs base 0.6823

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-04 2025-12-16  0.1810 0.5949            1.0                  0.3522
    1 2025-12-16 2026-02-26  0.0126 0.5306            1.0                  0.3705
    2 2026-02-26 2026-05-09  0.1556 0.5676            1.0                  0.5125
    3 2026-05-09 2026-07-21 -0.0645 0.4885            1.0                  0.3904
    4 2026-07-21 2026-10-01 -0.0129 0.4940            1.0                  0.5073
    5 2026-10-01 2026-12-12  0.1270 0.5741            1.0                  0.2798
Mean AUC 0.5416  (0.5 = coin flip)   IC +0.0665  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
