190861 rows, 11 symbols, 2025-01-02 to 2026-12-26
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-18 2025-12-29     0.4183    0.5486         0.5817 0.5335   0.6857        0.6833
    1 2025-12-29 2026-03-12     0.3932    0.5637         0.6068 0.5202   0.6810        0.6774
    2 2026-03-12 2026-05-23     0.4480    0.5482         0.5520 0.5229   0.6869        0.6878
    3 2026-05-23 2026-08-03     0.4181    0.5597         0.5819 0.5143   0.6849        0.6809
    4 2026-08-03 2026-10-15     0.4609    0.5391         0.5391 0.4923   0.6976        0.6910
    5 2026-10-15 2026-12-26     0.3968    0.6078         0.6032 0.5790   0.6703        0.6760
Mean AUC 0.5270  (0.5 = coin flip)   log-loss 0.6844 vs base 0.6827

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-18 2025-12-29  0.1741 0.5808            1.0                  0.3932
    1 2025-12-29 2026-03-12 -0.0136 0.5189            1.0                  0.3965
    2 2026-03-12 2026-05-23  0.0844 0.5313            1.0                  0.4399
    3 2026-05-23 2026-08-03  0.0018 0.5216            1.0                  0.4243
    4 2026-08-03 2026-10-15 -0.0503 0.4743            1.0                  0.4834
    5 2026-10-15 2026-12-26  0.2124 0.6286            1.0                  0.3362
Mean AUC 0.5426  (0.5 = coin flip)   IC +0.0681  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
