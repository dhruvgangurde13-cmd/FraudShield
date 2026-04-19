# Unit 1 Functional Design Plan (Core Engine & Data Synthesis)

## Overview
Unit 1 involves establishing the pure logic behind Data Synthesis (creating records) and the isolated object-oriented Rule Evaluation engine (detecting anomalies in records).

To ensure the Business Logic and rules are 100% accurate before generating code tests, please answer the following functional questions:

### Question 1: Domain Event Types
Should the synthetic transactions act strictly as Point-of-Sale (POS) transfers, Online wire transfers, or a mix of both? This dictates if we require columns like `IP_Address` vs `Terminal_ID`.

A) **POS Only**: Physical locations, Merchant Codes, Terminal IDs.
B) **Online Only**: IP Addresses, Device IDs, Account Tokens.
C) **Mixed Types**: Transactions can be either, utilizing nullable schema columns.
X) Other (please describe after [Answer]: tag below)

[Answer]: C

### Question 2: Rule Severity Weighting
The user requirements state risk output maps to 0-100. How should the 5 defined rules (High Value, Unusual Hours, Velocity, Geographic Anomaly, Category Mismatch) be mathematically weighted?

A) **Equal Weighting**: Each tripped rule adds flat 20 points sum.
B) **Tiered Severity**: E.g. Geographic anomaly + Category mismatch (Critical = 40 pts) vs High-Value (Minor = 15 pts). Flat integer additions.
C) **Dynamic Gemini Evaluated**: The rule engine just flags true/false; the score is requested. (Note: Much slower).
X) Other (please describe after [Answer]: tag below)

[Answer]: B, suggested weights as below:

Geographic Anomaly:     35 points (critical — physically impossible)
Velocity Check:         25 points (high — rapid-fire = likely stolen card)
Unusual Hours:          20 points (medium — legitimate night owls exist)
High Value:             15 points (low-medium — rich people exist)
Category Mismatch:       5 points (low — people try new merchants)

Max possible:          100 points (all rules triggered)
This conveniently sums to exactly 100 — clean mapping to the 0-100 scale.


### Question 3: TDD Constraints
Since this logic is tested heavily against a 4GB RAM threshold in the next stage, how should the database configuration handle the internal tests? 

A) Drop and generate fresh SQLite File `test.db` every suite iteration.
B) Hold an absolute in-memory `sqlite:///:memory:` mapping exclusively for Pytest routing.
X) Other (please describe after [Answer]: tag below)

[Answer]: B

## Generation Steps
These will generate once the criteria are clarified:
- [ ] Read answers and validate exact business boundaries.
- [ ] Generate `guide-docs/build/unit-1/functional-design/domain-entities.md` defining the exact schema fields matching the domain boundaries.
- [ ] Generate `guide-docs/build/unit-1/functional-design/business-rules.md` formally capturing the exact > ₹50,000 threshold and weighting values.
- [ ] Generate `guide-docs/build/unit-1/functional-design/business-logic-model.md` modeling the exact mathematical flow of the iterator strategy pattern evaluating the transactions.
