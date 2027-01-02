190861 rows, 11 symbols, 2025-01-09 to 2027-01-02
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-25 2026-01-05     0.4245    0.5598         0.5755 0.5422   0.6870        0.6849
    1 2026-01-05 2026-03-19     0.3736    0.5783         0.6264 0.5413   0.6778        0.6748
    2 2026-03-19 2026-05-30     0.4364    0.5660         0.5636 0.5381   0.6837        0.6851
    3 2026-05-30 2026-08-10     0.4249    0.5523         0.5751 0.5130   0.6881        0.6824
    4 2026-08-10 2026-10-22     0.4629    0.5425         0.5371 0.5148   0.6955        0.6914
    5 2026-10-22 2027-01-02     0.3911    0.6090         0.6089 0.5851   0.6690        0.6748
Mean AUC 0.5391  (0.5 = coin flip)   log-loss 0.6835 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-25 2026-01-05  0.1650 0.5823            1.0                  0.4006
    1 2026-01-05 2026-03-19 -0.0325 0.5083            1.0                  0.3699
    2 2026-03-19 2026-05-30  0.0530 0.5203            1.0                  0.4078
    3 2026-05-30 2026-08-10  0.0260 0.5436            1.0                  0.4492
    4 2026-08-10 2026-10-22 -0.0208 0.4874            1.0                  0.4764
    5 2026-10-22 2027-01-02  0.1560 0.6010            1.0                  0.3420
Mean AUC 0.5405  (0.5 = coin flip)   IC +0.0578  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
