"""Alpaca market-data adapters will live here."""


def get_market_snapshot(symbol: str) -> dict:
    """Return a normalized snapshot for a symbol.

    TODO: Implement with Alpaca's market data and options contracts endpoints.
    """
    raise NotImplementedError(f"Market-data adapter not implemented for {symbol}.")
