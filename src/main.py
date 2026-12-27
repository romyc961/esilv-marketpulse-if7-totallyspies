from analytics.metrics import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)
from data.yahoo_provider import YAHOO_SYMBOLS, fetch_yahoo_prices

BENCHMARK = "SP500"
INSTRUMENTS = ("JPM", "ETN")


def build_snapshot_from_series(series_by_ticker, benchmark=BENCHMARK):
    """Compute every indicator from already-downloaded series (no network)."""
    tickers = list(series_by_ticker)
    aligned = align_series(*series_by_ticker.values())
    aligned_by_ticker = dict(zip(tickers, aligned))

    benchmark_rows = aligned_by_ticker[benchmark]
    if len(benchmark_rows) < 2:
        raise ValueError("Fewer than two common dates between the three series")

    all_dates = {row["date"] for rows in series_by_ticker.values() for row in rows}
    common_dates = {row["date"] for row in benchmark_rows}

    snapshot = {
        "benchmark": benchmark,
        "dates": [row["date"] for row in benchmark_rows],
        "series": {},
        "excluded_dates": sorted(all_dates - common_dates),
    }
    for ticker, rows in aligned_by_ticker.items():
        entry = {
            "return_pct": calculate_period_return(rows),
            "base_100": calculate_base_100(rows),
            "daily_returns_pct": calculate_daily_returns(rows),
        }
        if ticker != benchmark:
            entry["relative_performance_pts"] = calculate_relative_performance(
                rows, benchmark_rows
            )
        snapshot["series"][ticker] = entry
    return snapshot


def build_market_snapshot(benchmark=BENCHMARK, instruments=INSTRUMENTS):
    """Download the three series from Yahoo Finance and build the snapshot."""
    tickers = [benchmark, *instruments]
    series_by_ticker = {
        ticker: fetch_yahoo_prices(YAHOO_SYMBOLS[ticker], ticker) for ticker in tickers
    }
    return build_snapshot_from_series(series_by_ticker, benchmark)


def main():
    snapshot = build_market_snapshot()
    dates = snapshot["dates"]
    print(f"Period: {dates[0]} -> {dates[-1]} ({len(dates)} common dates)")
    for ticker, entry in snapshot["series"].items():
        line = f"{ticker}: return {entry['return_pct']:.2f}%"
        if "relative_performance_pts" in entry:
            line += f", gap vs benchmark {entry['relative_performance_pts']:+.2f} pts"
        print(line)


if __name__ == "__main__":
    main()
