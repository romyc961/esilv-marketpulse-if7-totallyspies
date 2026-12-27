import yfinance as yf

YAHOO_SYMBOLS = {
    "SP500": "^GSPC",
    "JPM": "JPM",
    "ETN": "ETN",
}


def fetch_yahoo_prices(
    symbol,
    canonical_ticker,
    period="1y",
    interval="1d",
):
    history = yf.Ticker(symbol).history(
        period=period,
        interval=interval,
        auto_adjust=False,
    )
    # A session with a missing value is dropped, never filled in.
    history = history.dropna()
    if history.empty:
        raise ValueError(f"No Yahoo Finance data returned for {symbol}")

    rows = []

    for timestamp, row in history.iterrows():
        rows.append(
            {
                "date": timestamp.strftime("%Y-%m-%d"),
                "ticker": canonical_ticker,
                "open": float(row["Open"]),
                "high": float(row["High"]),
                "low": float(row["Low"]),
                "close": float(row["Close"]),
                "volume": int(row["Volume"]),
            }
        )

    return rows
