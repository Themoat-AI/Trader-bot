190861 rows, 11 symbols, 2024-12-06 to 2026-11-29
Target: next 24 bars return > 0.60% (round-trip cost). Base rate 0.393

Walk-forward: logistic []
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-21 2025-12-02     0.3943    0.5654         0.6057 0.5122   0.6822        0.6725
    1 2025-12-03 2026-02-13     0.3351    0.6358         0.6649 0.5527   0.6540        0.6515
    2 2026-02-13 2026-04-26     0.4029    0.5975         0.5971 0.5774   0.6676        0.6742
    3 2026-04-26 2026-07-07     0.3591    0.6331         0.6409 0.4686   0.6642        0.6570
    4 2026-07-07 2026-09-18     0.4038    0.5962         0.5962 0.5182   0.6819        0.6746
    5 2026-09-18 2026-11-29     0.3463    0.6591         0.6537 0.5268   0.6506        0.6508
Mean AUC 0.5260  (0.5 = coin flip)   log-loss 0.6667 vs base 0.6634

Walk-forward: mlp [16, 8]
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-21 2025-12-02     0.3943    0.5948         0.6057 0.5261   0.6864        0.6725
    1 2025-12-03 2026-02-13     0.3351    0.6412         0.6649 0.5341   0.6613        0.6515
    2 2026-02-13 2026-04-26     0.4029    0.5873         0.5971 0.5308   0.6740        0.6742
    3 2026-04-26 2026-07-07     0.3591    0.6246         0.6409 0.4643   0.6691        0.6570
    4 2026-07-07 2026-09-18     0.4038    0.5959         0.5962 0.4942   0.6961        0.6746
    5 2026-09-18 2026-11-29     0.3463    0.6470         0.6537 0.5198   0.6537        0.6508
Mean AUC 0.5115  (0.5 = coin flip)   log-loss 0.6734 vs base 0.6634

Training final model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
