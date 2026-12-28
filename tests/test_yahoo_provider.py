"""Tests hors ligne : Yahoo Finance est remplacé par un faux objet."""

import pandas as pd
import pytest

from data import yahoo_provider


def use_fake_history(monkeypatch, history):
    class FakeTicker:
        def __init__(self, symbol):
            pass

        def history(self, **kwargs):
            return history

    monkeypatch.setattr(yahoo_provider.yf, "Ticker", FakeTicker)


def test_rows_are_normalized_and_missing_values_dropped(monkeypatch):
    history = pd.DataFrame(
        {
            "Open": [1, 1],
            "High": [2, 2],
            "Low": [0.5, 0.5],
            "Close": [1.5, None],
            "Volume": [10, 10],
        },
        index=pd.to_datetime(["2026-09-01", "2026-09-02"]),
    )
    use_fake_history(monkeypatch, history)

    rows = yahoo_provider.fetch_yahoo_prices("^GSPC", "SP500")

    assert rows == [
        {
            "date": "2026-09-01",
            "ticker": "SP500",
            "open": 1.0,
            "high": 2.0,
            "low": 0.5,
            "close": 1.5,
            "volume": 10,
        }
    ]


def test_empty_history_raises(monkeypatch):
    use_fake_history(monkeypatch, pd.DataFrame())

    with pytest.raises(ValueError):
        yahoo_provider.fetch_yahoo_prices("JPM", "JPM")
