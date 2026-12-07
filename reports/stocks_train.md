36301 rows, 11 symbols, 2025-01-16 to 2026-12-04
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.518

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-20 2025-12-26     0.5250    0.5242         0.4750 0.5193   0.6988        0.6935
    1 2025-12-26 2026-03-06     0.4275    0.4967         0.5725 0.5134   0.7079        0.7146
    2 2026-03-06 2026-05-14     0.5864    0.5073         0.4136 0.4301   0.7035        0.6839
    3 2026-05-14 2026-07-23     0.4576    0.5358         0.5424 0.5825   0.6891        0.7027
    4 2026-07-23 2026-09-29     0.5000    0.4463         0.5000 0.4308   0.7139        0.6951
    5 2026-09-29 2026-12-04     0.4434    0.5445         0.5566 0.6006   0.6828        0.7003
Mean AUC 0.5128  (0.5 = coin flip)   log-loss 0.6993 vs base 0.6984

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-20 2025-12-26     0.5250    0.5250         0.4750 0.4950   0.6986        0.6935
    1 2025-12-26 2026-03-06     0.4275    0.4399         0.5725 0.5554   0.7064        0.7146
    2 2026-03-06 2026-05-14     0.5864    0.5130         0.4136 0.3438   0.7085        0.6839
    3 2026-05-14 2026-07-23     0.4576    0.5264         0.5424 0.5786   0.6914        0.7027
    4 2026-07-23 2026-09-29     0.5000    0.4460         0.5000 0.4335   0.7041        0.6951
    5 2026-09-29 2026-12-04     0.4434    0.5077         0.5566 0.5309   0.6954        0.7003
Mean AUC 0.4896  (0.5 = coin flip)   log-loss 0.7007 vs base 0.6984

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
