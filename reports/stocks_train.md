36507 rows, 11 symbols, 2025-02-03 to 2026-12-24
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.517

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-05 2026-01-14     0.4990    0.5347         0.5010 0.5415   0.6964        0.7019
    1 2026-01-15 2026-03-25     0.3719    0.5036         0.6281 0.5207   0.6959        0.7248
    2 2026-03-25 2026-06-02     0.6706    0.5643         0.3294 0.4800   0.6843        0.6798
    3 2026-06-02 2026-08-11     0.4778    0.4630         0.5222 0.4441   0.7182        0.7003
    4 2026-08-11 2026-10-16     0.4811    0.4587         0.5189 0.4513   0.7072        0.6977
    5 2026-10-16 2026-12-24     0.4265    0.5200         0.5735 0.5814   0.6895        0.7025
Mean AUC 0.5032  (0.5 = coin flip)   log-loss 0.6986 vs base 0.7012

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-05 2026-01-14     0.4990    0.5325         0.5010 0.5414   0.6958        0.7019
    1 2026-01-15 2026-03-25     0.3719    0.4529         0.6281 0.4850   0.7153        0.7248
    2 2026-03-25 2026-06-02     0.6706    0.6019         0.3294 0.4651   0.6818        0.6798
    3 2026-06-02 2026-08-11     0.4778    0.5230         0.5222 0.5050   0.7017        0.7003
    4 2026-08-11 2026-10-16     0.4811    0.4493         0.5189 0.4470   0.7016        0.6977
    5 2026-10-16 2026-12-24     0.4265    0.4800         0.5735 0.5475   0.6999        0.7025
Mean AUC 0.4985  (0.5 = coin flip)   log-loss 0.6993 vs base 0.7012

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
