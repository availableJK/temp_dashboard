from __future__ import annotations

import os

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html


SALES_DATA = [
    {"month": "2025-01", "region": "Seoul", "category": "Software", "sales": 12400000, "orders": 86},
    {"month": "2025-01", "region": "Busan", "category": "Software", "sales": 7600000, "orders": 51},
    {"month": "2025-01", "region": "Incheon", "category": "Software", "sales": 6300000, "orders": 44},
    {"month": "2025-01", "region": "Daegu", "category": "Software", "sales": 5400000, "orders": 38},
    {"month": "2025-01", "region": "Seoul", "category": "Services", "sales": 9800000, "orders": 41},
    {"month": "2025-01", "region": "Busan", "category": "Services", "sales": 6100000, "orders": 29},
    {"month": "2025-01", "region": "Incheon", "category": "Services", "sales": 4200000, "orders": 23},
    {"month": "2025-01", "region": "Daegu", "category": "Services", "sales": 3900000, "orders": 20},
    {"month": "2025-02", "region": "Seoul", "category": "Software", "sales": 13800000, "orders": 91},
    {"month": "2025-02", "region": "Busan", "category": "Software", "sales": 8300000, "orders": 56},
    {"month": "2025-02", "region": "Incheon", "category": "Software", "sales": 6700000, "orders": 46},
    {"month": "2025-02", "region": "Daegu", "category": "Software", "sales": 5900000, "orders": 41},
    {"month": "2025-02", "region": "Seoul", "category": "Services", "sales": 10500000, "orders": 44},
    {"month": "2025-02", "region": "Busan", "category": "Services", "sales": 6600000, "orders": 31},
    {"month": "2025-02", "region": "Incheon", "category": "Services", "sales": 4700000, "orders": 25},
    {"month": "2025-02", "region": "Daegu", "category": "Services", "sales": 4300000, "orders": 22},
    {"month": "2025-03", "region": "Seoul", "category": "Software", "sales": 15100000, "orders": 99},
    {"month": "2025-03", "region": "Busan", "category": "Software", "sales": 9200000, "orders": 62},
    {"month": "2025-03", "region": "Incheon", "category": "Software", "sales": 7100000, "orders": 49},
    {"month": "2025-03", "region": "Daegu", "category": "Software", "sales": 6400000, "orders": 44},
    {"month": "2025-03", "region": "Seoul", "category": "Services", "sales": 11200000, "orders": 47},
    {"month": "2025-03", "region": "Busan", "category": "Services", "sales": 7300000, "orders": 35},
    {"month": "2025-03", "region": "Incheon", "category": "Services", "sales": 5200000, "orders": 28},
    {"month": "2025-03", "region": "Daegu", "category": "Services", "sales": 4800000, "orders": 25},
    {"month": "2025-04", "region": "Seoul", "category": "Software", "sales": 16800000, "orders": 108},
    {"month": "2025-04", "region": "Busan", "category": "Software", "sales": 10100000, "orders": 68},
    {"month": "2025-04", "region": "Incheon", "category": "Software", "sales": 7900000, "orders": 54},
    {"month": "2025-04", "region": "Daegu", "category": "Software", "sales": 6900000, "orders": 47},
    {"month": "2025-04", "region": "Seoul", "category": "Services", "sales": 12600000, "orders": 53},
    {"month": "2025-04", "region": "Busan", "category": "Services", "sales": 8100000, "orders": 39},
    {"month": "2025-04", "region": "Incheon", "category": "Services", "sales": 5900000, "orders": 31},
    {"month": "2025-04", "region": "Daegu", "category": "Services", "sales": 5200000, "orders": 27},
    {"month": "2025-05", "region": "Seoul", "category": "Software", "sales": 17700000, "orders": 114},
    {"month": "2025-05", "region": "Busan", "category": "Software", "sales": 10900000, "orders": 72},
    {"month": "2025-05", "region": "Incheon", "category": "Software", "sales": 8600000, "orders": 59},
    {"month": "2025-05", "region": "Daegu", "category": "Software", "sales": 7500000, "orders": 51},
    {"month": "2025-05", "region": "Seoul", "category": "Services", "sales": 13400000, "orders": 56},
    {"month": "2025-05", "region": "Busan", "category": "Services", "sales": 8700000, "orders": 42},
    {"month": "2025-05", "region": "Incheon", "category": "Services", "sales": 6400000, "orders": 34},
    {"month": "2025-05", "region": "Daegu", "category": "Services", "sales": 5700000, "orders": 30},
    {"month": "2025-06", "region": "Seoul", "category": "Software", "sales": 18900000, "orders": 121},
    {"month": "2025-06", "region": "Busan", "category": "Software", "sales": 11800000, "orders": 79},
    {"month": "2025-06", "region": "Incheon", "category": "Software", "sales": 9200000, "orders": 63},
    {"month": "2025-06", "region": "Daegu", "category": "Software", "sales": 8100000, "orders": 55},
    {"month": "2025-06", "region": "Seoul", "category": "Services", "sales": 14300000, "orders": 61},
    {"month": "2025-06", "region": "Busan", "category": "Services", "sales": 9500000, "orders": 46},
    {"month": "2025-06", "region": "Incheon", "category": "Services", "sales": 6900000, "orders": 37},
    {"month": "2025-06", "region": "Daegu", "category": "Services", "sales": 6200000, "orders": 33},
]


