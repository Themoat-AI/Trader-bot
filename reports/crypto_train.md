190861 rows, 11 symbols, 2024-12-23 to 2026-12-16
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-08 2025-12-20     0.4121    0.5531         0.5879 0.5401   0.6936        0.6832
    1 2025-12-20 2026-03-02     0.3873    0.5328         0.6127 0.5087   0.6912        0.6764
    2 2026-03-02 2026-05-13     0.4562    0.5325         0.5438 0.4986   0.6921        0.6897
    3 2026-05-13 2026-07-24     0.4074    0.5694         0.5926 0.5136   0.6832        0.6788
    4 2026-07-24 2026-10-05     0.4788    0.5192         0.5212 0.5031   0.7041        0.6952
    5 2026-10-05 2026-12-16     0.3674    0.6330         0.6326 0.5754   0.6655        0.6698
Mean AUC 0.5233  (0.5 = coin flip)   log-loss 0.6883 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-08 2025-12-20  0.1950 0.5917            1.0                  0.3821
    1 2025-12-20 2026-03-02  0.0231 0.5372            1.0                  0.3656
    2 2026-03-02 2026-05-13  0.1353 0.5552            1.0                  0.4933
    3 2026-05-13 2026-07-24  0.0141 0.4914            1.0                  0.4011
    4 2026-07-24 2026-10-05 -0.0402 0.4828            1.0                  0.5101
    5 2026-10-05 2026-12-16  0.1616 0.6015            1.0                  0.2768
Mean AUC 0.5433  (0.5 = coin flip)   IC +0.0815  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
