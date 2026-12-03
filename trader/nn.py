"""A neural network written from scratch with NumPy.

No PyTorch — every forward pass, gradient and weight update is here, so you can
read exactly how backpropagation works.

    input -> Dense -> ReLU -> Dense -> ReLU -> Dense -> (logit) -> sigmoid = P(up)
"""
import json

import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))


class Dense:
    """y = x @ W + b"""

    def __init__(self, n_in, n_out, rng):
        # He initialization keeps signals a sensible size through ReLU layers
        self.W = rng.normal(0, np.sqrt(2 / n_in), size=(n_in, n_out))
        self.b = np.zeros(n_out)

    def forward(self, x):
        self.x = x                     # remember the input; backward needs it
        return x @ self.W + self.b

    def backward(self, grad_out):
        # Chain rule: how much did each weight contribute to the loss?
        self.dW = self.x.T @ grad_out
        self.db = grad_out.sum(axis=0)
        return grad_out @ self.W.T     # pass the gradient to the previous layer

    def params(self):
        return [self.W, self.b]

    def grads(self):
        return [self.dW, self.db]


class ReLU:
    def forward(self, x):
        self.mask = x > 0
        return x * self.mask

    def backward(self, grad_out):
        return grad_out * self.mask    # slope is 1 where x > 0, else 0

    def params(self):
        return []

    def grads(self):
        return []


class Dropout:
    """During training, randomly switch off a fraction of neurons each step so
    the network can't rely on any single one (less memorizing of noise).
    Does nothing at prediction time."""

    def __init__(self, rate, rng):
        self.rate, self.rng, self.training = rate, rng, False

    def forward(self, x):
        if not self.training or self.rate == 0:
            self.mask = None
            return x
        # "Inverted" dropout: scale survivors up so the average signal is unchanged.
        self.mask = (self.rng.random(x.shape) >= self.rate) / (1 - self.rate)
        return x * self.mask

    def backward(self, grad_out):
        return grad_out if self.mask is None else grad_out * self.mask

    def params(self):
        return []

    def grads(self):
        return []


def bce_with_logits(z, y, weights=None):
    """Binary cross-entropy computed from the raw logit z (numerically stable).
    `weights` lets some examples count more (e.g. recent ones).
    Returns (loss, dLoss/dz)."""
    y = y.reshape(z.shape)
    w = np.ones(len(z)) if weights is None else weights
    w = w / w.sum()
    if z.ndim == 2:                       # several yes/no questions at once: average them
        w = w[:, None] / z.shape[1]
    loss = np.sum(w * (np.maximum(z, 0) - z * y + np.log1p(np.exp(-np.abs(z)))))
    grad = w * (sigmoid(z) - y)
    return loss, grad


def mse(out, y, weights=None):
    """Mean squared error for predicting numbers (e.g. future returns at several
    horizons at once). Returns (loss, dLoss/dout)."""
    y = y.reshape(out.shape)
    w = np.ones(len(out)) if weights is None else weights
    w = (w / w.sum())[:, None]
    k = out.shape[1]
    loss = np.sum(w * (out - y) ** 2) / k
    return loss, 2 * w * (out - y) / k


def take(X, idx):
    """Rows `idx` of X, where X may be one array or a tuple of arrays (multi-input models)."""
    return tuple(x[idx] for x in X) if isinstance(X, tuple) else X[idx]


def n_rows(X):
    return len(X[0]) if isinstance(X, tuple) else len(X)


