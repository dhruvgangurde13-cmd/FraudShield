# Business Rules (Unit 1)

## Core Calculation Matrix
Risk Score calculation strictly accumulates integer weightings applied deterministically across independent rules when violated.
Total Potential Maximum: 100 points linearly mapped.

| Rule Trigger Type | Evaluation Description | Defined Penalty Weight |
| :--- | :--- | :--- |
| **Geographic Anomaly** | Transaction target city/IP mappings differ severely masking physical impossibility to reach given elapsed time delta. | **+35** (Critical) |
| **Velocity Check** | >3 rapid-fire identical/successive account transfers occurring in a condensed rapid sequence indicating unauthorized burst testing. | **+25** (High) |
| **Unusual Hours** | Transaction timestamp evaluates tightly between exactly `00:00:00` (Midnight) and `05:00:00` AM inclusive. | **+20** (Medium) |
| **High Value** | Singular point transaction transfer float (`amount_inr`) evaluates completely > ₹50,000 threshold mapping. | **+15** (Low-Medium) |
| **Category Mismatch** | Target merchant categorization radically breaks typical ledger habits mimicking card testing algorithms (e.g. abrupt transition into foreign services/crypto). | **+5** (Low) |

## Data Synthesizer Execution Constraints
To allow 90%+ pure TDD test assertions over the rule bounds safely adhering to the strict standard utilizing Python mapping boundaries against `sqlite:///:memory:`, the random synthetic `generate_transactions()` engine logic must be seeded properly. It will be required to force exact parameter generation mimicking realistic valid paths, but also intentionally forging > ₹50k Rupee limits, specific midnight timestamps, and varied Geo endpoints, guaranteeing the engine's summation matrix can safely hit every 0 to 100 combination point.
