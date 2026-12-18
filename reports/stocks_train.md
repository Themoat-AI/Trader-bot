36456 rows, 11 symbols, 2025-01-28 to 2026-12-17
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.511

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-29 2026-01-08     0.4964    0.5182         0.5036 0.5204   0.7032        0.7021
    1 2026-01-08 2026-03-18     0.3677    0.4882         0.6323 0.5259   0.7027        0.7232
    2 2026-03-19 2026-05-27     0.6624    0.5419         0.3376 0.4503   0.6888        0.6786
    3 2026-05-27 2026-08-04     0.4702    0.4863         0.5298 0.4733   0.7128        0.7003
    4 2026-08-04 2026-10-12     0.4899    0.4773         0.5101 0.4642   0.7039        0.6958
    5 2026-10-12 2026-12-17     0.3634    0.5267         0.6366 0.6171   0.6837        0.7087
Mean AUC 0.5085  (0.5 = coin flip)   log-loss 0.6992 vs base 0.7015

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-29 2026-01-08     0.4964    0.5091         0.5036 0.5155   0.7048        0.7021
    1 2026-01-08 2026-03-18     0.3677    0.4285         0.6323 0.5318   0.7128        0.7232
    2 2026-03-19 2026-05-27     0.6624    0.5835         0.3376 0.4038   0.6846        0.6786
    3 2026-05-27 2026-08-04     0.4702    0.5323         0.5298 0.5314   0.6952        0.7003
    4 2026-08-04 2026-10-12     0.4899    0.4430         0.5101 0.4329   0.7077        0.6958
    5 2026-10-12 2026-12-17     0.3634    0.4612         0.6366 0.5689   0.7044        0.7087
Mean AUC 0.4974  (0.5 = coin flip)   log-loss 0.7016 vs base 0.7015

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
