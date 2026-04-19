# NFR Requirements Plan - Unit 2: Backend REST & AI Integrations

## Plan Overview

This plan assesses the non-functional requirements for the FastAPI backend and Gemini AI service. Unit 2 has unique NFR concerns around external API latency, concurrent request handling, API security, and graceful degradation.

## Plan Steps

- [ ] **Step 1**: Assess performance requirements (API response times, throughput, Gemini latency)
- [ ] **Step 2**: Assess reliability requirements (error handling, graceful degradation, fallback chain)
- [ ] **Step 3**: Assess security requirements (API key protection, input validation, CORS)
- [ ] **Step 4**: Assess maintainability requirements (logging, configuration, testing strategy)
- [ ] **Step 5**: Make tech stack decisions for Unit 2 dependencies
- [ ] **Step 6**: Generate NFR Requirements document
- [ ] **Step 7**: Generate Tech Stack Decisions document

---

## Clarification Questions

Please answer the following questions to define NFR requirements accurately.

## Question 1
What is the acceptable API response time for the `GET /transactions` endpoint (returning all 1,000 records with filtering)?

A) Under 500ms (fast — suitable for real-time dashboard refresh)
B) Under 1 second (standard — typical REST API expectation)
C) Under 2 seconds (relaxed — acceptable for batch-style data loading)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 2
What is the acceptable timeout for the Gemini deep-dive analysis endpoint (including AI processing time)?

A) 5 seconds max (aggressive — may cause frequent fallbacks)
B) 12 seconds max (moderate — allows Gemini time to respond while keeping UX reasonable)
C) 30 seconds max (relaxed — prioritizes AI quality over speed)
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 3
How should the FastAPI server handle concurrent requests? (This system will run on a 4GB RAM Windows machine)

A) Single worker — one request at a time using uvicorn (simplest, lowest resource usage)
B) Async single worker — use async/await for I/O-bound operations, allowing concurrency without extra workers
C) Multiple workers — use 2-4 uvicorn workers for parallel request handling
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 4
What level of API logging should be implemented?

A) Minimal — log only errors and critical failures
B) Standard — log all requests (method, path, status code, duration) + errors with stack traces
C) Verbose — log all requests, responses, Gemini prompts/responses, and database queries
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 5
Should the API enforce CORS restrictions for the Streamlit dashboard connection?

A) Open CORS — allow all origins (simplest for local development)
B) Restricted CORS — only allow localhost origins (localhost:8501 for Streamlit)
C) Configurable CORS — allow origins from environment variable
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 6
What testing strategy should Unit 2 use for external Gemini API calls in tests?

A) Mock all Gemini calls — use pytest mocking (no real API calls in tests, fast and free)
B) Integration tests with real API — use actual Gemini API calls in a subset of tests
C) Both — mock for unit tests, real API for a small integration test suite (requires API key in CI)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

