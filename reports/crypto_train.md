190861 rows, 11 symbols, 2024-12-26 to 2026-12-19
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-11 2025-12-22     0.4166    0.5566         0.5834 0.5545   0.6856        0.6837
    1 2025-12-22 2026-03-05     0.3974    0.5516         0.6026 0.5136   0.6850        0.6785
    2 2026-03-05 2026-05-16     0.4465    0.5398         0.5535 0.4947   0.6906        0.6874
    3 2026-05-16 2026-07-27     0.4161    0.5645         0.5839 0.5195   0.6843        0.6807
    4 2026-07-27 2026-10-08     0.4623    0.5358         0.5377 0.4918   0.6992        0.6912
    5 2026-10-08 2026-12-19     0.3895    0.6190         0.6105 0.5899   0.6685        0.6746
Mean AUC 0.5273  (0.5 = coin flip)   log-loss 0.6855 vs base 0.6827

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-11 2025-12-22  0.2175 0.6060            1.0                  0.3777
    1 2025-12-22 2026-03-05 -0.0240 0.5074            1.0                  0.3815
    2 2026-03-05 2026-05-16  0.1086 0.5455            1.0                  0.4755
    3 2026-05-16 2026-07-27  0.0051 0.5085            1.0                  0.4131
    4 2026-07-27 2026-10-08 -0.0579 0.4745            1.0                  0.4997
    5 2026-10-08 2026-12-19  0.1956 0.6180            1.0                  0.3002
Mean AUC 0.5433  (0.5 = coin flip)   IC +0.0742  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
