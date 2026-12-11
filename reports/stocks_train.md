36444 rows, 11 symbols, 2025-01-22 to 2026-12-11
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.512

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-23 2026-01-02     0.4920    0.5135         0.5080 0.5164   0.7027        0.7008
    1 2026-01-02 2026-03-12     0.4096    0.5353         0.5904 0.5526   0.6899        0.7148
    2 2026-03-13 2026-05-20     0.6082    0.5175         0.3918 0.4616   0.6968        0.6827
    3 2026-05-20 2026-07-29     0.4636    0.5084         0.5364 0.5163   0.6996        0.7008
    4 2026-07-29 2026-10-06     0.5162    0.4726         0.4838 0.4545   0.7101        0.6928
    5 2026-10-06 2026-12-11     0.3832    0.5380         0.6168 0.6160   0.6831        0.7057
Mean AUC 0.5195  (0.5 = coin flip)   log-loss 0.6971 vs base 0.6996

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-23 2026-01-02     0.4920    0.5017         0.5080 0.4969   0.7050        0.7008
    1 2026-01-02 2026-03-12     0.4096    0.4474         0.5904 0.5307   0.7077        0.7148
    2 2026-03-13 2026-05-20     0.6082    0.5348         0.3918 0.3815   0.6978        0.6827
    3 2026-05-20 2026-07-29     0.4636    0.5323         0.5364 0.5522   0.6929        0.7008
    4 2026-07-29 2026-10-06     0.5162    0.4365         0.4838 0.4196   0.7135        0.6928
    5 2026-10-06 2026-12-11     0.3832    0.4552         0.6168 0.5344   0.7038        0.7057
Mean AUC 0.4859  (0.5 = coin flip)   log-loss 0.7035 vs base 0.6996

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
