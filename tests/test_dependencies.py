def test_trading_and_http_dependencies_import() -> None:
    from alpaca.trading.client import TradingClient
    from requests import Session

    assert callable(TradingClient)
    assert callable(Session)