class MLP:
    """Multi-layer perceptron.
    loss="bce": one output, a probability (classification). hidden=[] gives
                logistic regression — your original one-neuron model.
    loss="mse": n_out numbers (regression), e.g. returns over 1, 3 and 7 days."""

    def __init__(self, n_in, hidden, seed=0, dropout=0.0, n_out=1, loss="bce"):
        rng = np.random.default_rng(seed)
        self.loss = loss
        self.sizes = [n_in, *hidden, n_out]
        self.layers = []
        for i, (a, b) in enumerate(zip(self.sizes[:-1], self.sizes[1:])):
            self.layers.append(Dense(a, b, rng))
            if i < len(self.sizes) - 2:
                self.layers.append(ReLU())
                if dropout > 0:
                    self.layers.append(Dropout(dropout, rng))

    def train_mode(self, on):
        for layer in self.layers:
            if isinstance(layer, Dropout):
                layer.training = on

    def forward(self, X):
        out = X
        for layer in self.layers:
            out = layer.forward(out)
        return out

    def logits(self, X):
        return self.forward(X)[:, 0]

    def predict_proba(self, X):
        out = sigmoid(self.forward(X))
        return out[:, 0] if out.shape[1] == 1 else out

    def predict(self, X):
        """Probabilities for "bce" models, predicted numbers (n, n_out) for "mse"."""
        return self.predict_proba(X) if self.loss == "bce" else self.forward(X)

    def _bce_out(self, out):
        return out[:, 0] if out.shape[1] == 1 else out

    def loss_value(self, X, y, weights=None):
        out = self.forward(X)
        return (bce_with_logits(self._bce_out(out), y, weights) if self.loss == "bce"
                else mse(out, y, weights))[0]

    def backward(self, grad_out):
        grad = grad_out if grad_out.ndim == 2 else grad_out[:, None]
        for layer in reversed(self.layers):
            grad = layer.backward(grad)

    def params(self):
        return [p for layer in self.layers for p in layer.params()]

    def grads(self):
        return [g for layer in self.layers for g in layer.grads()]

    def loss_and_grads(self, X, y, l2=0.0, weights=None):
        out = self.forward(X)
        if self.loss == "bce":
            loss, grad = bce_with_logits(self._bce_out(out), y, weights)
        else:
            loss, grad = mse(out, y, weights)
        self.backward(grad)
        weights = [layer.W for layer in self.layers if isinstance(layer, Dense)]
        loss += 0.5 * l2 * sum((W ** 2).sum() for W in weights)
        for layer in self.layers:
            if isinstance(layer, Dense):
                layer.dW += l2 * layer.W   # L2 penalty discourages huge weights (overfitting)
        return loss

    def get_weights(self):
        return [p.copy() for p in self.params()]

    def set_weights(self, weights):
        for p, w in zip(self.params(), weights):
            p[...] = w


class Adam:
    """Gradient descent with momentum and per-weight step sizes."""

    def __init__(self, params, lr=1e-3, beta1=0.9, beta2=0.999, eps=1e-8):
        self.params, self.lr = params, lr
        self.b1, self.b2, self.eps = beta1, beta2, eps
        self.m = [np.zeros_like(p) for p in params]
        self.v = [np.zeros_like(p) for p in params]
        self.t = 0

    def step(self, grads):
        self.t += 1
        for p, g, m, v in zip(self.params, grads, self.m, self.v):
            m[...] = self.b1 * m + (1 - self.b1) * g
            v[...] = self.b2 * v + (1 - self.b2) * g * g
            m_hat = m / (1 - self.b1 ** self.t)
            v_hat = v / (1 - self.b2 ** self.t)
            p -= self.lr * m_hat / (np.sqrt(v_hat) + self.eps)


def train(model, X, y, X_val, y_val, epochs=30, batch_size=256, lr=1e-3, l2=1e-4,
          patience=5, seed=0, verbose=False, sample_weight=None):
    """Mini-batch training with early stopping on validation loss.
    Keeps the weights from the best validation epoch.
    sample_weight: how much each training example counts (e.g. more for recent ones)."""
    rng = np.random.default_rng(seed)
    opt = Adam(model.params(), lr=lr)
    best_loss, best_weights, bad_epochs = np.inf, model.get_weights(), 0
    history = []
    for epoch in range(epochs):
        order = rng.permutation(n_rows(X))   # shuffling WITHIN the training set is fine
        model.train_mode(True)
        for start in range(0, n_rows(X), batch_size):
            idx = order[start:start + batch_size]
            w = None if sample_weight is None else sample_weight[idx]
            model.loss_and_grads(take(X, idx), y[idx], l2, w)
            opt.step(model.grads())
        model.train_mode(False)
        train_loss = model.loss_value(X, y, sample_weight)
        val_loss = model.loss_value(X_val, y_val)
        history.append((train_loss, val_loss))
        if verbose:
            print(f"  epoch {epoch:2d}  train {train_loss:.5f}  val {val_loss:.5f}")
        if val_loss < best_loss - 1e-6:
            best_loss, best_weights, bad_epochs = val_loss, model.get_weights(), 0
        else:
            bad_epochs += 1
            if bad_epochs >= patience:
                break
    model.set_weights(best_weights)
    return history