df = pd.DataFrame(SALES_DATA)
df["month"] = pd.to_datetime(df["month"])
df["month_label"] = df["month"].dt.strftime("%Y-%m")


app = Dash(__name__)
server = app.server


REGION_OPTIONS = [{"label": "All Regions", "value": "All"}] + [
    {"label": region, "value": region} for region in sorted(df["region"].unique())
]


def format_won(value: float) -> str:
    return f"KRW {value / 1_000_000:,.1f}M"


def make_kpi_card(title: str, value: str, detail: str) -> html.Div:
    return html.Div(
        className="kpi-card",
        children=[
            html.Div(title, className="kpi-title"),
            html.Div(value, className="kpi-value"),
            html.Div(detail, className="kpi-detail"),
        ],
    )


def empty_figure(title: str):
    fig = px.line(title=title)
    fig.update_layout(
        template="plotly_white",
        annotations=[
            {
                "text": "No data available",
                "xref": "paper",
                "yref": "paper",
                "showarrow": False,
                "font": {"size": 16, "color": "#64748b"},
            }
        ],
    )
    return fig


app.layout = html.Div(
    className="page",
    children=[
        html.Div(
            className="app-shell",
            children=[
                html.Header(
                    className="header",
                    children=[
                        html.Div(
                            children=[
                                html.H1("Sales Performance Dashboard"),
                                html.P("Regional revenue, order volume, and category mix overview."),
                            ]
                        ),
                        html.Div(
                            className="filter-panel",
                            children=[
                                html.Label("Region", htmlFor="region-filter"),
                                dcc.Dropdown(
                                    id="region-filter",
                                    options=REGION_OPTIONS,
                                    value="All",
                                    clearable=False,
                                    className="dropdown",
                                ),
                            ],
                        ),
                    ],
                ),
                html.Section(id="kpi-row", className="kpi-row"),
                html.Section(
                    className="chart-grid",
                    children=[
                        html.Div(
                            className="chart-panel",
                            children=[
                                html.H2("Monthly Sales Trend"),
                                dcc.Graph(id="monthly-sales-chart", config={"displayModeBar": False}),
                            ],
                        ),
                        html.Div(
                            className="chart-panel",
                            children=[
                                html.H2("Sales by Category"),
                                dcc.Graph(id="category-sales-chart", config={"displayModeBar": False}),
                            ],
                        ),
                    ],
                ),
            ],
        )
    ],
)


