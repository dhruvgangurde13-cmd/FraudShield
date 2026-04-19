"""Dashboard UI visualization components."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from typing import Dict, List, Any

# BR-UI-001: Risk Level Colors
COLOR_MAP = {
    "critical": "#d32f2f", # Deep Red
    "high": "#f57c00",     # Orange
    "medium": "#fbc02d",   # Yellow
    "low": "#388e3c"       # Green
}

# Shared dark-mode layout applied to all charts
_DARK_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#e0e0e0", size=14, family="Inter, sans-serif"),
    legend=dict(
        bgcolor="rgba(30,30,30,0.8)",
        bordercolor="#555",
        borderwidth=1,
        font=dict(color="#e0e0e0", size=12),
    ),
    title=dict(font=dict(color="#ffffff", size=18, family="Inter, sans-serif")),
    hoverlabel=dict(
        bgcolor="rgba(30,30,30,0.9)",
        font_size=14,
        font_family="Inter, sans-serif",
        bordercolor="rgba(255,255,255,0.2)"
    ),
    margin=dict(t=80, b=50, l=40, r=40),
)

def _kpi_card_html(icon: str, label: str, value: str, color: str) -> str:
    """Generate styled HTML for a single KPI card."""
    return f"""
    <div class="kpi-card" style="border-left: 4px solid {color};">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """

def render_kpi_cards(analytics: Dict[str, Any]):
    """Render top metrics ribbon with emoji icons, hover effects, and strict color cues."""
    st.markdown("""
    <style>
        .kpi-card {
            background: linear-gradient(135deg, #1e1e1e, #2d2d2d);
            border-radius: 12px;
            padding: 1.2rem 1.5rem;
            margin-bottom: 0.8rem;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px rgba(0,0,0,0.2);
            border: 1px solid rgba(255,255,255,0.05);
        }
        .kpi-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 16px rgba(0,0,0,0.4);
            border-color: rgba(255,255,255,0.1);
        }
        .kpi-icon {
            font-size: 1.8rem;
            margin-bottom: 0.3rem;
        }
        .kpi-label {
            color: #9e9e9e;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            font-weight: 600;
        }
        .kpi-value {
            color: #ffffff;
            font-size: 1.8rem;
            font-weight: 700;
            margin-top: 0.2rem;
        }
    </style>
    """, unsafe_allow_html=True)

    fraud_rate = analytics.get('fraud_rate_percent', 0)
    avg_risk = analytics.get('average_risk_score', 0)
    top_cat = (list(analytics.get('category_breakdown', {}).keys())[0]
               if analytics.get('category_breakdown') else "N/A")
    dist = analytics.get('risk_distribution', {})
    critical_count = dist.get('critical', 0)

    # 4-tier color cues
    if fraud_rate > 10: fraud_color = COLOR_MAP["critical"]
    elif fraud_rate > 5: fraud_color = COLOR_MAP["high"]
    elif fraud_rate > 2: fraud_color = COLOR_MAP["medium"]
    else: fraud_color = COLOR_MAP["low"]

    if avg_risk > 75: risk_color = COLOR_MAP["critical"]
    elif avg_risk > 50: risk_color = COLOR_MAP["high"]
    elif avg_risk > 25: risk_color = COLOR_MAP["medium"]
    else: risk_color = COLOR_MAP["low"]

    if critical_count > 10: critical_color = COLOR_MAP["critical"]
    elif critical_count > 5: critical_color = COLOR_MAP["high"]
    elif critical_count > 0: critical_color = COLOR_MAP["medium"]
    else: critical_color = COLOR_MAP["low"]

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(_kpi_card_html("🚨", "Fraud Rate", f"{fraud_rate:.1f}%", fraud_color), unsafe_allow_html=True)
    with c2:
        st.markdown(_kpi_card_html("📊", "Avg Risk Score", f"{avg_risk:.2f}", risk_color), unsafe_allow_html=True)
    with c3:
        # Static accent color for non-risk string elements, or map to highest risk severity metric overall
        st.markdown(_kpi_card_html("🏪", "Top Flagged Category", top_cat, COLOR_MAP["high"]), unsafe_allow_html=True)
    with c4:
        st.markdown(_kpi_card_html("🔥", "Critical Alerts", str(critical_count), critical_color), unsafe_allow_html=True)

@st.cache_data
def render_risk_distribution(dist_data: Dict[str, int]) -> go.Figure:
    """Pie chart for risk distribution."""
    labels = list(dist_data.keys())
    values = list(dist_data.values())
    
    fig = px.pie(
        names=labels, 
        values=values, 
        title="<b>Risk Distribution</b>",
        hole=0.4,
        color=labels,
        color_discrete_map=COLOR_MAP
    )
    fig.update_traces(
        textfont_color="#ffffff", 
        textfont_size=14,
        hovertemplate="<b>%{label}</b><br>Count: %{value} transactions<extra></extra>"
    )
    fig.update_layout(**_DARK_LAYOUT)
    return fig

@st.cache_data
def render_hourly_trend(hourly_data: Dict[str, int]) -> go.Figure:
    """Line chart for fraud volume across hours."""
    hours = sorted([int(k) for k in hourly_data.keys()])
    counts = [hourly_data[str(h)] for h in hours]
    
    df = pd.DataFrame({"Hour": hours, "Flagged Count": counts})
    fig = px.line(df, x="Hour", y="Flagged Count", title="<b>Flagged Transactions by Hour</b>", markers=True)
    fig.update_traces(
        line_color="#f57c00", 
        marker_color="#fbc02d",
        marker=dict(size=8, line=dict(width=2, color="#ffffff")),
        hovertemplate="<b>%{x:02d}:00 Hour</b><br>Count: %{y} flagged<extra></extra>"
    )
    fig.update_layout(
        xaxis=dict(
            tickmode='array',
            tickvals=list(range(0, 24, 3)),
            ticktext=[f"{h:02d}h" for h in range(0, 24, 3)],
            range=[-0.5, 23.5],
            tickangle=0,
            gridcolor="#333",
            color="#e0e0e0",
            title="<b>Hour of Day</b>",
        ),
        yaxis=dict(gridcolor="#333", color="#e0e0e0", title="<b>Flagged Transactions</b>"),
        **_DARK_LAYOUT
    )
    return fig

@st.cache_data
def render_top_merchants(merchants: List[Dict[str, Any]]) -> go.Figure:
    """Bar chart for top flagged categories (grouped by merchant_category)."""
    df = pd.DataFrame(merchants)
    if df.empty:
        fig = px.bar(title="<b>Top Flagged Categories (No Data)</b>")
        fig.update_layout(**_DARK_LAYOUT)
        return fig

    # Map average risk score to consistent risk levels for coloring
    def map_risk(score):
        if score > 75: return "critical"
        if score > 50: return "high"
        if score > 25: return "medium"
        return "low"
    
    df["risk_level"] = df["avg_risk_score"].apply(map_risk)

    fig = px.bar(
        df,
        x="merchant_category",
        y="flagged_count",
        color="risk_level",
        title="<b>Top Flagged Categories</b>",
        text=df["avg_risk_score"].map(lambda v: f"Risk {v:.0f}"),
        color_discrete_map=COLOR_MAP,
        labels={"merchant_category": "Category", "flagged_count": "Flagged Count", "risk_level": "Risk Level"},
    )
    fig.update_traces(
        marker_line_color="rgba(255,255,255,0.2)",
        marker_line_width=1,
        textposition="outside",
        textfont=dict(color="#e0e0e0", size=13),
        cliponaxis=False,
        hovertemplate="<b>%{x}</b><br>Flagged: %{y}<br>Risk Level: %{customdata[0]}<extra></extra>",
        customdata=df[['risk_level']].values
    )
    max_count = df["flagged_count"].max() if not df.empty else 1
    fig.update_layout(
        xaxis=dict(color="#e0e0e0", gridcolor="#333", title="<b>Merchant Category</b>"),
        yaxis=dict(color="#e0e0e0", gridcolor="#333", range=[0, max_count * 1.20], title="<b>Flagged Count</b>"),
        **_DARK_LAYOUT,
    )
    return fig
