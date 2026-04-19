# Functional Design Plan - Unit 2: Backend REST & AI Integrations

## Plan Overview

This plan covers the functional design of the FastAPI backend layer and Gemini AI service integration. Unit 2 sits between the Core Engine (Unit 1) and the Dashboard Frontend (Unit 3), exposing all business logic via REST endpoints and adding AI-powered deep-dive analysis for flagged transactions.

## Plan Steps

- [ ] **Step 1**: Define API route contracts (endpoints, request/response schemas, HTTP methods)
- [ ] **Step 2**: Define Data Repository service layer (CRUD operations wrapping SQLModel for API use)
- [ ] **Step 3**: Define Orchestrator service business logic (synthesis trigger, evaluation pipeline, deep-dive routing)
- [ ] **Step 4**: Define Gemini AI Service business logic (prompt engineering, response parsing, error handling)
- [ ] **Step 5**: Define API error handling and response models (standard error codes, validation errors)
- [ ] **Step 6**: Define analytics aggregation logic (fraud rate, category breakdown, risk distribution, top flagged merchants)
- [ ] **Step 7**: Generate Domain Entities diagram (API models, response schemas, Gemini payloads)
- [ ] **Step 8**: Generate Business Rules document (API validation rules, rate limiting, timeout policies)
- [ ] **Step 9**: Generate Business Logic Model (orchestration flows, data pipelines, AI integration sequence)

---

## Clarification Questions

Please answer the following questions to help design the functional layer accurately.

## Question 1
How should the Gemini API key be configured for the application?

A) Environment variable (e.g., `GEMINI_API_KEY` read from OS env)
B) Configuration file (e.g., `.env` file loaded via python-dotenv)
C) Both — environment variable with `.env` file as fallback
D) Other (please describe after [Answer]: tag below)

[Answer]: C

## Question 2
What should happen when the Gemini API is unavailable or returns an error during a deep-dive request?

A) Return a graceful error message to the user with a "Service Unavailable" notice and allow retry
B) Return a fallback rule-based explanation generated locally (no AI) instead of failing
C) Both — attempt fallback first, show error message if fallback also fails
D) Other (please describe after [Answer]: tag below)

[Answer]: C

## Question 3
For the `GET /transactions` endpoint, what filtering capabilities should be supported?

A) Basic filtering only — by risk level (Low/Medium/High/Critical)
B) Moderate filtering — risk level + date range + merchant category
C) Full filtering — risk level + date range + merchant category + amount range + transfer type + location city
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 4
Should the `POST /synthesis/generate` endpoint clear all existing transaction data before generating new records, or append to existing data?

A) Always clear existing data and generate fresh 1,000 records (full reset)
B) Append new records to existing data (cumulative)
C) User-controlled — accept a query parameter to choose clear vs. append
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 5
For the analytics endpoints, should aggregations be computed on-the-fly from the database, or cached after each generation/evaluation cycle?

A) On-the-fly computation (real-time queries against SQLite on each request)
B) Pre-computed and cached after each synthesis/evaluation run (stored in a summary table)
C) On-the-fly for small datasets, with optional caching if data exceeds a threshold
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 6
What Gemini model version should be used for the AI deep-dive analysis?

A) Gemini 1.5 Flash (fastest, lower cost, good for structured analysis)
B) Gemini 1.5 Pro (more capable, better reasoning for complex fraud patterns)
C) Gemini 2.0 Flash (latest generation, balanced speed and capability)
D) Make it configurable — allow switching via environment variable
E) Other (please describe after [Answer]: tag below)

[Answer]: D, Default model should be gemini-3.1-pro and Fallback model should be gemini-2.5-flash

## Question 7
Should the API support pagination for the transactions list, or return all records at once?

A) No pagination — return all 1,000 records in a single response (dataset is small enough)
B) Server-side pagination with configurable page size (e.g., 50 per page)
C) Cursor-based pagination for efficient large dataset handling
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 8
What level of detail should the Gemini deep-dive analysis provide for a flagged transaction?

A) Brief summary — 2-3 sentence explanation of why the transaction was flagged + recommendation
B) Detailed analysis — structured breakdown with risk assessment, pattern explanation, similar fraud patterns, and actionable recommendation
C) Configurable — allow the user to choose brief or detailed via a query parameter
D) Other (please describe after [Answer]: tag below)

[Answer]: B

