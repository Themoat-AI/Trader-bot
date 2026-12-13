190861 rows, 11 symbols, 2024-12-20 to 2026-12-13
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-05 2025-12-17     0.4037    0.5495         0.5963 0.5354   0.6951        0.6821
    1 2025-12-17 2026-02-27     0.3873    0.5377         0.6127 0.5039   0.6905        0.6766
    2 2026-02-27 2026-05-10     0.4700    0.5326         0.5300 0.5202   0.6917        0.6928
    3 2026-05-10 2026-07-22     0.4080    0.5671         0.5920 0.5097   0.6831        0.6790
    4 2026-07-22 2026-10-02     0.4658    0.5325         0.5342 0.5008   0.6997        0.6920
    5 2026-10-02 2026-12-13     0.3771    0.6210         0.6229 0.5651   0.6673        0.6719
Mean AUC 0.5225  (0.5 = coin flip)   log-loss 0.6879 vs base 0.6824

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-05 2025-12-17  0.1718 0.5765            1.0                  0.3555
    1 2025-12-17 2026-02-27  0.0402 0.5547            1.0                  0.3663
    2 2026-02-27 2026-05-10  0.1468 0.5630            1.0                  0.5176
    3 2026-05-10 2026-07-22 -0.0515 0.4922            1.0                  0.3865
    4 2026-07-22 2026-10-02 -0.0352 0.4846            1.0                  0.5135
    5 2026-10-02 2026-12-13  0.1375 0.5828            1.0                  0.2779
Mean AUC 0.5423  (0.5 = coin flip)   IC +0.0683  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
