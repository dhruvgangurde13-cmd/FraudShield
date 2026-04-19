# Requirements Clarification Questions

Please answer the following questions to help clarify the requirements for FraudShield.

## Question 1
What is the specific threshold in ₹ for a "High value transaction" rule?

A) Above ₹50,000
B) Above ₹1,00,000
C) Above ₹5,00,000
X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 2
For the Streamlit dashboard, how should new flagged transactions be loaded?

A) Manual refresh button on the dashboard
B) Auto-refresh polling every 10 seconds
C) Real-time updates via WebSockets
X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 3
How should the system manage the 1,000 synthetic transaction dataset in SQLite?

A) Reset and generate a fresh dataset on every startup
B) Append new transactions to the existing dataset on startup
C) Generate once, and only use existing data if the database already exists
X) Other (please describe after [Answer]: tag below)

[Answer]: C
