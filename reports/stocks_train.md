36456 rows, 11 symbols, 2025-01-27 to 2026-12-16
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.511

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-28 2026-01-07     0.4904    0.5187         0.5096 0.5162   0.7043        0.7034
    1 2026-01-07 2026-03-17     0.3779    0.4770         0.6221 0.5102   0.7094        0.7216
    2 2026-03-18 2026-05-26     0.6525    0.5438         0.3475 0.4588   0.6884        0.6789
    3 2026-05-26 2026-08-03     0.4682    0.4869         0.5318 0.4856   0.7103        0.7006
    4 2026-08-03 2026-10-09     0.4986    0.4786         0.5014 0.4698   0.7048        0.6948
    5 2026-10-09 2026-12-16     0.3516    0.5241         0.6484 0.6220   0.6846        0.7104
Mean AUC 0.5104  (0.5 = coin flip)   log-loss 0.7003 vs base 0.7016

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-28 2026-01-07     0.4904    0.5008         0.5096 0.5039   0.7080        0.7034
    1 2026-01-07 2026-03-17     0.3779    0.4217         0.6221 0.5297   0.7146        0.7216
    2 2026-03-18 2026-05-26     0.6525    0.5832         0.3475 0.3987   0.6856        0.6789
    3 2026-05-26 2026-08-03     0.4682    0.5290         0.5318 0.5415   0.6939        0.7006
    4 2026-08-03 2026-10-09     0.4986    0.4641         0.5014 0.4468   0.7061        0.6948
    5 2026-10-09 2026-12-16     0.3516    0.4594         0.6484 0.5389   0.7052        0.7104
Mean AUC 0.4933  (0.5 = coin flip)   log-loss 0.7022 vs base 0.7016

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
