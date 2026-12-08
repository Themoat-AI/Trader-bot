190861 rows, 11 symbols, 2024-12-15 to 2026-12-08
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.436

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-30 2025-12-12     0.4319    0.5255         0.5681 0.5196   0.7010        0.6854
    1 2025-12-12 2026-02-22     0.3802    0.5461         0.6198 0.5073   0.6889        0.6752
    2 2026-02-22 2026-05-05     0.4566    0.5425         0.5434 0.5402   0.6865        0.6898
    3 2026-05-05 2026-07-16     0.4066    0.5677         0.5934 0.5131   0.6830        0.6783
    4 2026-07-16 2026-09-27     0.4760    0.5210         0.5240 0.4867   0.7054        0.6946
    5 2026-09-27 2026-12-08     0.3687    0.6340         0.6313 0.5688   0.6648        0.6697
Mean AUC 0.5226  (0.5 = coin flip)   log-loss 0.6883 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-09-30 2025-12-12  0.1448 0.5784            1.0                  0.3873
    1 2025-12-12 2026-02-22  0.0029 0.5185            1.0                  0.3394
    2 2026-02-22 2026-05-05  0.2168 0.5947            1.0                  0.5063
    3 2026-05-05 2026-07-16 -0.0769 0.4760            1.0                  0.3885
    4 2026-07-16 2026-09-27 -0.0098 0.4997            1.0                  0.5179
    5 2026-09-27 2026-12-08  0.1485 0.5925            1.0                  0.2795
Mean AUC 0.5433  (0.5 = coin flip)   IC +0.0711  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
