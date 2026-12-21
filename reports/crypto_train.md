190872 rows, 11 symbols, 2024-12-28 to 2026-12-21
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-13 2025-12-24     0.4045    0.5621         0.5955 0.5483   0.6841        0.6820
    1 2025-12-24 2026-03-07     0.3899    0.5524         0.6101 0.5069   0.6841        0.6765
    2 2026-03-07 2026-05-18     0.4521    0.5529         0.5479 0.5318   0.6869        0.6887
    3 2026-05-18 2026-07-29     0.4225    0.5555         0.5775 0.5156   0.6853        0.6820
    4 2026-07-29 2026-10-10     0.4647    0.5348         0.5353 0.4950   0.6992        0.6918
    5 2026-10-10 2026-12-21     0.3849    0.6211         0.6151 0.5824   0.6678        0.6733
Mean AUC 0.5300  (0.5 = coin flip)   log-loss 0.6846 vs base 0.6824

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-13 2025-12-24  0.1776 0.5851            1.0                  0.3789
    1 2025-12-24 2026-03-07  0.0080 0.5256            1.0                  0.3731
    2 2026-03-07 2026-05-18  0.0711 0.5292            1.0                  0.4755
    3 2026-05-18 2026-07-29 -0.0041 0.5044            1.0                  0.4145
    4 2026-07-29 2026-10-10 -0.0720 0.4669            1.0                  0.5073
    5 2026-10-10 2026-12-21  0.1818 0.6080            1.0                  0.3110
Mean AUC 0.5365  (0.5 = coin flip)   IC +0.0604  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
