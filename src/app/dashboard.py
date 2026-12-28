"""Tableau de bord MarketPulse. Lancer avec python src/dashboard.py."""

import logging
from datetime import date, timedelta
from functools import lru_cache
from math import isfinite

import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from main import build_market_snapshot

LOGGER = logging.getLogger(__name__)
NAMES = {"SP500": "S&P 500", "JPM": "JPMorgan Chase (JPM)", "ETN": "Eaton (ETN)"}
COLORS = {"SP500": "#475569", "JPM": "#1d4ed8", "ETN": "#047857"}


def period_view(snapshot, days):
    """Rebase each series to the first common session of the selected window."""
    dates = snapshot["dates"]
    if days:
        cutoff = date.fromisoformat(dates[-1]) - timedelta(days=days)
        start = next(i for i, day in enumerate(dates) if day >= cutoff.isoformat())
    else:
        start = 0

    if len(dates) - start < 2:
        raise ValueError("La période contient moins de deux séances communes.")

    curves = {}
    returns = {}
    for ticker, entry in snapshot["series"].items():
        values = entry["base_100"][start:]
        if any(not isfinite(value) or value <= 0 for value in values):
            raise ValueError("Une série contient des valeurs manquantes ou invalides.")
        curves[ticker] = [100 * value / values[0] for value in values]
        returns[ticker] = curves[ticker][-1] - 100
    return dates[start:], curves, returns


def create_app(snapshot_loader=build_market_snapshot):
    app = Dash(__name__, title="MarketPulse")
    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P("JPMorgan Chase et Eaton face au S&P 500"),
            html.Label("Période", htmlFor="period"),
            dcc.Dropdown(
                id="period",
                options=[
                    {"label": "Tout l’historique disponible", "value": 0},
                    {"label": "90 derniers jours", "value": 90},
                    {"label": "30 derniers jours", "value": 30},
                ],
                value=0,
                clearable=False,
                style={"maxWidth": "330px"},
            ),
            html.Div(id="market-status", role="status", style={"margin": "18px 0"}),
            html.Div(
                id="market-kpis",
                style={
                    "display": "grid",
                    "gridTemplateColumns": "repeat(auto-fit, minmax(185px, 1fr))",
                    "gap": "12px",
                },
            ),
            dcc.Graph(id="market-chart"),
            html.P("Source Yahoo Finance · Clôtures quotidiennes · Hors dividendes"),
        ],
        style={
            "fontFamily": "system-ui, sans-serif",
            "maxWidth": "1100px",
            "margin": "auto",
            "padding": "24px",
            "color": "#172554",
        },
    )

    @app.callback(
        Output("market-chart", "figure"),
        Output("market-kpis", "children"),
        Output("market-status", "children"),
        Input("period", "value"),
    )
    def update_dashboard(days):
        try:
            snapshot = load_snapshot()
        except Exception:
            LOGGER.exception("Yahoo Finance snapshot unavailable")
            return go.Figure(), [], "Données indisponibles. Réessayez dans un instant."

        try:
            dates, curves, returns = period_view(snapshot, days)
        except ValueError as exc:
            return go.Figure(), [], str(exc)

        benchmark = snapshot["benchmark"]
        figure = go.Figure()
        cards = []
        for ticker, values in curves.items():
            name = NAMES[ticker]
            figure.add_scatter(
                x=dates,
                y=values,
                name=name,
                mode="lines",
                line={"color": COLORS[ticker]},
            )
            performance = returns[ticker]
            last_daily = (values[-1] / values[-2] - 1) * 100
            details = "Indice de référence"
            if ticker != benchmark:
                gap = performance - returns[benchmark]
                details = f"{gap:+.2f} points face au S&P 500"
            cards.append(
                html.Div(
                    [
                        html.Strong(name),
                        html.H2(f"{performance:+.2f} %"),
                        html.Small(details),
                        html.P(f"Dernier rendement quotidien : {last_daily:+.2f} %"),
                    ],
                    style={
                        "background": "#eff6ff",
                        "padding": "14px",
                        "borderRadius": "10px",
                    },
                )
            )
        figure.update_layout(
            template="plotly_white",
            yaxis_title="Base 100",
            xaxis_title="Date",
            hovermode="x unified",
            legend={"orientation": "h", "y": 1.1},
        )
        excluded = len(snapshot.get("excluded_dates", []))
        status = (
            f"Du {dates[0]} au {dates[-1]} · {len(dates)} séances communes"
            f" · {excluded} date(s) exclue(s)"
        )
        return figure, cards, status

    # Keep one snapshot per server run so changing the period avoids another request.
    load_snapshot = lru_cache(maxsize=1)(snapshot_loader)
    return app


if __name__ == "__main__":
    create_app().run()
