36323 rows, 11 symbols, 2025-01-23 to 2026-12-11
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.513

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-24 2026-01-05     0.4836    0.5095         0.5164 0.5087   0.7064        0.7034
    1 2026-01-05 2026-03-13     0.4046    0.4771         0.5954 0.5030   0.7099        0.7160
    2 2026-03-13 2026-05-20     0.6157    0.5237         0.3843 0.4668   0.6943        0.6820
    3 2026-05-21 2026-07-30     0.4642    0.4999         0.5358 0.5124   0.7000        0.7009
    4 2026-07-30 2026-10-06     0.5118    0.4691         0.4882 0.4469   0.7108        0.6933
    5 2026-10-06 2026-12-11     0.3814    0.5406         0.6186 0.6263   0.6800        0.7063
Mean AUC 0.5107  (0.5 = coin flip)   log-loss 0.7002 vs base 0.7003

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-24 2026-01-05     0.4836    0.4990         0.5164 0.5011   0.7089        0.7034
    1 2026-01-05 2026-03-13     0.4046    0.4438         0.5954 0.5332   0.7087        0.7160
    2 2026-03-13 2026-05-20     0.6157    0.5488         0.3843 0.4003   0.6914        0.6820
    3 2026-05-21 2026-07-30     0.4642    0.5427         0.5358 0.5593   0.6911        0.7009
    4 2026-07-30 2026-10-06     0.5118    0.4493         0.4882 0.4301   0.7086        0.6933
    5 2026-10-06 2026-12-11     0.3814    0.4674         0.6186 0.5471   0.7024        0.7063
Mean AUC 0.4952  (0.5 = coin flip)   log-loss 0.7018 vs base 0.7003

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
