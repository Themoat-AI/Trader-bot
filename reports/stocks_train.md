36508 rows, 11 symbols, 2025-02-07 to 2026-12-31
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.517

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-11 2026-01-21     0.5026    0.5174         0.4974 0.5200   0.7079        0.6999
    1 2026-01-22 2026-03-31     0.3817    0.4729         0.6183 0.4871   0.7098        0.7200
    2 2026-03-31 2026-06-08     0.6164    0.5578         0.3836 0.4863   0.6872        0.6856
    3 2026-06-08 2026-08-17     0.4964    0.4461         0.5036 0.4291   0.7230        0.6969
    4 2026-08-17 2026-10-22     0.4882    0.4696         0.5118 0.4705   0.7035        0.6968
    5 2026-10-22 2026-12-31     0.4308    0.5186         0.5692 0.5742   0.6892        0.7020
Mean AUC 0.4945  (0.5 = coin flip)   log-loss 0.7034 vs base 0.7002

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-11 2026-01-21     0.5026    0.4971         0.4974 0.5076   0.6981        0.6999
    1 2026-01-22 2026-03-31     0.3817    0.4064         0.6183 0.4409   0.7315        0.7200
    2 2026-03-31 2026-06-08     0.6164    0.5767         0.3836 0.4625   0.6867        0.6856
    3 2026-06-08 2026-08-17     0.4964    0.5038         0.5036 0.4760   0.7035        0.6969
    4 2026-08-17 2026-10-22     0.4882    0.4759         0.5118 0.4807   0.6979        0.6968
    5 2026-10-22 2026-12-31     0.4308    0.5041         0.5692 0.5708   0.6948        0.7020
Mean AUC 0.4898  (0.5 = coin flip)   log-loss 0.7021 vs base 0.7002

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
