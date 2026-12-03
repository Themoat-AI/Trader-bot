190861 rows, 11 symbols, 2024-12-10 to 2026-12-03
Target: next 24 bars return > 0.60% (round-trip cost). Base rate 0.394

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-25 2025-12-07     0.4009    0.5730         0.5991 0.5182   0.6903        0.6744
    1 2025-12-07 2026-02-17     0.3416    0.6170         0.6584 0.5196   0.6626        0.6545
    2 2026-02-17 2026-04-30     0.3946    0.6069         0.6054 0.5024   0.6729        0.6710
    3 2026-04-30 2026-07-12     0.3732    0.6110         0.6268 0.5021   0.6673        0.6626
    4 2026-07-12 2026-09-22     0.4089    0.5907         0.5911 0.4883   0.6859        0.6766
    5 2026-09-22 2026-12-03     0.3328    0.6810         0.6672 0.5931   0.6368        0.6460
Mean AUC 0.5206  (0.5 = coin flip)   log-loss 0.6693 vs base 0.6642

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-25 2025-12-07     0.4009    0.5992         0.5991 0.5416   0.6819        0.6744
    1 2025-12-07 2026-02-17     0.3416    0.6336         0.6584 0.5208   0.6598        0.6545
    2 2026-02-17 2026-04-30     0.3946    0.6065         0.6054 0.5602   0.6647        0.6710
    3 2026-04-30 2026-07-12     0.3732    0.6228         0.6268 0.4884   0.6648        0.6626
    4 2026-07-12 2026-09-22     0.4089    0.5909         0.5911 0.4967   0.6939        0.6766
    5 2026-09-22 2026-12-03     0.3328    0.6700         0.6672 0.5907   0.6369        0.6460
Mean AUC 0.5331  (0.5 = coin flip)   log-loss 0.6670 vs base 0.6642

Training final model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz  (buy above 0.442, sell below 0.379)
