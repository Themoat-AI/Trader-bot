190872 rows, 11 symbols, 2024-12-10 to 2026-12-03
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-26 2025-12-07     0.4386    0.5108         0.5614 0.5168   0.7006        0.6865
    1 2025-12-07 2026-02-17     0.3845    0.5643         0.6155 0.5142   0.6865        0.6763
    2 2026-02-17 2026-04-30     0.4429    0.5560         0.5571 0.5220   0.6859        0.6866
    3 2026-05-01 2026-07-12     0.4221    0.5539         0.5779 0.4952   0.6880        0.6818
    4 2026-07-12 2026-09-22     0.4660    0.5307         0.5340 0.4930   0.7005        0.6921
    5 2026-09-22 2026-12-03     0.3757    0.6352         0.6243 0.5819   0.6631        0.6712
Mean AUC 0.5205  (0.5 = coin flip)   log-loss 0.6874 vs base 0.6824

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-09-26 2025-12-07  0.1434 0.5804            1.0                  0.4278
    1 2025-12-07 2026-02-17  0.0340 0.5412            1.0                  0.3404
    2 2026-02-17 2026-04-30  0.1860 0.5829            1.0                  0.4742
    3 2026-05-01 2026-07-12 -0.0320 0.4684            1.0                  0.4167
    4 2026-07-12 2026-09-22  0.0058 0.5125            1.0                  0.5104
    5 2026-09-22 2026-12-03  0.1130 0.5707            1.0                  0.3038
Mean AUC 0.5427  (0.5 = coin flip)   IC +0.0750  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
