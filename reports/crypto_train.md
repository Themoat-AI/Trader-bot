190861 rows, 11 symbols, 2024-12-25 to 2026-12-18
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.437

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-10 2025-12-21     0.4158    0.5509         0.5842 0.5482   0.6928        0.6836
    1 2025-12-21 2026-03-04     0.3929    0.5476         0.6071 0.5102   0.6861        0.6774
    2 2026-03-04 2026-05-15     0.4516    0.5473         0.5484 0.5248   0.6876        0.6886
    3 2026-05-15 2026-07-26     0.4161    0.5627         0.5839 0.5137   0.6841        0.6807
    4 2026-07-26 2026-10-07     0.4633    0.5350         0.5367 0.4987   0.6983        0.6915
    5 2026-10-07 2026-12-18     0.3806    0.6245         0.6194 0.5789   0.6675        0.6726
Mean AUC 0.5291  (0.5 = coin flip)   log-loss 0.6861 vs base 0.6824

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-10 2025-12-21  0.2193 0.6086            1.0                  0.3833
    1 2025-12-21 2026-03-04 -0.0153 0.5096            1.0                  0.3817
    2 2026-03-04 2026-05-15  0.1513 0.5647            1.0                  0.4760
    3 2026-05-15 2026-07-26  0.0025 0.5097            1.0                  0.4115
    4 2026-07-26 2026-10-07 -0.0642 0.4703            1.0                  0.5000
    5 2026-10-07 2026-12-18  0.1735 0.6046            1.0                  0.2888
Mean AUC 0.5446  (0.5 = coin flip)   IC +0.0778  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
