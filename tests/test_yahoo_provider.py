
import unittest
from datetime import datetime

from src.providers.yahoo_provider import (
    YAHOO_SYMBOLS,
    fetch_yahoo_prices,
)


class TestYahooProvider(unittest.TestCase):

    def test_three_financial_series(self):
        expected_tickers = ["SP500", "JPM", "ETN"]

        self.assertEqual(
            list(YAHOO_SYMBOLS.keys()),
            expected_tickers,
        )

        for ticker, symbol in YAHOO_SYMBOLS.items():
            with self.subTest(ticker=ticker):

                rows = fetch_yahoo_prices(
                    symbol,
                    ticker,
                    period="1y",
                    interval="1d",
                )

                self.assertGreater(len(rows), 0)

                for row in rows:
                    self.assertEqual(
                        set(row.keys()),
                        {
                            "date",
                            "ticker",
                            "open",
                            "high",
                            "low",
                            "close",
                            "volume",
                        },
                    )

                    self.assertEqual(row["ticker"], ticker)

                    datetime.strptime(
                        row["date"],
                        "%Y-%m-%d",
                    )

                    self.assertIsInstance(row["open"], float)
                    self.assertIsInstance(row["high"], float)
                    self.assertIsInstance(row["low"], float)
                    self.assertIsInstance(row["close"], float)
                    self.assertIsInstance(row["volume"], int)


if __name__ == "__main__":
    unittest.main()