@app.callback(
    Output("kpi-row", "children"),
    Output("monthly-sales-chart", "figure"),
    Output("category-sales-chart", "figure"),
    Input("region-filter", "value"),
)
def update_dashboard(selected_region: str):
    filtered = df if selected_region == "All" else df[df["region"] == selected_region]

    if filtered.empty:
        return (
            [
                make_kpi_card("Total Sales", "KRW 0.0M", "No matching records"),
                make_kpi_card("Total Orders", "0", "No matching records"),
                make_kpi_card("Average Order Value", "KRW 0.0M", "No matching records"),
            ],
            empty_figure("Monthly Sales Trend"),
            empty_figure("Sales by Category"),
        )

    total_sales = filtered["sales"].sum()
    total_orders = filtered["orders"].sum()
    average_order_value = total_sales / total_orders if total_orders else 0
    active_regions = filtered["region"].nunique()
    selected_label = "all regions" if selected_region == "All" else selected_region

    kpi_cards = [
        make_kpi_card("Total Sales", format_won(total_sales), f"Across {selected_label}"),
        make_kpi_card("Total Orders", f"{total_orders:,}", f"{active_regions} active region(s)"),
        make_kpi_card("Average Order Value", format_won(average_order_value), "Revenue per order"),
    ]

    monthly = (
        filtered.groupby(["month", "month_label"], as_index=False)["sales"]
        .sum()
        .sort_values("month")
    )
    monthly_fig = px.line(
        monthly,
        x="month_label",
        y="sales",
        markers=True,
        title=None,
        labels={"month_label": "Month", "sales": "Sales"},
    )
    monthly_fig.update_traces(line={"width": 3, "color": "#2563eb"}, marker={"size": 8})
    monthly_fig.update_layout(
        template="plotly_white",
        margin={"l": 40, "r": 20, "t": 20, "b": 40},
        yaxis_tickprefix="KRW ",
        yaxis_tickformat=",.0f",
        hovermode="x unified",
    )

    category = (
        filtered.groupby("category", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=False)
    )
    category_fig = px.bar(
        category,
        x="category",
        y="sales",
        color="category",
        title=None,
        labels={"category": "Category", "sales": "Sales"},
        color_discrete_sequence=["#0f766e", "#f59e0b", "#7c3aed"],
    )
    category_fig.update_layout(
        template="plotly_white",
        margin={"l": 40, "r": 20, "t": 20, "b": 40},
        showlegend=False,
        yaxis_tickprefix="KRW ",
        yaxis_tickformat=",.0f",
    )

    return kpi_cards, monthly_fig, category_fig


app.index_string = """
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>Sales Performance Dashboard</title>
        {%favicon%}
        {%css%}
        <style>
            :root {
                --bg: #f8fafc;
                --panel: #ffffff;
                --text: #0f172a;
                --muted: #64748b;
                --line: #e2e8f0;
                --blue: #2563eb;
                --teal: #0f766e;
            }

            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                min-width: 320px;
                background: var(--bg);
                color: var(--text);
                font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            }

            .page {
                min-height: 100vh;
                padding: 32px;
            }

            .app-shell {
                width: min(1180px, 100%);
                margin: 0 auto;
            }

            .header {
                display: flex;
                align-items: flex-end;
                justify-content: space-between;
                gap: 24px;
                margin-bottom: 24px;
            }

            h1,
            h2,
            p {
                margin: 0;
            }

            h1 {
                font-size: 32px;
                line-height: 1.15;
                font-weight: 750;
            }

            .header p {
                margin-top: 8px;
                color: var(--muted);
                font-size: 15px;
            }

            .filter-panel {
                width: min(280px, 100%);
            }

            .filter-panel label {
                display: block;
                margin-bottom: 8px;
                color: #334155;
                font-size: 13px;
                font-weight: 700;
            }

            .dropdown .Select-control,
            .dropdown .Select-menu-outer {
                border-color: var(--line);
            }

            .kpi-row {
                display: grid;
                grid-template-columns: repeat(3, minmax(0, 1fr));
                gap: 16px;
                margin-bottom: 16px;
            }

            .kpi-card,
            .chart-panel {
                background: var(--panel);
                border: 1px solid var(--line);
                border-radius: 8px;
                box-shadow: 0 10px 25px rgba(15, 23, 42, 0.04);
            }

            .kpi-card {
                min-height: 132px;
                padding: 20px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
            }

            .kpi-title {
                color: var(--muted);
                font-size: 13px;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: 0;
            }

            .kpi-value {
                margin-top: 14px;
                font-size: 28px;
                line-height: 1.1;
                font-weight: 780;
            }

            .kpi-detail {
                margin-top: 10px;
                color: var(--muted);
                font-size: 13px;
            }

            .chart-grid {
                display: grid;
                grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
                gap: 16px;
            }

            .chart-panel {
                min-height: 420px;
                padding: 20px 18px 10px;
            }

            .chart-panel h2 {
                padding: 0 4px 10px;
                font-size: 18px;
                line-height: 1.25;
                font-weight: 750;
            }

            .dash-graph {
                min-height: 350px;
            }

            @media (max-width: 820px) {
                .page {
                    padding: 20px;
                }

                .header {
                    display: block;
                }

                .filter-panel {
                    width: 100%;
                    margin-top: 20px;
                }

                .kpi-row,
                .chart-grid {
                    grid-template-columns: 1fr;
                }
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
"""


if __name__ == "__main__":
    debug_mode = os.getenv("DASH_DEBUG", "false").lower() == "true"
    app.run(debug=debug_mode)
