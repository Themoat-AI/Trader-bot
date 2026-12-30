36508 rows, 11 symbols, 2025-02-05 to 2026-12-29
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.517

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-07 2026-01-16     0.4859    0.5249         0.5141 0.5366   0.6994        0.7043
    1 2026-01-20 2026-03-27     0.3798    0.4923         0.6202 0.5050   0.7017        0.7218
    2 2026-03-27 2026-06-04     0.6531    0.5676         0.3469 0.4837   0.6827        0.6818
    3 2026-06-04 2026-08-13     0.4918    0.4554         0.5082 0.4406   0.7193        0.6978
    4 2026-08-13 2026-10-20     0.4781    0.4592         0.5219 0.4546   0.7071        0.6980
    5 2026-10-20 2026-12-29     0.4436    0.5218         0.5564 0.5735   0.6895        0.7003
Mean AUC 0.4990  (0.5 = coin flip)   log-loss 0.7000 vs base 0.7007

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-07 2026-01-16     0.4859    0.4996         0.5141 0.5098   0.7023        0.7043
    1 2026-01-20 2026-03-27     0.3798    0.4554         0.6202 0.4894   0.7204        0.7218
    2 2026-03-27 2026-06-04     0.6531    0.6114         0.3469 0.4806   0.6799        0.6818
    3 2026-06-04 2026-08-13     0.4918    0.5052         0.5082 0.4855   0.7090        0.6978
    4 2026-08-13 2026-10-20     0.4781    0.4548         0.5219 0.4554   0.7008        0.6980
    5 2026-10-20 2026-12-29     0.4436    0.5132         0.5564 0.5666   0.6948        0.7003
Mean AUC 0.4979  (0.5 = coin flip)   log-loss 0.7012 vs base 0.7007

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
