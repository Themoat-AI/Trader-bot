190872 rows, 11 symbols, 2025-01-04 to 2026-12-28
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-20 2025-12-31     0.4072    0.5723         0.5928 0.5509   0.6817        0.6816
    1 2025-12-31 2026-03-14     0.3965    0.5502         0.6035 0.5183   0.6837        0.6774
    2 2026-03-14 2026-05-25     0.4456    0.5478         0.5544 0.5183   0.6870        0.6873
    3 2026-05-25 2026-08-05     0.4209    0.5543         0.5791 0.5211   0.6856        0.6814
    4 2026-08-05 2026-10-17     0.4575    0.5516         0.5425 0.5073   0.6989        0.6902
    5 2026-10-17 2026-12-28     0.3968    0.6038         0.6032 0.5787   0.6702        0.6758
Mean AUC 0.5324  (0.5 = coin flip)   log-loss 0.6845 vs base 0.6823

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-20 2025-12-31  0.1468 0.5734            1.0                  0.4075
    1 2025-12-31 2026-03-14 -0.0178 0.5155            1.0                  0.3979
    2 2026-03-14 2026-05-25  0.1241 0.5501            1.0                  0.4160
    3 2026-05-25 2026-08-05 -0.0039 0.5264            1.0                  0.4374
    4 2026-08-05 2026-10-17 -0.0556 0.4716            1.0                  0.4758
    5 2026-10-17 2026-12-28  0.2030 0.6183            1.0                  0.3422
Mean AUC 0.5425  (0.5 = coin flip)   IC +0.0661  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
