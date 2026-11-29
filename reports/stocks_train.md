36348 rows, 11 symbols, 2025-01-07 to 2026-11-27
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.518

Walk-forward: logistic []
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-10 2025-12-17     0.5427    0.5270         0.4573 0.4757   0.6958        0.6905
    1 2025-12-18 2026-02-27     0.4494    0.4708         0.5506 0.6096   0.7089        0.7098
    2 2026-02-27 2026-05-06     0.5680    0.5089         0.4320 0.3883   0.7025        0.6854
    3 2026-05-06 2026-07-16     0.4924    0.5243         0.5076 0.5566   0.6941        0.6974
    4 2026-07-16 2026-09-22     0.4773    0.4655         0.5227 0.4730   0.7081        0.6994
    5 2026-09-22 2026-11-27     0.4123    0.4713         0.5877 0.5345   0.7114        0.7051
Mean AUC 0.5063  (0.5 = coin flip)   log-loss 0.7034 vs base 0.6979

Walk-forward: mlp [16, 8]
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-10 2025-12-17     0.5427    0.5152         0.4573 0.4869   0.7005        0.6905
    1 2025-12-18 2026-02-27     0.4494    0.4901         0.5506 0.5624   0.6936        0.7098
    2 2026-02-27 2026-05-06     0.5680    0.5400         0.4320 0.5119   0.6926        0.6854
    3 2026-05-06 2026-07-16     0.4924    0.5229         0.5076 0.5624   0.6916        0.6974
    4 2026-07-16 2026-09-22     0.4773    0.4628         0.5227 0.4644   0.7182        0.6994
    5 2026-09-22 2026-11-27     0.4123    0.4659         0.5877 0.5103   0.7140        0.7051
Mean AUC 0.5164  (0.5 = coin flip)   log-loss 0.7017 vs base 0.6979

Training final model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
