# Unit 3 Functional Design Plan: Streamlit Dashboard Frontend

## 1. Goal Description
The objective of Unit 3 is to build an interactive, frontend dashboard using Streamlit to visualize and investigate banking transactions, integrating seamlessly with the FastAPI backend constructed in Unit 2.

## 2. Functional Scope
- View all transactions fetched from Unit 2 endpoints with real-time risk scores.
- Filter transactions by risk level, category, and timestamps.
- Aggregate KPIs (Fraud Rate, Top Flagged Merchants, Risk Distribution).
- Trigger AI Deep-Dive feature manually per transaction for generated insights.
- Provide a summary view of the risk metrics through graphs/charts.

## 3. Clarification Questions
Please approve this plan and provide answers to the following questions to finalize the design:

**Q1. Authentication & Access**
- A) Open access (ideal for local execution)
- B) Simple basic auth layer before viewing the dashboard

Answer: A

**Q2. Layout Preference**
- A) Sidebar for filters; Top cards for analytics; Large data table centrally located
- B) Two-column layout: Table on left, Analytics/Charts on right

Answer: A

**Q3. Transaction Deep-Dive Investigation**
- A) Clicking a transaction opens a full "Investigation Modal/Panel" pulling AI insights live
- B) Expanding a transaction row reveals AI insights inline below the row

Answer: B

**Q4. Key Charts/Visualizations**
- A) Include Risk Distribution (Bar or Pie) AND Fraud Volume over Time (Line Chart)
- B) Include Top Flagged Merchants (Bar) AND Risk by Category (Heatmap)
- C) Both A & B

Answer: C

**Q5. Refresh Mechanism**
- A) Manual "Refresh Data" button (Confirmed from User Stories stage)
- B) Manual refresh, plus an initial load fetch

Answer: B

---

**Next Steps**: Once you reply with "Approve & Continue" and provide your answers (e.g., Q1:A, Q2:A, Q3:A, Q4:C, Q5:A), I will generate the resulting markdown artifacts (`business-logic-model.md`, `domain-entities.md`) and advance to NFR Requirements.
