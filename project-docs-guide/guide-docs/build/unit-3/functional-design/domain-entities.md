# Unit 3 Functional Design: Dashboard Domain Entities

## Overview
Because the frontend Dashboard relies completely on the backend for heavy processing, the Domain Entities strictly map to the JSON response schemas emitted by the Unit 2 API.

## 1. Global State Matrix
The dashboard's internal session state (`st.session_state`) will track the following fields:
- `transactions_data` (List[Dict]): The live list of transactions.
- `analytics_data` (Dict): The aggregated analytics metrics.
- `last_refresh` (DateTime): To display the staleness of the visual.

## 2. DTOs (Data Transfer Objects)

### 2.1 Transaction Model
A simplified representation of the data grid rows.
- `id` (int)
- `amount_inr` (float)
- `transaction_timestamp` (str)
- `transfer_type` (str)
- `merchant_category` (str)
- `computed_risk_score` (int)
- `risk_level` (str)
- `tripped_rules` (list)

### 2.2 DeepDive Entity
The contextual payload retrieved upon expanding an individual transaction.
- `analysis_source` (str)
- `model_used` (str)
- `risk_assessment` (str)
- `pattern_explanation` (str)
- `similar_patterns` (list of strings)
- `recommendation` (str)

### 2.3 Analytics Summary Envelope
The structure driving the Top Cards and Chart visualizers.
- `fraud_rate_percent` (float)
- `category_breakdown` (Dict[str, int])
- `risk_distribution` (Dict[str, int] containing low, medium, high, critical counts)
- `top_flagged_merchants` (List[Dict])
- `average_risk_score` (float)
- `hourly_distribution` (Dict[int, int])
