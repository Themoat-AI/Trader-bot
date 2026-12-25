190861 rows, 11 symbols, 2025-01-01 to 2026-12-25
Target: next 24 bars return > 0.30% (round-trip cost). Base rate 0.438

Walk-forward: logistic Recipe(hidden=[], ensemble=1, dropout=0.0, half_life_days=0, kind='classifier', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end  base_rate  accuracy  always_no_acc    auc  logloss  logloss_base
    0 2025-10-17 2025-12-28     0.4242    0.5509         0.5758 0.5409   0.6859        0.6844
    1 2025-12-28 2026-03-11     0.3889    0.5567         0.6111 0.5185   0.6815        0.6769
    2 2026-03-11 2026-05-22     0.4471    0.5507         0.5529 0.5173   0.6874        0.6876
    3 2026-05-22 2026-08-02     0.4193    0.5577         0.5807 0.5144   0.6851        0.6813
    4 2026-08-02 2026-10-14     0.4631    0.5352         0.5369 0.5014   0.7013        0.6915
    5 2026-10-14 2026-12-25     0.3965    0.6075         0.6035 0.5687   0.6720        0.6761
Mean AUC 0.5269  (0.5 = coin flip)   log-loss 0.6855 vs base 0.6830

Walk-forward: outlook Recipe(hidden=[16, 8], ensemble=5, dropout=0.1, half_life_days=180, kind='outlook', arch='mlp', epochs=100, patience=37)
 fold test_start   test_end      ic    auc  pred_positive  hit_rate_when_positive
    0 2025-10-17 2025-12-28  0.1484 0.5637            1.0                  0.4013
    1 2025-12-28 2026-03-11 -0.0005 0.5293            1.0                  0.3914
    2 2026-03-11 2026-05-22  0.0564 0.5186            1.0                  0.4425
    3 2026-05-22 2026-08-02 -0.0100 0.5186            1.0                  0.4224
    4 2026-08-02 2026-10-14 -0.0642 0.4735            1.0                  0.4900
    5 2026-10-14 2026-12-25  0.2124 0.6311            1.0                  0.3254
Mean AUC 0.5391  (0.5 = coin flip)   IC +0.0571  (0 = no relation to real moves)

Training final 'outlook' model on all history...
Saved /home/runner/work/Trader-bot/Trader-bot/state/models/crypto.npz
