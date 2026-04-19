# Unit 3 Logical Components: Dashboard

## Overview
Maps the specific python file orchestration required to accomplish the Presentation Layer logic cleanly without entangling HTTP networking directly inside visualization rendering functions.

## 1. Dashboard Package Structure
The UI components will sit under a root `dashboard/` directory alongside `api/` and `core/`.

### `dashboard/api_client.py`
- Exposes native synchronous/asynchronous networking functions to call Unit 2 REST endpoints.
- Houses the graceful degradation exception traps (`try/except httpx.ConnectError`).
- Responsible for transforming HTTP response arrays into Native Pandas DataFrames immediately.

### `dashboard/components.py`
- Abstracts plotting logic to prevent `app.py` clustering.
- Exports specific chart generation functions (e.g. `render_fraud_trend()`, `render_distribution()`) returning Plotly figure objects given parsed endpoints.

### `dashboard/app.py`
- The true Streamlit entry point executed via `streamlit run dashboard/app.py`.
- Manages `st.session_state`.
- Structures the Sidebar, Top Cards margin, and core Datatable UI context.
- Implements the conditional sub-loop generating AI Deep-Dive insight layouts inside `st.expander` calls directly attached to datatable keys.
