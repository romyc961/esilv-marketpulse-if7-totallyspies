import pytest

from analytics.metrics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from main import build_snapshot_from_series


def make_rows(ticker, closes, start_day=1):
    return [
        {"date": f"2026-09-{start_day + i:02d}", "ticker": ticker, "close": close}
        for i, close in enumerate(closes)
    ]


def test_align_series_keeps_common_dates():
    a = make_rows("A", [1.0, 2.0, 3.0, 4.0])
    b = make_rows("B", [1.0, 2.0, 3.0], start_day=2)
    aligned_a, aligned_b = align_series(a, b)
    expected = ["2026-09-02", "2026-09-03", "2026-09-04"]
    assert [row["date"] for row in aligned_a] == expected
    assert [row["date"] for row in aligned_b] == expected


def test_align_series_without_common_dates():
    a = make_rows("A", [1.0, 2.0])
    b = make_rows("B", [1.0, 2.0], start_day=10)
    aligned_a, aligned_b = align_series(a, b)
    assert aligned_a == []
    assert aligned_b == []


def test_period_return():
    rows = make_rows("A", [250.0, 266.2])
    assert calculate_period_return(rows) == pytest.approx(6.48)


def test_base_100_starts_at_100():
    rows = make_rows("A", [80.0, 90.0, 100.0])
    assert calculate_base_100(rows) == pytest.approx([100.0, 112.5, 125.0])


def test_relative_performance_in_points():
    instrument = make_rows("A", [100.0, 108.0])
    benchmark = make_rows("B", [100.0, 103.0])
    assert calculate_relative_performance(instrument, benchmark) == pytest.approx(5.0)


def test_snapshot_with_three_series():
    series = {
        "SP500": make_rows("SP500", [100.0, 103.0]),
        "JPM": make_rows("JPM", [100.0, 108.0]),
        "ETN": make_rows("ETN", [100.0, 95.0]),
    }
    snapshot = build_snapshot_from_series(series)
    assert snapshot["series"]["SP500"]["base_100"] == pytest.approx([100.0, 103.0])
    assert snapshot["series"]["JPM"]["relative_performance_pts"] == pytest.approx(5.0)
    assert snapshot["series"]["ETN"]["relative_performance_pts"] == pytest.approx(-8.0)


def test_snapshot_needs_two_common_dates():
    series = {
        "SP500": make_rows("SP500", [100.0, 103.0]),
        "JPM": make_rows("JPM", [100.0, 108.0], start_day=20),
        "ETN": make_rows("ETN", [100.0, 95.0], start_day=20),
    }
    with pytest.raises(ValueError):
        build_snapshot_from_series(series)


def test_daily_returns_and_excluded_dates():
    series = {
        "SP500": make_rows("SP500", [100.0, 110.0, 99.0]),
        "JPM": make_rows("JPM", [50.0, 55.0, 55.0]),
        "ETN": make_rows("ETN", [200.0, 210.0], start_day=2),
    }

    snapshot = build_snapshot_from_series(series)

    assert snapshot["excluded_dates"] == ["2026-09-01"]
    assert snapshot["series"]["SP500"]["daily_returns_pct"] == pytest.approx([-10.0])
