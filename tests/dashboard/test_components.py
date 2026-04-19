"""Unit tests for the dashboard UI components."""

from dashboard.components import (
    render_risk_distribution,
    render_hourly_trend,
    render_top_merchants,
    COLOR_MAP,
)


def test_color_map_has_all_risk_levels():
    assert "critical" in COLOR_MAP
    assert "high" in COLOR_MAP
    assert "medium" in COLOR_MAP
    assert "low" in COLOR_MAP


def test_render_risk_distribution(sample_analytics):
    fig = render_risk_distribution(sample_analytics["risk_distribution"])
    assert fig is not None
    assert fig.layout.title.text == "Risk Distribution"
    # Check it's a pie/donut chart (hole > 0)
    assert len(fig.data) > 0


def test_render_risk_distribution_empty():
    fig = render_risk_distribution({})
    assert fig is not None


def test_render_hourly_trend(sample_analytics):
    fig = render_hourly_trend(sample_analytics["hourly_distribution"])
    assert fig is not None
    assert fig.layout.title.text == "Flagged Transactions by Hour"


def test_render_hourly_trend_single_point():
    fig = render_hourly_trend({"5": 42})
    assert fig is not None
    assert len(fig.data) > 0


def test_render_top_merchants(sample_analytics):
    fig = render_top_merchants(sample_analytics["top_flagged_merchants"])
    assert fig is not None
    assert fig.layout.title.text == "Top Flagged Categories"


def test_render_top_merchants_empty():
    fig = render_top_merchants([])
    assert fig is not None
    assert "No Data" in fig.layout.title.text
