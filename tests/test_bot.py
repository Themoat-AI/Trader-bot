from datetime import datetime, timezone

import numpy as np

from tests.conftest import make_bars
from trader.bot import run_cycle
from trader.journal import Journal
from trader.risk import RiskState
from trader.strategy import Params

U = {"name": "test", "asset_class": "crypto", "symbols": ["BTC/USD", "ETH/USD"], "market_symbol": "BTC/USD"}
NOW = datetime(2025, 1, 20, 0, 30, tzinfo=timezone.utc)


class FakeBroker:
    dry_run = False

    def __init__(self, positions=None):
        self.pos = positions or {}
        self.bought, self.sold = [], []
        self.buy_limits, self.sell_limits, self.cancel_calls = [], [], 0

    def market_open(self):
        return True

    def account(self):
        return {"equity": 100_000.0, "cash": 100_000.0, "last_equity": 100_000.0}

    def positions(self):
        return dict(self.pos)

    def buy(self, symbol, dollars, limit_price=None):
        self.bought.append((symbol, dollars))
        self.buy_limits.append(limit_price)
        return "id-buy"

    def sell(self, symbol, limit_price=None, qty=None):
        self.sold.append(symbol)
        self.sell_limits.append(limit_price)
        return "id-sell"

    def cancel_open_orders(self):
        self.cancel_calls += 1
        return []


class ConstModel:
    def __init__(self, p):
        self.p = p

    def predict_proba(self, X):
        return np.full(len(X), self.p)

    predict = predict_proba


class Identity:
    def transform(self, X):
        return X


def fetch(u, start, end=None):
    return make_bars(n=600)


def test_buys_when_confident(tmp_path):
    broker = FakeBroker()
    journal = Journal(tmp_path / "j.db", "test")
    acts = run_cycle(U, ConstModel(0.9), Identity(), broker, journal, RiskState(), fetch=fetch, now=NOW)
    assert {a[1] for a in acts} == {"BUY"}
    assert len(broker.bought) == 2
    assert journal.entry_time("BTC/USD") is not None


def test_sells_when_model_turns_negative(tmp_path):
    broker = FakeBroker({"BTC/USD": {"qty": 0.1, "avg_entry_price": 100.0, "market_value": 10.0}})
    journal = Journal(tmp_path / "j.db", "test")
    run_cycle(U, ConstModel(0.1), Identity(), broker, journal, RiskState(), Params(stop_loss=10),
              fetch=fetch, now=NOW)
    assert broker.sold == ["BTC/USD"] and broker.bought == []


def test_uses_only_finished_bars(tmp_path):
    from trader.bot import latest_features
    latest, _, _ = latest_features(U, fetch, now=NOW)
    assert (latest["timestamp"] <= NOW.replace(minute=0) - np.timedelta64(1, "h")).all()


def test_skips_bar_already_handled(tmp_path):
    from trader.bot import last_finished_bar
    journal = Journal(tmp_path / "j.db", "test")
    bar = last_finished_bar(NOW)
    assert str(bar) == "2025-01-19 23:00:00+00:00"
    assert not journal.has_bar(bar)
    run_cycle(U, ConstModel(0.1), Identity(), FakeBroker(), journal, RiskState(), fetch=fetch, now=NOW)
    assert journal.has_bar(bar)


def test_limit_orders_in_limit_market(tmp_path):
    lu = {**U, "order_type": "limit"}
    broker = FakeBroker()
    run_cycle(lu, ConstModel(0.9), Identity(), broker, Journal(tmp_path / "j.db", "test"), RiskState(),
              fetch=fetch, now=NOW)
    assert broker.cancel_calls == 1                      # last cycle's unfilled orders cancelled first
    assert all(p is not None and p > 0 for p in broker.buy_limits)


def test_stop_loss_sells_at_market_even_in_limit_market(tmp_path):
    lu = {**U, "order_type": "limit"}
    broker = FakeBroker({"BTC/USD": {"qty": 0.1, "avg_entry_price": 10_000.0, "market_value": 10.0}})
    run_cycle(lu, ConstModel(0.9), Identity(), broker, Journal(tmp_path / "j.db", "test"), RiskState(),
              fetch=fetch, now=NOW)
    assert broker.sold == ["BTC/USD"] and broker.sell_limits == [None]


def test_limit_prices_join_the_order_book(tmp_path):
    lu = {**U, "order_type": "limit"}
    broker = FakeBroker()
    broker.quote = lambda symbol: (99.0, 101.0)
    run_cycle(lu, ConstModel(0.9), Identity(), broker, Journal(tmp_path / "j.db", "test"), RiskState(),
              fetch=fetch, now=NOW)
    assert set(broker.buy_limits) == {99.0}                # buy at the bid


def test_think_ahead_scores_are_expected_gain_minus_fees():
    from trader.train import score_rows

    class Z:   # predicts +1 "normal move" at every horizon
        def predict(self, X):
            return np.ones((len(X), 3))

    latest, = __import__("trader.bot", fromlist=["latest_features"]).latest_features(U, fetch, now=NOW)[:1]
    u = {**U, "fee": 0.0025, "slippage": 0.0005}
    s = score_rows(Z(), Identity(), latest, "think_ahead", u)
    expected = latest["vol_24"].to_numpy() * np.sqrt(72) - 0.006
    np.testing.assert_allclose(s, expected)


def test_pattern_models_receive_recent_bar_windows(tmp_path):
    from trader.features import SEQ_CHANNELS, SEQ_LEN

    class SeqModel:
        def predict(self, X):
            seq, feats = X
            assert seq.shape == (len(feats), SEQ_LEN, len(SEQ_CHANNELS))
            return np.full(len(feats), 0.9)

    broker = FakeBroker()
    run_cycle(U, SeqModel(), Identity(), broker, Journal(tmp_path / "j.db", "test"), RiskState(),
              fetch=fetch, now=NOW, arch="pattern")
    assert len(broker.bought) == 2
