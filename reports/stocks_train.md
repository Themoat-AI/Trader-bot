36444 rows, 11 symbols, 2025-01-10 to 2026-12-03
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.521

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-15 2025-12-22     0.5549    0.5428         0.4451 0.5207   0.6923        0.6872
    1 2025-12-22 2026-03-04     0.4203    0.5416         0.5797 0.5280   0.7126        0.7168
    2 2026-03-04 2026-05-11     0.5852    0.4907         0.4148 0.4110   0.7072        0.6831
    3 2026-05-11 2026-07-21     0.4669    0.5150         0.5331 0.5599   0.6949        0.7024
    4 2026-07-21 2026-09-25     0.4866    0.4444         0.5134 0.4418   0.7120        0.6978
    5 2026-09-25 2026-12-03     0.4487    0.5326         0.5513 0.5931   0.6862        0.7010
Mean AUC 0.5091  (0.5 = coin flip)   log-loss 0.7009 vs base 0.6981

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-15 2025-12-22     0.5549    0.5527         0.4451 0.5145   0.6931        0.6872
    1 2025-12-22 2026-03-04     0.4203    0.4217         0.5797 0.5427   0.7142        0.7168
    2 2026-03-04 2026-05-11     0.5852    0.4942         0.4148 0.3404   0.7138        0.6831
    3 2026-05-11 2026-07-21     0.4669    0.5199         0.5331 0.5743   0.6929        0.7024
    4 2026-07-21 2026-09-25     0.4866    0.4299         0.5134 0.4335   0.7050        0.6978
    5 2026-09-25 2026-12-03     0.4487    0.4954         0.5513 0.5228   0.6970        0.7010
Mean AUC 0.4880  (0.5 = coin flip)   log-loss 0.7027 vs base 0.6981

Training final model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz  (buy above 0.581, sell below 0.499)
