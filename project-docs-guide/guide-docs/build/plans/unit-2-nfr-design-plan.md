# NFR Design Plan - Unit 2: Backend REST & AI Integrations

## Plan Overview

This plan incorporates the NFR requirements into concrete design patterns for the FastAPI backend and Gemini AI service. Focus areas: Gemini failover resilience, async I/O patterns, request logging middleware, and API error handling.

## Plan Steps

- [x] **Step 1**: Design resilience patterns (Gemini 3-tier failover, timeout handling, circuit logic)
- [x] **Step 2**: Design performance patterns (async I/O, connection pooling, response optimization)
- [x] **Step 3**: Design observability patterns (request logging middleware, error tracking, failover audit)
- [x] **Step 4**: Design security patterns (API key loading, sensitive data masking, input validation)
- [x] **Step 5**: Generate NFR Design Patterns document
- [x] **Step 6**: Generate Logical Components document

---

## Clarification Questions

Please answer the following questions to finalize NFR design patterns.

## Question 1
For the Gemini failover chain, should the system track failover statistics (e.g., how often primary fails vs. fallback vs. local)?

A) No tracking — just silently failover and serve the response
B) Log-only tracking — log failover events but don't expose statistics
C) Full tracking — log events AND expose a `/health/gemini` endpoint showing failover stats
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 2
How should the request logging middleware format its output?

A) Simple single-line format: `[timestamp] METHOD /path STATUS duration_ms`
B) Structured JSON logs (easier to parse programmatically)
C) Python standard logging format with configurable log level
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 3
Should the FastAPI app include automatic OpenAPI/Swagger documentation at `/docs`?

A) Yes — expose Swagger UI at `/docs` (FastAPI default, great for development and testing)
B) Yes but only in development mode (disable in production via config)
C) No — disable API docs entirely
D) Other (please describe after [Answer]: tag below)

[Answer]: A

