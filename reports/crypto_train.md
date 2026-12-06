190861 rows, 11 symbols, 2024-12-13 to 2026-12-06
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.435

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-09-28 2025-12-09     0.4372    0.5198         0.5628 0.5135   0.6997        0.6860
    1 2025-12-10 2026-02-20     0.3784    0.5656         0.6216 0.5112   0.6847        0.6750
    2 2026-02-20 2026-05-03     0.4442    0.5554         0.5558 0.5336   0.6847        0.6869
    3 2026-05-03 2026-07-14     0.4248    0.5515         0.5752 0.5074   0.6880        0.6824
    4 2026-07-14 2026-09-25     0.4651    0.5318         0.5349 0.4835   0.7034        0.6920
    5 2026-09-25 2026-12-06     0.3640    0.6303         0.6360 0.5675   0.6647        0.6683
Mean AUC 0.5195  (0.5 = coin flip)   log-loss 0.6875 vs base 0.6818

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-09-28 2025-12-09  0.1426 0.5739            1.0                  0.4107
    1 2025-12-10 2026-02-20  0.0146 0.5269            1.0                  0.3440
    2 2026-02-20 2026-05-03  0.2042 0.5914            1.0                  0.4856
    3 2026-05-03 2026-07-14 -0.1157 0.4532            1.0                  0.4069
    4 2026-07-14 2026-09-25 -0.0150 0.4993            1.0                  0.5130
    5 2026-09-25 2026-12-06  0.1264 0.5777            1.0                  0.2785
Mean AUC 0.5371  (0.5 = coin flip)   IC +0.0595  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
