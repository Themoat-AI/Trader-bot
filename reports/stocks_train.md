36455 rows, 11 symbols, 2025-01-24 to 2026-12-15
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.511

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-27 2026-01-06     0.4865    0.5124         0.5135 0.5096   0.7059        0.7034
    1 2026-01-06 2026-03-16     0.3907    0.4650         0.6093 0.4976   0.7152        0.7186
    2 2026-03-17 2026-05-22     0.6353    0.5367         0.3647 0.4680   0.6901        0.6807
    3 2026-05-22 2026-07-31     0.4699    0.4893         0.5301 0.4921   0.7058        0.7001
    4 2026-07-31 2026-10-08     0.5025    0.4907         0.4975 0.4663   0.7066        0.6943
    5 2026-10-08 2026-12-15     0.3607    0.5312         0.6393 0.6196   0.6833        0.7093
Mean AUC 0.5089  (0.5 = coin flip)   log-loss 0.7011 vs base 0.7011

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-27 2026-01-06     0.4865    0.4978         0.5135 0.4991   0.7086        0.7034
    1 2026-01-06 2026-03-16     0.3907    0.4137         0.6093 0.5457   0.7131        0.7186
    2 2026-03-17 2026-05-22     0.6353    0.5789         0.3647 0.4080   0.6868        0.6807
    3 2026-05-22 2026-07-31     0.4699    0.5235         0.5301 0.5524   0.6924        0.7001
    4 2026-07-31 2026-10-08     0.5025    0.4570         0.4975 0.4401   0.7073        0.6943
    5 2026-10-08 2026-12-15     0.3607    0.4541         0.6393 0.5514   0.7044        0.7093
Mean AUC 0.4995  (0.5 = coin flip)   log-loss 0.7021 vs base 0.7011

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
