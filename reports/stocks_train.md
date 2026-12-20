36379 rows, 11 symbols, 2025-01-30 to 2026-12-18
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.513

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-31 2026-01-12     0.5006    0.5303         0.4994 0.5291   0.7017        0.7019
    1 2026-01-12 2026-03-20     0.3752    0.4823         0.6248 0.5079   0.7061        0.7235
    2 2026-03-20 2026-05-28     0.6630    0.5537         0.3370 0.4547   0.6876        0.6792
    3 2026-05-28 2026-08-06     0.4677    0.4771         0.5323 0.4595   0.7158        0.7014
    4 2026-08-06 2026-10-13     0.4820    0.4507         0.5180 0.4480   0.7078        0.6972
    5 2026-10-13 2026-12-18     0.3832    0.5370         0.6168 0.6321   0.6822        0.7074
Mean AUC 0.5052  (0.5 = coin flip)   log-loss 0.7002 vs base 0.7018

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-31 2026-01-12     0.5006    0.5066         0.4994 0.5106   0.7036        0.7019
    1 2026-01-12 2026-03-20     0.3752    0.4400         0.6248 0.5383   0.7089        0.7235
    2 2026-03-20 2026-05-28     0.6630    0.5913         0.3370 0.4253   0.6834        0.6792
    3 2026-05-28 2026-08-06     0.4677    0.5183         0.5323 0.5215   0.6985        0.7014
    4 2026-08-06 2026-10-13     0.4820    0.4449         0.5180 0.4316   0.7045        0.6972
    5 2026-10-13 2026-12-18     0.3832    0.4795         0.6168 0.5658   0.7023        0.7074
Mean AUC 0.4989  (0.5 = coin flip)   log-loss 0.7002 vs base 0.7018

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
