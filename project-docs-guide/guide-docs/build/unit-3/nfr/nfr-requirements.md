# Unit 3 NFR Requirements: Dashboard

## Overview
This document records the non-functional constraints ensuring the FraudShield Frontend fulfills operational, security, and usability directives without compromising maintainability.

## NFR-PERF-001: Rendering Tolerance (Q1:A)
The Streamlit application will rely on native execution logic without implementing excessively complex backend-fetch caching. Operations up to ~2 seconds per filter application are acceptable bounds globally.

## NFR-REL-001: Backend Unreachable Handling (Q2:A)
If the Unit 2 FastAPI instance becomes unavailable, Streamlit must catch `httpx.ConnectError` exceptions explicitly. Instead of crashing out, a graceful warning banner spanning the main viewport will deploy: `"Backend Engine Unreachable. Please ensure the API is running."`

## NFR-SEC-004: State Persistence Boundaries (Q4:A)
Browser refresh actions will enforce a hard reset of all parameters and filters implicitly. The application will not track local session storage parameters or utilize query parameters for bookmarking capability. 
*Note: This simplifies the interface state machine and ensures no latent session cache leakages across demonstration contexts.*
