36512 rows, 11 symbols, 2025-01-31 to 2026-12-23
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.516

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-04 2026-01-14     0.5018    0.5323         0.4982 0.5387   0.6980        0.7015
    1 2026-01-14 2026-03-24     0.3735    0.5041         0.6265 0.5297   0.6960        0.7249
    2 2026-03-24 2026-06-02     0.6678    0.5624         0.3322 0.4767   0.6853        0.6801
    3 2026-06-02 2026-08-10     0.4732    0.4652         0.5268 0.4494   0.7170        0.7010
    4 2026-08-10 2026-10-16     0.4781    0.4496         0.5219 0.4436   0.7099        0.6981
    5 2026-10-16 2026-12-23     0.4229    0.5256         0.5771 0.5995   0.6842        0.7031
Mean AUC 0.5063  (0.5 = coin flip)   log-loss 0.6984 vs base 0.7014

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-04 2026-01-14     0.5018    0.5161         0.4982 0.5198   0.7003        0.7015
    1 2026-01-14 2026-03-24     0.3735    0.4581         0.6265 0.5037   0.7137        0.7249
    2 2026-03-24 2026-06-02     0.6678    0.5990         0.3322 0.4478   0.6827        0.6801
    3 2026-06-02 2026-08-10     0.4732    0.5257         0.5268 0.5072   0.7044        0.7010
    4 2026-08-10 2026-10-16     0.4781    0.4529         0.5219 0.4431   0.7029        0.6981
    5 2026-10-16 2026-12-23     0.4229    0.4773         0.5771 0.5503   0.6998        0.7031
Mean AUC 0.4953  (0.5 = coin flip)   log-loss 0.7006 vs base 0.7014

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
