36430 rows, 11 symbols, 2025-02-04 to 2026-12-24
Target: next 24 bars return > 0.10% (round-trip cost). Base rate 0.516

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-05 2026-01-15     0.4956    0.5328         0.5044 0.5398   0.6969        0.7023
    1 2026-01-15 2026-03-25     0.3716    0.4973         0.6284 0.5135   0.6985        0.7241
    2 2026-03-25 2026-06-03     0.6726    0.5647         0.3274 0.4764   0.6839        0.6798
    3 2026-06-03 2026-08-11     0.4806    0.4617         0.5194 0.4506   0.7184        0.6998
    4 2026-08-11 2026-10-16     0.4815    0.4510         0.5185 0.4457   0.7081        0.6976
    5 2026-10-16 2026-12-24     0.4261    0.5229         0.5739 0.5842   0.6885        0.7023
Mean AUC 0.5017  (0.5 = coin flip)   log-loss 0.6991 vs base 0.7010

Walk-forward: ensemble Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-11-05 2026-01-15     0.4956    0.5231         0.5044 0.5386   0.6969        0.7023
    1 2026-01-15 2026-03-25     0.3716    0.4570         0.6284 0.4890   0.7128        0.7241
    2 2026-03-25 2026-06-03     0.6726    0.6056         0.3274 0.4602   0.6812        0.6798
    3 2026-06-03 2026-08-11     0.4806    0.5137         0.5194 0.4895   0.7063        0.6998
    4 2026-08-11 2026-10-16     0.4815    0.4510         0.5185 0.4482   0.7018        0.6976
    5 2026-10-16 2026-12-24     0.4261    0.4733         0.5739 0.5528   0.7010        0.7023
Mean AUC 0.4964  (0.5 = coin flip)   log-loss 0.7000 vs base 0.7010

Training final 'ensemble' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/stocks.npz
