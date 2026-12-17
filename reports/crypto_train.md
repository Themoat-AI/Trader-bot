190861 rows, 11 symbols, 2024-12-24 to 2026-12-17
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.436

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-09 2025-12-20     0.4091    0.5526         0.5909 0.5376   0.6923        0.6825
    1 2025-12-20 2026-03-03     0.3879    0.5387         0.6121 0.5135   0.6888        0.6765
    2 2026-03-03 2026-05-14     0.4636    0.5372         0.5364 0.5194   0.6905        0.6915
    3 2026-05-14 2026-07-25     0.4073    0.5708         0.5927 0.5118   0.6824        0.6786
    4 2026-07-25 2026-10-06     0.4724    0.5251         0.5276 0.4991   0.7015        0.6938
    5 2026-10-06 2026-12-17     0.3686    0.6340         0.6314 0.5732   0.6646        0.6698
Mean AUC 0.5258  (0.5 = coin flip)   log-loss 0.6867 vs base 0.6821

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-09 2025-12-20  0.1898 0.5918            1.0                  0.3832
    1 2025-12-20 2026-03-03  0.0100 0.5244            1.0                  0.3744
    2 2026-03-03 2026-05-14  0.1413 0.5601            1.0                  0.4835
    3 2026-05-14 2026-07-25 -0.0114 0.4913            1.0                  0.4071
    4 2026-07-25 2026-10-06 -0.0430 0.4790            1.0                  0.5041
    5 2026-10-06 2026-12-17  0.1587 0.5962            1.0                  0.2787
Mean AUC 0.5405  (0.5 = coin flip)   IC +0.0742  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
