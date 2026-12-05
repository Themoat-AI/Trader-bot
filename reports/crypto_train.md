190861 rows, 11 symbols, 2024-12-12 to 2026-12-05
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.435

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-27 2025-12-08     0.4427    0.5185         0.5573 0.5145   0.7014        0.6871
    1 2025-12-09 2026-02-19     0.3753    0.5678         0.6247 0.5166   0.6845        0.6745
    2 2026-02-19 2026-05-02     0.4478    0.5480         0.5522 0.5215   0.6873        0.6878
    3 2026-05-02 2026-07-13     0.4215    0.5534         0.5785 0.4986   0.6883        0.6817
    4 2026-07-13 2026-09-24     0.4656    0.5316         0.5344 0.4986   0.7020        0.6922
    5 2026-09-24 2026-12-05     0.3707    0.6302         0.6293 0.5627   0.6667        0.6699
Mean AUC 0.5188  (0.5 = coin flip)   log-loss 0.6884 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-09-27 2025-12-08  0.1549 0.5804            1.0                  0.4179
    1 2025-12-09 2026-02-19  0.0157 0.5288            1.0                  0.3426
    2 2026-02-19 2026-05-02  0.2154 0.5963            1.0                  0.4793
    3 2026-05-02 2026-07-13 -0.1060 0.4594            1.0                  0.4152
    4 2026-07-13 2026-09-24 -0.0266 0.4908            1.0                  0.5074
    5 2026-09-24 2026-12-05  0.1221 0.5706            1.0                  0.2899
Mean AUC 0.5377  (0.5 = coin flip)   IC +0.0626  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
