import numpy as np

from trader import nn


def test_gradient_check():
    """Backprop must match numerical derivatives. This proves the calculus is right."""
    rng = np.random.default_rng(0)
    X = rng.normal(size=(32, 5))
    y = (rng.random(32) > 0.5).astype(float)
    model = nn.MLP(5, [6, 4], seed=1)
    # ReLU has a corner at exactly 0 where the derivative is undefined. With zero
    # biases some units sit right on it, so nudge biases off zero before checking.
    for layer in model.layers:
        if isinstance(layer, nn.Dense):
            layer.b[:] = rng.normal(0, 0.1, layer.b.shape)
    assert nn.gradient_check(model, X, y, l2=1e-3, samples_per_param=20) < 1e-6


def test_solves_xor():
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]] * 50, dtype=float)
    y = np.array([0, 1, 1, 0] * 50, dtype=float)
    model = nn.MLP(2, [8], seed=3)
    nn.train(model, X, y, X, y, epochs=400, batch_size=32, lr=0.02, l2=0.0, patience=400)
    assert ((model.predict_proba(X[:4]) > 0.5) == y[:4]).all()


def test_logistic_cannot_solve_xor():
    """A single neuron draws a straight line — XOR needs a hidden layer."""
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]] * 50, dtype=float)
    y = np.array([0, 1, 1, 0] * 50, dtype=float)
    model = nn.MLP(2, [], seed=0)
    nn.train(model, X, y, X, y, epochs=200, batch_size=32, lr=0.02, l2=0.0, patience=200)
    assert ((model.predict_proba(X[:4]) > 0.5) == y[:4]).mean() < 1


def test_save_load_roundtrip(tmp_path):
    rng = np.random.default_rng(0)
    X = rng.normal(size=(20, 3))
    model = nn.MLP(3, [4], seed=0)
    scaler = nn.Standardizer().fit(X)
    path = tmp_path / "m.npz"
    nn.save(path, model, scaler, {"features": ["a", "b", "c"]})
    model2, scaler2, meta = nn.load(path)
    np.testing.assert_allclose(model.predict_proba(scaler.transform(X)),
                               model2.predict_proba(scaler2.transform(X)))
    assert meta["features"] == ["a", "b", "c"]


def test_standardizer_handles_constant_column():
    X = np.column_stack([np.ones(10), np.arange(10.0)])
    Z = nn.Standardizer().fit(X).transform(X)
    assert np.isfinite(Z).all()


def test_gradient_check_with_sample_weights():
    rng = np.random.default_rng(1)
    X, y = rng.normal(size=(32, 4)), (rng.random(32) > 0.5).astype(float)
    w = rng.uniform(0.1, 1.0, 32)
    model = nn.MLP(4, [5], seed=2)
    for layer in model.layers:
        if isinstance(layer, nn.Dense):
            layer.b[:] = rng.normal(0, 0.1, layer.b.shape)
    model.loss_and_grads(X, y, 0.0, w)
    analytic = model.layers[0].dW.copy()
    eps, (i, j) = 1e-5, (1, 2)
    W = model.layers[0].W
    old = W[i, j]
    W[i, j] = old + eps; plus = model.loss_and_grads(X, y, 0.0, w)
    W[i, j] = old - eps; minus = model.loss_and_grads(X, y, 0.0, w)
    W[i, j] = old
    assert abs((plus - minus) / (2 * eps) - analytic[i, j]) < 1e-7


def test_dropout_only_while_training():
    X = np.random.default_rng(0).normal(size=(50, 3))
    model = nn.MLP(3, [32], seed=0, dropout=0.5)
    a, b = model.predict_proba(X), model.predict_proba(X)
    np.testing.assert_array_equal(a, b)                 # prediction is deterministic
    model.train_mode(True)
    assert not np.allclose(model.predict_proba(X), a)   # training randomly drops neurons
    model.train_mode(False)


def test_ensemble_averages_and_roundtrips(tmp_path):
    X = np.random.default_rng(0).normal(size=(20, 3))
    members = [nn.MLP(3, [4], seed=s) for s in range(3)]
    ens = nn.Ensemble(members)
    np.testing.assert_allclose(ens.predict_proba(X), np.mean([m.predict_proba(X) for m in members], axis=0))
    scaler = nn.Standardizer().fit(X)
    nn.save(tmp_path / "e.npz", ens, scaler, {"x": 1})
    loaded, _, _ = nn.load(tmp_path / "e.npz")
    np.testing.assert_allclose(loaded.predict_proba(X), ens.predict_proba(X))


