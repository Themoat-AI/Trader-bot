190861 rows, 11 symbols, 2025-01-08 to 2027-01-01
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-24 2026-01-04     0.4243    0.5584         0.5757 0.5385   0.6870        0.6847
    1 2026-01-04 2026-03-18     0.3820    0.5711         0.6180 0.5274   0.6792        0.6759
    2 2026-03-18 2026-05-29     0.4280    0.5717         0.5720 0.5309   0.6829        0.6833
    3 2026-05-29 2026-08-09     0.4314    0.5436         0.5686 0.5137   0.6901        0.6839
    4 2026-08-09 2026-10-21     0.4654    0.5367         0.5346 0.5060   0.6968        0.6920
    5 2026-10-21 2027-01-01     0.3884    0.6099         0.6116 0.5946   0.6676        0.6740
Mean AUC 0.5352  (0.5 = coin flip)   log-loss 0.6839 vs base 0.6823

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-24 2026-01-04  0.1858 0.5892            1.0                  0.4126
    1 2026-01-04 2026-03-18 -0.0058 0.5195            1.0                  0.3698
    2 2026-03-18 2026-05-29  0.0593 0.5229            1.0                  0.4080
    3 2026-05-29 2026-08-09  0.0059 0.5367            1.0                  0.4481
    4 2026-08-09 2026-10-21 -0.0282 0.4840            1.0                  0.4785
    5 2026-10-21 2027-01-01  0.1622 0.6059            1.0                  0.3355
Mean AUC 0.5430  (0.5 = coin flip)   IC +0.0632  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
