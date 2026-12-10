190861 rows, 11 symbols, 2024-12-17 to 2026-12-10
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.436

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-02 2025-12-14     0.4141    0.5426         0.5859 0.5201   0.6944        0.6830
    1 2025-12-14 2026-02-24     0.3824    0.5591         0.6176 0.5078   0.6854        0.6758
    2 2026-02-24 2026-05-07     0.4567    0.5496         0.5433 0.5391   0.6866        0.6899
    3 2026-05-07 2026-07-19     0.4134    0.5624         0.5866 0.5099   0.6846        0.6800
    4 2026-07-19 2026-09-29     0.4706    0.5280         0.5294 0.4938   0.7036        0.6933
    5 2026-09-29 2026-12-10     0.3748    0.6264         0.6252 0.5689   0.6668        0.6711
Mean AUC 0.5233  (0.5 = coin flip)   log-loss 0.6869 vs base 0.6822

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-02 2025-12-14  0.1711 0.5899            1.0                  0.3658
    1 2025-12-14 2026-02-24 -0.0001 0.5211            1.0                  0.3635
    2 2026-02-24 2026-05-07  0.1782 0.5772            1.0                  0.5024
    3 2026-05-07 2026-07-19 -0.0047 0.4886            1.0                  0.3909
    4 2026-07-19 2026-09-29 -0.0246 0.4850            1.0                  0.5103
    5 2026-09-29 2026-12-10  0.1298 0.5798            1.0                  0.2859
Mean AUC 0.5403  (0.5 = coin flip)   IC +0.0749  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
