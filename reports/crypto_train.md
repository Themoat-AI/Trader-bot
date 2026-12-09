190861 rows, 11 symbols, 2024-12-16 to 2026-12-09
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.436

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-01 2025-12-13     0.4232    0.5370         0.5768 0.5219   0.6971        0.6840
    1 2025-12-13 2026-02-23     0.3755    0.5667         0.6245 0.5041   0.6839        0.6744
    2 2026-02-23 2026-05-06     0.4613    0.5446         0.5387 0.5437   0.6868        0.6909
    3 2026-05-06 2026-07-18     0.4092    0.5687         0.5908 0.5063   0.6837        0.6790
    4 2026-07-18 2026-09-28     0.4703    0.5272         0.5297 0.4871   0.7051        0.6933
    5 2026-09-28 2026-12-09     0.3728    0.6296         0.6272 0.5690   0.6675        0.6706
Mean AUC 0.5220  (0.5 = coin flip)   log-loss 0.6874 vs base 0.6820

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-01 2025-12-13  0.1615 0.5739            1.0                  0.3746
    1 2025-12-13 2026-02-23  0.0072 0.5267            1.0                  0.3512
    2 2026-02-23 2026-05-06  0.1930 0.5822            1.0                  0.5042
    3 2026-05-06 2026-07-18 -0.0010 0.4840            1.0                  0.3882
    4 2026-07-18 2026-09-28 -0.0255 0.4882            1.0                  0.5136
    5 2026-09-28 2026-12-09  0.1455 0.5880            1.0                  0.2881
Mean AUC 0.5405  (0.5 = coin flip)   IC +0.0801  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