def test_gradient_check_regression_multi_output():
    rng = np.random.default_rng(3)
    X, Y = rng.normal(size=(40, 5)), rng.normal(size=(40, 3))
    model = nn.MLP(5, [6, 4], seed=4, n_out=3, loss="mse")
    for layer in model.layers:
        if isinstance(layer, nn.Dense):
            layer.b[:] = rng.normal(0, 0.1, layer.b.shape)
    assert nn.gradient_check(model, X, Y, l2=1e-3, samples_per_param=20) < 1e-6


def test_regression_learns_a_linear_signal(tmp_path):
    rng = np.random.default_rng(0)
    X = rng.normal(size=(2000, 3))
    Y = np.column_stack([X[:, 0], 2 * X[:, 1] - X[:, 2]]) + rng.normal(0, 0.1, (2000, 2))
    model = nn.MLP(3, [16], seed=0, n_out=2, loss="mse")
    nn.train(model, X[:1500], Y[:1500], X[1500:], Y[1500:], epochs=60, lr=0.01, l2=0, patience=60)
    assert np.mean((model.predict(X[1500:]) - Y[1500:]) ** 2) < 0.05
    scaler = nn.Standardizer().fit(X)
    nn.save(tmp_path / "r.npz", nn.Ensemble([model, model]), scaler, {})
    loaded, _, _ = nn.load(tmp_path / "r.npz")
    np.testing.assert_allclose(loaded.predict(X[:5]), model.predict(X[:5]))


def _nudge_biases(model, rng):
    for layer in list(model.layers) + list(getattr(model, "conv", [])):
        if isinstance(layer, (nn.Dense, nn.Conv1D)):
            layer.b[:] = rng.normal(0, 0.1, layer.b.shape)


def test_gradient_check_pattern_net():
    """Backprop through two convolution layers, pooling and the MLP head is exact."""
    rng = np.random.default_rng(5)
    seq, feats = rng.normal(size=(12, 16, 3)), rng.normal(size=(12, 4))
    y = (rng.random(12) > 0.5).astype(float)
    model = nn.PatternNet(4, 3, [6], seed=1, filters=4, kernel=3)
    _nudge_biases(model, rng)
    assert nn.gradient_check(model, (seq, feats), y, l2=1e-3, samples_per_param=15) < 1e-6


def test_pattern_net_finds_a_shape_in_the_sequence():
    """Label = 'did the window end with 3 rising bars'. Only the sequence knows."""
    rng = np.random.default_rng(0)
    seq = rng.normal(size=(3000, 20, 1))
    y = (seq[:, -3:, 0] > 0).all(axis=1).astype(float)
    feats = rng.normal(size=(3000, 2))
    model = nn.PatternNet(2, 1, [8], seed=0, filters=8, kernel=3)
    nn.train(model, (seq[:2500], feats[:2500]), y[:2500], (seq[2500:], feats[2500:]), y[2500:],
             epochs=40, lr=0.01, l2=0, patience=40)
    from trader.train import auc
    assert auc(y[2500:], model.predict_proba((seq[2500:], feats[2500:]))) > 0.9


def test_pattern_net_save_load(tmp_path):
    rng = np.random.default_rng(1)
    seq, feats = rng.normal(size=(5, 16, 3)), rng.normal(size=(5, 4))
    model = nn.PatternNet(4, 3, [6], seed=1, filters=4, kernel=3, n_out=3, loss="mse")
    nn.save(tmp_path / "p.npz", nn.Ensemble([model]), nn.Standardizer().fit(feats), {})
    loaded, _, _ = nn.load(tmp_path / "p.npz")
    np.testing.assert_allclose(loaded.predict((seq, feats)), model.predict((seq, feats)))


def test_gradient_check_multi_output_probabilities():
    rng = np.random.default_rng(7)
    X, Y = rng.normal(size=(30, 4)), (rng.random((30, 3)) > 0.5).astype(float)
    model = nn.MLP(4, [5], seed=2, n_out=3, loss="bce")
    for layer in model.layers:
        if isinstance(layer, nn.Dense):
            layer.b[:] = rng.normal(0, 0.1, layer.b.shape)
    assert nn.gradient_check(model, X, Y, l2=1e-3, samples_per_param=20) < 1e-6
    assert model.predict(X).shape == (30, 3)
