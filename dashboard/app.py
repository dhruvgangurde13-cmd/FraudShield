"""Main Streamlit Application."""

import sys
from pathlib import Path
# Dynamically add the project root to sys.path so 'dashboard.' absolute imports work
sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st
import pandas as pd
from dashboard.api_client import APIClient
from dashboard.components import (
    render_kpi_cards, 
    render_risk_distribution, 
    render_hourly_trend, 
    render_top_merchants,
    COLOR_MAP
)

st.set_page_config(page_title="FraudShield ", layout="wide", initial_sidebar_state="expanded")

# Initialize state
if "api" not in st.session_state:
    st.session_state.api = APIClient()

@st.cache_data(ttl=60, show_spinner=False)
def _cached_analytics():
    """Cached analytics fetch — refreshes every 60 seconds."""
    return APIClient().fetch_analytics()

@st.cache_data(ttl=60, show_spinner=False)
def _cached_transactions(risk_level: str, category: str):
    """Cached transaction fetch — keyed by filter params."""
    return APIClient().fetch_transactions(risk_level=risk_level, category=category)

def fetch_all():
    """Invalidate cache and refetch from APIs."""
    with st.spinner("Fetching latest transactions..."):
        _cached_analytics.clear()
        _cached_transactions.clear()
        st.session_state.analytics = _cached_analytics()
        risk_filter = st.session_state.get("f_risk", "All")
        cat_filter = st.session_state.get("f_cat", "All")
        st.session_state.transactions = _cached_transactions(risk_filter, cat_filter)

# Initial Load
if "analytics" not in st.session_state:
    st.session_state.analytics = _cached_analytics()
    st.session_state.transactions = _cached_transactions("All", "All")

# --- Sidebar ---
with st.sidebar:
    st.title("FraudShield")
    st.markdown("---")
    
    st.markdown("---")
    st.markdown("### 🎛️ Filters")
    st.selectbox("🎯 Risk Level", ["All", "Low", "Medium", "High", "Critical"], key="f_risk")
    
    # Extract unique categories dynamically from analytics
    cats = ["All"]
    if st.session_state.analytics and 'category_breakdown' in st.session_state.analytics:
        cats.extend(list(st.session_state.analytics['category_breakdown'].keys()))
    st.selectbox("🏪 Merchant Category", cats, key="f_cat")
    
    if st.button("Apply Filters & Refresh", use_container_width=True):
        fetch_all()
        st.toast("Dashboard data refreshed", icon="🎉")
        
    st.markdown("---")
    st.markdown("### ⚙️ Admin")
    if st.button("🔄 Synthesize New Data", type="primary", use_container_width=True):
        with st.spinner("Generating fraud patterns..."):
            res = st.session_state.api.trigger_synthesis()
            if "error" in res:
                st.toast("Failed to synthesize data", icon="❌")
            else:
                st.toast("Transactions generated successfully", icon="🎉")
                fetch_all()

# --- Reduce vertical whitespace globally ---
st.markdown("""
<style>
    .block-container { padding-top: 1.5rem; padding-bottom: 1rem; }
    h1, h2, h3 { margin-top: 0.5rem; margin-bottom: 0.25rem; }
    hr { margin-top: 0.75rem; margin-bottom: 0.75rem; }
    [data-testid="stMetric"] { padding: 0.5rem 0; }
</style>
""", unsafe_allow_html=True)



# Header
st.title("FraudShield Dashboard")
st.caption("Real-time Fraud Monitoring System")
st.divider()

# Top Metrics
st.subheader("Top Metrics")
render_kpi_cards(st.session_state.analytics)
st.divider()

# Risk Analytics
st.subheader("Risk Analytics")
c1, c2, c3 = st.columns(3)
with c1:
    st.plotly_chart(render_risk_distribution(st.session_state.analytics.get('risk_distribution', {})), use_container_width=True)
with c2:
    st.plotly_chart(render_hourly_trend(st.session_state.analytics.get('hourly_distribution', {})), use_container_width=True)
with c3:
    st.plotly_chart(render_top_merchants(st.session_state.analytics.get('top_flagged_merchants', [])), use_container_width=True)
st.divider()

# Transaction Feed
st.subheader("Transaction Feed")
txs = st.session_state.get("transactions", [])

if not txs:
    if ui_mode == "Strict (Spec)":
        st.info("No transactions match current filters.")
    else:
        st.markdown("""
        <div style="text-align: center; padding: 4rem 1rem; background: #1e1e1e; border-radius: 12px; border: 1px dashed rgba(255,255,255,0.1); margin-bottom: 2rem;">
            <div style="font-size: 3.5rem; margin-bottom: 1rem;">📭</div>
            <h3 style="color: #e0e0e0; margin: 0 0 0.5rem 0;">No transactions found</h3>
            <p style="color: #9e9e9e; margin: 0;">Try adjusting filters or generating new data</p>
        </div>
        """, unsafe_allow_html=True)
