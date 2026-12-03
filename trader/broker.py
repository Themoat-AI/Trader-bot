"""Thin wrapper around Alpaca's paper-trading API.

Everything the bot needs from the broker goes through these few methods, so
tests can swap in a fake broker and the rest of the code doesn't care.
"""
from trader import config


import math


def broker_symbol(symbol):
    """Alpaca reports crypto positions without the slash: BTC/USD -> BTCUSD."""
    return symbol.replace("/", "")


def round_price(price):
    """Limit prices need sensible decimals: $60,000 BTC -> cents, $0.06 DOGE -> 6 places."""
    if price >= 1000:
        return round(price, 2)
    if price >= 1:
        return round(price, 4)
    return round(price, 6)


def floor_qty(qty, decimals=9):
    """Round a quantity DOWN so we never try to spend more than we have."""
    return math.floor(qty * 10 ** decimals) / 10 ** decimals


class AlpacaBroker:
    def __init__(self, u, dry_run=True):
        from alpaca.trading.client import TradingClient

        if not config.ALPACA_API_KEY or not config.ALPACA_SECRET_KEY:
            raise SystemExit("Alpaca keys not found. Put ALPACA_API_KEY and ALPACA_SECRET_KEY in .env")
        self.u, self.dry_run = u, dry_run
        self.client = TradingClient(config.ALPACA_API_KEY, config.ALPACA_SECRET_KEY, paper=True)  # paper only
        self._by_broker_symbol = {broker_symbol(s): s for s in u["symbols"]}
        self._order_symbols = set(u["symbols"]) | set(self._by_broker_symbol)

    def account(self):
        a = self.client.get_account()
        return {"equity": float(a.equity), "cash": float(a.cash), "last_equity": float(a.last_equity)}

    def positions(self):
        """Open positions in this universe: {symbol: {qty, avg_entry_price, market_value}}."""
        out = {}
        for p in self.client.get_all_positions():
            symbol = self._by_broker_symbol.get(p.symbol)
            if symbol:
                out[symbol] = {"qty": float(p.qty_available if p.qty_available is not None else p.qty),
                               "avg_entry_price": float(p.avg_entry_price),
                               "market_value": float(p.market_value)}
        return out

    def market_open(self):
        if self.u["asset_class"] == "crypto":
            return True
        return self.client.get_clock().is_open

    def _tif(self):
        from alpaca.trading.enums import TimeInForce
        return TimeInForce.GTC if self.u["asset_class"] == "crypto" else TimeInForce.DAY

    def buy(self, symbol, dollars, limit_price=None):
        """Market order for `dollars`, or a limit order at `limit_price` (cheaper
        maker fee, but only fills if the price comes to us)."""
        if self.dry_run:
            return "dry-run"
        from alpaca.trading.enums import OrderSide
        from alpaca.trading.requests import LimitOrderRequest, MarketOrderRequest

        if limit_price:
            price = round_price(limit_price)
            request = LimitOrderRequest(symbol=symbol, qty=floor_qty(dollars / price), side=OrderSide.BUY,
                                        time_in_force=self._tif(), limit_price=price)
        else:
            request = MarketOrderRequest(symbol=symbol, notional=round(dollars, 2), side=OrderSide.BUY,
                                         time_in_force=self._tif())
        return str(self.client.submit_order(request).id)

    def sell(self, symbol, limit_price=None, qty=None):
        """Close the whole position: at market, or with a limit order at `limit_price`."""
        if self.dry_run:
            return "dry-run"
        if limit_price and qty:
            from alpaca.trading.enums import OrderSide
            from alpaca.trading.requests import LimitOrderRequest

            order = self.client.submit_order(LimitOrderRequest(
                symbol=symbol, qty=floor_qty(qty), side=OrderSide.SELL, time_in_force=self._tif(),
                limit_price=round_price(limit_price)))
            return str(order.id)
        order = self.client.close_position(broker_symbol(symbol))
        return str(getattr(order, "id", "closed"))

    def quote(self, symbol):
        """Current (bid, ask). Crypto only; returns None for stocks or on error."""
        if self.u["asset_class"] != "crypto":
            return None
        try:
            from alpaca.data.historical import CryptoHistoricalDataClient
            from alpaca.data.requests import CryptoLatestQuoteRequest

            client = CryptoHistoricalDataClient(config.ALPACA_API_KEY, config.ALPACA_SECRET_KEY)
            q = client.get_crypto_latest_quote(CryptoLatestQuoteRequest(symbol_or_symbols=symbol))[symbol]
            return float(q.bid_price), float(q.ask_price)
        except Exception:
            return None

    def cancel_open_orders(self):
        """Cancel this market's orders that are still waiting (unfilled limit orders
        from the previous cycle). Returns the symbols whose orders were cancelled."""
        if self.dry_run:
            return []
        from alpaca.trading.enums import QueryOrderStatus
        from alpaca.trading.requests import GetOrdersRequest

        cancelled = []
        for o in self.client.get_orders(GetOrdersRequest(status=QueryOrderStatus.OPEN, limit=500)):
            if o.symbol in self._order_symbols:
                self.client.cancel_order_by_id(o.id)
                cancelled.append(self._by_broker_symbol.get(o.symbol, o.symbol))
        return cancelled