def gradient_check(model, X, y, l2=0.0, eps=1e-5, samples_per_param=5, seed=0):
    """Compare backprop gradients with numerical ones: (L(w+e) - L(w-e)) / 2e.
    Returns the worst relative error. Below ~1e-6 means backprop is correct."""
    rng = np.random.default_rng(seed)
    model.loss_and_grads(X, y, l2)
    analytic = [g.copy() for g in model.grads()]
    worst = 0.0
    for p, g in zip(model.params(), analytic):
        for _ in range(samples_per_param):
            i = tuple(rng.integers(0, s) for s in p.shape)
            old = p[i]
            p[i] = old + eps
            plus = model.loss_and_grads(X, y, l2)
            p[i] = old - eps
            minus = model.loss_and_grads(X, y, l2)
            p[i] = old
            numeric = (plus - minus) / (2 * eps)
            denom = max(abs(numeric) + abs(g[i]), 1e-7)  # ignore float noise when both are ~0
            worst = max(worst, abs(numeric - g[i]) / denom)
    return worst


class Standardizer:
    """Scale features using TRAINING statistics only (no peeking at the future)."""

    def fit(self, X):
        self.mean = X.mean(axis=0)
        self.std = np.where(X.std(axis=0) == 0, 1.0, X.std(axis=0))
        return self

    def transform(self, X):
        return (X - self.mean) / self.std


class Ensemble:
    """Several networks trained with different random seeds; the prediction is
    their average. Individual networks are noisy guessers — averaging them gives
    steadier, better-calibrated probabilities."""

    def __init__(self, members):
        self.members = members

    @property
    def sizes(self):
        return self.members[0].sizes

    @property
    def loss(self):
        return self.members[0].loss

    def predict_proba(self, X):
        return np.mean([m.predict_proba(X) for m in self.members], axis=0)

    def predict(self, X):
        return np.mean([m.predict(X) for m in self.members], axis=0)


def save(path, model, scaler, meta):
    members = model.members if isinstance(model, Ensemble) else [model]
    arrays = {f"m{k}_p{i}": p for k, m in enumerate(members) for i, p in enumerate(m.params())}
    m0 = members[0]
    arch = ({"type": "pattern", "seq_channels": m0.seq_channels, "filters": m0.filters, "kernel": m0.kernel}
            if isinstance(m0, PatternNet) else {"type": "mlp"})
    np.savez(path, mean=scaler.mean, std=scaler.std, sizes=np.array(m0.sizes),
             n_members=len(members), loss=m0.loss, arch=json.dumps(arch), meta=json.dumps(meta), **arrays)


def load(path):
    data = np.load(path, allow_pickle=False)
    sizes = data["sizes"].tolist()
    loss = str(data["loss"]) if "loss" in data else "bce"
    arch = json.loads(str(data["arch"])) if "arch" in data else {"type": "mlp"}
    members = []
    if "n_members" in data:
        for k in range(int(data["n_members"])):
            if arch["type"] == "pattern":
                m = PatternNet(sizes[0], arch["seq_channels"], sizes[1:-1], n_out=sizes[-1], loss=loss,
                               filters=arch["filters"], kernel=arch["kernel"])
            else:
                m = MLP(sizes[0], sizes[1:-1], n_out=sizes[-1], loss=loss)
            m.set_weights([data[f"m{k}_p{i}"] for i in range(len(m.params()))])
            members.append(m)
    else:  # older single-network files
        m = MLP(sizes[0], sizes[1:-1])
        m.set_weights([data[f"p{i}"] for i in range(len(m.params()))])
        members.append(m)
    scaler = Standardizer()
    scaler.mean, scaler.std = data["mean"], data["std"]
    model = members[0] if len(members) == 1 else Ensemble(members)
    return model, scaler, json.loads(str(data["meta"]))


