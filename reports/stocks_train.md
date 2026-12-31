36508 rows, 11 symbols, 2025-02-06 to 2026-12-30
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.517

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-10 2026-01-20     0.4883    0.5238         0.5117 0.5313   0.7031        0.7032
    1 2026-01-21 2026-03-30     0.3803    0.4762         0.6197 0.4923   0.7071        0.7209
    2 2026-03-30 2026-06-05     0.6331    0.5665         0.3669 0.4868   0.6837        0.6840
    3 2026-06-05 2026-08-14     0.4951    0.4526         0.5049 0.4375   0.7206        0.6972
    4 2026-08-14 2026-10-21     0.4797    0.4671         0.5203 0.4626   0.7062        0.6978
    5 2026-10-21 2026-12-30     0.4427    0.5182         0.5573 0.5705   0.6878        0.7005
Mean AUC 0.4968  (0.5 = coin flip)   log-loss 0.7014 vs base 0.7006

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-10 2026-01-20     0.4883    0.4817         0.5117 0.5069   0.7012        0.7032
    1 2026-01-21 2026-03-30     0.3803    0.4255         0.6197 0.4730   0.7238        0.7209
    2 2026-03-30 2026-06-05     0.6331    0.5827         0.3669 0.4652   0.6845        0.6840
    3 2026-06-05 2026-08-14     0.4951    0.5044         0.5049 0.4783   0.7065        0.6972
    4 2026-08-14 2026-10-21     0.4797    0.4589         0.5203 0.4652   0.6998        0.6978
    5 2026-10-21 2026-12-30     0.4427    0.5173         0.5573 0.5799   0.6933        0.7005
Mean AUC 0.4948  (0.5 = coin flip)   log-loss 0.7015 vs base 0.7006

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
