# Story Mapping

Below represents exactly how the originally mapped stories attach technically into isolated modular units for distinct development passes:

| Map. ID | Story Acceptance Criteria Focus | Technical Bound Unit |
| :--- | :--- | :--- |
| **Story 1: Synthesize Transaction Data** | Generate 1k constraints into cleanly mounted SQLite tables | **Unit 1**: Core Engine & Data Synthesis |
| **Story 2: Evaluate Transactions Against Rules Engine** | Aggregate (High Value, Geographic, Velocity) penalties producing an exact numeric Tag score | **Unit 1**: Core Engine & Data Synthesis |
| **--- Interface Glue ---** | Supply native HTTP connection surfaces for queries and LLM proxy calls | **Unit 2**: Backend REST & AI |
| **Story 4: Gemini-Powered Deep Dive Analysis** | Form contextual natural language inputs surfacing analytical reasoning for targeted anomalies | **Unit 2**: Backend REST & AI <br> **Unit 3**: Dashboard Frontend |
| **Story 3: Dashboard Manual Refresh View** | View full color grids, auto-refresh triggers, and macro scale risk charts | **Unit 3**: Dashboard Frontend |
