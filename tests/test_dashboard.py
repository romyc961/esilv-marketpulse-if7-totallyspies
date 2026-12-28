import pytest

from app.dashboard import create_app, period_view

SNAPSHOT = {
    "benchmark": "SP500",
    "dates": ["2026-01-05", "2026-09-01", "2026-09-02"],
    "series": {
        "SP500": {"base_100": [100.0, 110.0, 121.0]},
        "JPM": {"base_100": [100.0, 120.0, 126.0]},
        "ETN": {"base_100": [100.0, 80.0, 76.0]},
    },
}


def test_period_view_rebases_to_100():
    dates, curves, returns = period_view(SNAPSHOT, 30)

    assert dates == ["2026-09-01", "2026-09-02"]
    assert curves["JPM"] == pytest.approx([100.0, 105.0])
    assert returns["ETN"] == pytest.approx(-5.0)


def test_period_view_needs_two_sessions():
    with pytest.raises(ValueError):
        period_view(SNAPSHOT, 0.5)


def test_app_builds_without_network():
    app = create_app(snapshot_loader=lambda: SNAPSHOT)

    assert app.layout is not None
