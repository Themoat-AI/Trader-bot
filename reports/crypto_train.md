190861 rows, 11 symbols, 2024-12-18 to 2026-12-11
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-04 2025-12-15     0.4125    0.5392         0.5875 0.5241   0.6964        0.6833
    1 2025-12-15 2026-02-25     0.3945    0.5293         0.6055 0.5035   0.6926        0.6781
    2 2026-02-25 2026-05-08     0.4554    0.5456         0.5446 0.5259   0.6881        0.6895
    3 2026-05-08 2026-07-20     0.4087    0.5673         0.5913 0.5049   0.6842        0.6790
    4 2026-07-20 2026-09-30     0.4684    0.5296         0.5316 0.4994   0.7026        0.6927
    5 2026-09-30 2026-12-11     0.3715    0.6239         0.6285 0.5738   0.6669        0.6705
Mean AUC 0.5219  (0.5 = coin flip)   log-loss 0.6885 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-04 2025-12-15  0.1830 0.5979            1.0                  0.3574
    1 2025-12-15 2026-02-25  0.0082 0.5298            1.0                  0.3718
    2 2026-02-25 2026-05-08  0.1853 0.5817            1.0                  0.5073
    3 2026-05-08 2026-07-20 -0.0110 0.4782            1.0                  0.3895
    4 2026-07-20 2026-09-30 -0.0273 0.4860            1.0                  0.5061
    5 2026-09-30 2026-12-11  0.1159 0.5660            1.0                  0.2827
Mean AUC 0.5399  (0.5 = coin flip)   IC +0.0757  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