# ---------------------------------------------------------------------------
# Pattern-reading network: 1D convolutions over a window of recent bars
# ---------------------------------------------------------------------------
class Conv1D:
    """Slides F small "pattern detectors" (each K bars long, looking at all C
    channels) along a sequence. Input (N, L, C) -> output (N, L-K+1, F).
    Each detector learns its own shape: e.g. "three rising bars on rising volume"."""

    def __init__(self, k, c_in, filters, rng):
        self.k = k
        self.W = rng.normal(0, np.sqrt(2 / (k * c_in)), size=(k, c_in, filters))
        self.b = np.zeros(filters)

    def forward(self, x):
        n, length, c = x.shape
        self.x_shape = x.shape
        # windows[i, t] = x[i, t:t+k]  -> one row per (sample, position)
        windows = np.lib.stride_tricks.sliding_window_view(x, self.k, axis=1)   # (N, L', C, K)
        self.cols = windows.transpose(0, 1, 3, 2).reshape(-1, self.k * c)       # (N*L', K*C)
        out = self.cols @ self.W.reshape(-1, self.W.shape[2]) + self.b
        return out.reshape(n, length - self.k + 1, -1)

    def backward(self, grad_out):
        n, length, c = self.x_shape
        f = self.W.shape[2]
        g = grad_out.reshape(-1, f)
        self.dW = (self.cols.T @ g).reshape(self.W.shape)
        self.db = g.sum(axis=0)
        dcols = (g @ self.W.reshape(-1, f).T).reshape(n, length - self.k + 1, self.k, c)
        dx = np.zeros(self.x_shape)
        for j in range(self.k):                    # each window position overlaps K inputs
            dx[:, j:j + length - self.k + 1, :] += dcols[:, :, j, :]
        return dx

    def params(self):
        return [self.W, self.b]

    def grads(self):
        return [self.dW, self.db]


class GlobalAvgPool:
    """(N, L, F) -> (N, F): how strongly each pattern showed up over the window."""

    def forward(self, x):
        self.length = x.shape[1]
        return x.mean(axis=1)

    def backward(self, grad_out):
        return np.repeat(grad_out[:, None, :] / self.length, self.length, axis=1)

    def params(self):
        return []

    def grads(self):
        return []


class LastStep:
    """(N, L, F) -> (N, F): the pattern detectors' reading at the most recent bar."""

    def forward(self, x):
        self.shape = x.shape
        return x[:, -1, :]

    def backward(self, grad_out):
        g = np.zeros(self.shape)
        g[:, -1, :] = grad_out
        return g

    def params(self):
        return []

    def grads(self):
        return []


class PatternNet(MLP):
    """Reads two inputs: (sequence window, feature vector).

        sequence -> Conv -> ReLU -> Conv -> ReLU -> [average over window, last bar]
                                                          \\
        features ------------------------------------------ concat -> MLP head -> output
    """

    def __init__(self, n_feat, seq_channels, hidden, seed=0, dropout=0.0, n_out=1, loss="bce",
                 filters=8, kernel=5):
        rng = np.random.default_rng(seed + 10_000)
        self.conv = [Conv1D(kernel, seq_channels, filters, rng), ReLU(),
                     Conv1D(kernel, filters, filters, rng), ReLU()]
        self.avg, self.last = GlobalAvgPool(), LastStep()
        self.n_feat, self.seq_channels, self.filters, self.kernel = n_feat, seq_channels, filters, kernel
        super().__init__(n_feat + 2 * filters, hidden, seed=seed, dropout=dropout, n_out=n_out, loss=loss)
        self.sizes = [n_feat, *hidden, n_out]

    def forward(self, X):
        seq, feats = X
        h = seq
        for layer in self.conv:
            h = layer.forward(h)
        self._conv_out = h
        pooled = np.concatenate([self.avg.forward(h), self.last.forward(h)], axis=1)
        return super().forward(np.concatenate([feats, pooled], axis=1))

    def backward(self, grad_out):
        grad = grad_out if grad_out.ndim == 2 else grad_out[:, None]
        for layer in reversed(self.layers):
            grad = layer.backward(grad)
        g_pooled = grad[:, self.n_feat:]
        f = self.filters
        g = self.avg.backward(g_pooled[:, :f]) + self.last.backward(g_pooled[:, f:])
        for layer in reversed(self.conv):
            g = layer.backward(g)

    def loss_and_grads(self, X, y, l2=0.0, weights=None):
        loss = super().loss_and_grads(X, y, l2, weights)
        for layer in self.conv:
            if isinstance(layer, Conv1D):
                loss += 0.5 * l2 * (layer.W ** 2).sum()
                layer.dW += l2 * layer.W
        return loss

    def params(self):
        return [p for layer in self.conv for p in layer.params()] + super().params()

    def grads(self):
        return [g for layer in self.conv for g in layer.grads()] + super().grads()