else:
    # 1. Inject global card styles and specific left-border colors
    tx_styles = []
    for tx in txs:
        rl = tx.get('risk_level', 'low').lower()
        color = COLOR_MAP.get(rl, "#388e3c")
        tx_styles.append(f"""
        div[data-testid="stExpander"]:has(.tx-marker-{tx['id']}) {{
            border-left: 5px solid {color} !important;
            border-color: rgba(255,255,255,0.1);
        }}
        """)
        
    st.markdown(f"""
    <style>
        div[data-testid="stExpander"] {{
            border-radius: 8px !important;
            margin-bottom: 1rem !important;
            background: #1e1e1e !important;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            transition: all 0.2s ease;
        }}
        div[data-testid="stExpander"]:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.2);
            border-color: rgba(255,255,255,0.2);
        }}
        {''.join(tx_styles)}
    </style>
    """, unsafe_allow_html=True)

    for tx in txs:
        rl = tx.get('risk_level', 'low').lower()
        emoji = "🔴" if rl == "critical" else "🟠" if rl == "high" else "🟡" if rl == "medium" else "🟢"
        header_text = f"{emoji} TX-{tx['id']}   |   ₹{tx['amount_inr']:,.2f}   |   RISK: {tx['computed_risk_score']}/100 ({rl.upper()})"

        with st.expander(header_text):
            st.markdown(f'<div class="tx-marker-{tx["id"]}"></div>', unsafe_allow_html=True)
            
            # Merchant & Location Details
            st.markdown(f"""
            <div style="padding-bottom: 0.5rem;">
                <p style="margin-bottom: 0.5rem; color: #e0e0e0;">
                    <strong>Merchant:</strong> {tx.get('merchant_code')} <span style="color: #9e9e9e;">({tx.get('merchant_category')})</span><br>
                    <strong>Location:</strong> {tx.get('location_city')}
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            if tx.get('tripped_rules'):
                badges = []
                for rule in tx['tripped_rules']:
                    badge = f"""<span style="
                        background: rgba(211, 47, 47, 0.15); 
                        color: #ff5252; 
                        padding: 4px 10px; 
                        border-radius: 12px; 
                        font-size: 0.85rem; 
                        margin-right: 6px; 
                        margin-bottom: 8px;
                        display: inline-block;
                        border: 1px solid rgba(211,47,47,0.3);">
                        🔥 {rule['rule_name']} (+{rule['penalty_applied']})
                    </span>"""
                    badges.append(badge)
                st.markdown(f"<div style='margin-bottom: 1rem;'>{''.join(badges)}</div>", unsafe_allow_html=True)
            
            # Action button for deep dive
            if st.button("🤖 Run Gemini Deep-Dive", key=f"dd_{tx['id']}"):
                with st.spinner("Analyzing transaction..."):
                    dd_res = st.session_state.api.fetch_deep_dive(tx['id'])
                    
                    if "error" in dd_res:
                        st.error(dd_res.get("message", "Analysis failed completely."), icon="🚨")
                    else:
                        st.markdown(f"### 🤖 AI Analysis ({dd_res.get('analysis_source', 'API')})")
                        
                        assessment = dd_res.get('risk_assessment', 'N/A')
                        explanation = dd_res.get('pattern_explanation', 'N/A')
                        recommendation = dd_res.get('recommendation', 'N/A')
                        similar = dd_res.get('similar_patterns', [])
                        
                        rl = tx.get('risk_level', 'low').lower()
                        
                        # 1. Compact Risk Summary Box
                        summary_msg = f"**Risk Level:** {rl.upper()}  \nAutomated behavior analysis completed."
                        if rl in ["critical", "high"]:
                            st.error(summary_msg, icon="🚨")
                        elif rl == "medium":
                            st.warning(summary_msg, icon="⚠️")
                        else:
                            st.success(summary_msg, icon="✅")
                            
                        st.markdown("---")
                        
                        # 2. Structured Analysis (st.markdown)
                        sim_text = ""
                        if similar:
                            items = '\n'.join([f"- {s}" for s in similar])
                            sim_text = f"\n\n**Similar Patterns**:\n{items}"
                            
                        st.markdown(f"**Assessment**:\n{assessment}\n\n**Explanation**:\n{explanation}{sim_text}")
                        
                        st.markdown("---")
                        
                        # 3. Separate Recommendation (st.info)
                        st.info(f"**Recommendation**: {recommendation}", icon="💡")
