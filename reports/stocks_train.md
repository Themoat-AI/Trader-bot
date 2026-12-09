36444 rows, 11 symbols, 2025-01-16 to 2026-12-09
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.515

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-21 2025-12-30     0.5127    0.5168         0.4873 0.5136   0.7010        0.6963
    1 2025-12-30 2026-03-10     0.4263    0.4877         0.5737 0.5037   0.7098        0.7147
    2 2026-03-10 2026-05-15     0.5863    0.5145         0.4137 0.4461   0.7019        0.6846
    3 2026-05-18 2026-07-27     0.4603    0.5306         0.5397 0.5726   0.6890        0.7024
    4 2026-07-27 2026-10-01     0.5233    0.4499         0.4767 0.4328   0.7140        0.6921
    5 2026-10-01 2026-12-09     0.4071    0.5557         0.5929 0.6200   0.6805        0.7033
Mean AUC 0.5148  (0.5 = coin flip)   log-loss 0.6994 vs base 0.6989

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-21 2025-12-30     0.5127    0.5234         0.4873 0.5055   0.7003        0.6963
    1 2025-12-30 2026-03-10     0.4263    0.4488         0.5737 0.5597   0.7037        0.7147
    2 2026-03-10 2026-05-15     0.5863    0.4923         0.4137 0.3601   0.7068        0.6846
    3 2026-05-18 2026-07-27     0.4603    0.5229         0.5397 0.5679   0.6925        0.7024
    4 2026-07-27 2026-10-01     0.5233    0.4491         0.4767 0.4306   0.7089        0.6921
    5 2026-10-01 2026-12-09     0.4071    0.4677         0.5929 0.5343   0.7009        0.7033
Mean AUC 0.4930  (0.5 = coin flip)   log-loss 0.7022 vs base 0.6989

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
