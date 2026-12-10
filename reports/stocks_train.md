36444 rows, 11 symbols, 2025-01-17 to 2026-12-10
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.514

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-22 2025-12-31     0.5014    0.5182         0.4986 0.5156   0.7017        0.6986
    1 2025-12-31 2026-03-11     0.4154    0.5030         0.5846 0.5297   0.7000        0.7154
    2 2026-03-11 2026-05-19     0.6005    0.5216         0.3995 0.4629   0.6976        0.6833
    3 2026-05-19 2026-07-28     0.4609    0.5207         0.5391 0.5477   0.6939        0.7018
    4 2026-07-28 2026-10-02     0.5255    0.4611         0.4745 0.4406   0.7126        0.6919
    5 2026-10-02 2026-12-10     0.3953    0.5507         0.6047 0.6268   0.6789        0.7043
Mean AUC 0.5205  (0.5 = coin flip)   log-loss 0.6975 vs base 0.6992

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-22 2025-12-31     0.5014    0.5129         0.4986 0.4983   0.7031        0.6986
    1 2025-12-31 2026-03-11     0.4154    0.4477         0.5846 0.5417   0.7078        0.7154
    2 2026-03-11 2026-05-19     0.6005    0.5211         0.3995 0.3819   0.7009        0.6833
    3 2026-05-19 2026-07-28     0.4609    0.5400         0.5391 0.5660   0.6919        0.7018
    4 2026-07-28 2026-10-02     0.5255    0.4433         0.4745 0.4177   0.7098        0.6919
    5 2026-10-02 2026-12-10     0.3953    0.4626         0.6047 0.5408   0.7031        0.7043
Mean AUC 0.4911  (0.5 = coin flip)   log-loss 0.7028 vs base 0.6992

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
