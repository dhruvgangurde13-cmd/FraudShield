# Unit 3 Functional Design: Dashboard Business Logic Model

## Overview
This document defines the high-level operational workflows and state management for the FraudShield Streamlit Dashboard. All operations are driven by HTTP clients communicating with the Unit 2 FastAPI backend.

## 1. Application Initialization & Refresh Cycle (Q5:B)
1. **Initial Load Fetch**: On script execution, Streamlit automatically calls the synchronization routine.
2. **State Setup**: Initialize `st.session_state` keys (`transactions`, `analytics`, `filters`).
3. **Data Hydration**: Fetch GET `/analytics/summary` and GET `/transactions` using default filters.
4. **Manual Refresh Trigger**: A static "Refresh Data" button located in the sidebar triggers the re-hydration sequence.

## 2. Layout Distribution (Q2:A)
1. **Sidebar Controls**:
   - Date range pickers, Category multiselect, Risk Level dropdown.
   - Manual Refresh Button.
   - Global Synthesis Trigger Button (Bonus tool for demo resetting).
2. **KPI Top Cards**:
   - Render fundamental metrics derived from the analytics summary.
3. **Data Visualizations**:
   - Spatially organized charts immediately below KPIs displaying risk bands and volumetric trends.
4. **Interactive Data Table**:
   - Central, large-format table rendering transaction feeds.

## 3. Transaction Deep-Dive Orchestration (Q3:B)
1. **User Interaction**: User clicks a toggle/button on a specific transaction row.
2. **Context Trigger**: Streamlit detects the expander execution for `tx_id`.
3. **API Call**: Invokes GET `/transactions/{id}/deepdive`.
4. **Rendering**: The row expands gracefully, parsing and rendering the `DeepDiveResponse` object displaying:
   - Source Model (gemini_ai vs rule_based_fallback)
   - Risk Assessment
   - Explanation & Patterns
   - Recommendation

## 4. Visualizations Pipeline (Q4:C)
1. **Risk Distribution (Pie/Donut Chart)**: Rendered from `analytics.risk_distribution`.
2. **Time Series Distribution (Line Chart)**: Rendered from `analytics.hourly_distribution`.
3. **Top Flagged Merchants (Bar Chart)**: Derived directly from the sorted `analytics.top_flagged_merchants`.
4. **Risk Volume Heatmap/Categorical Mapping**: Displaying relative density utilizing `analytics.category_breakdown`.
