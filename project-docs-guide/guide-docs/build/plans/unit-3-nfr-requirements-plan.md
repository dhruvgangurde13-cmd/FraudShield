# Unit 3 NFR Requirements Plan: Dashboard Non-Functional Constraints

## 1. Goal Description
To establish the performance, reliability, and security parameters that the Streamlit frontend must adhere to when interfacing with the backend and displaying fraud analysis metrics visually.

## 2. Clarification Questions
Please approve this plan and provide answers to the following Non-Functional Requirement constraints:

**Q1. Performance (Rendering Tolerance)**
- A) Standard Streamlit re-render overhead (~1-2 seconds logic execution).
- B) Heavy optimization required (Aggressively caching backend fetches).

Answer: A

**Q2. Reliability (Backend Offline Scenario)**
- A) "Graceful Error": Display customized warning blocks if API is unreachable.
- B) "Crash Early": Let Streamlit throw native Exceptions.

Answer: A

**Q3. External Libraries Strategy**
- A) Strictly use Streamlit native charts (Altair/matplotlib built-in wrappers).
- B) Introduce an external graphing library (like Plotly or Echarts) for highly customized, interactive zoomable charts. 

Answer: B

**Q4. State Persistence**
- A) Filters and selections reset if the browser tab reloads.
- B) Utilize query parameters so selected layouts/filters can be bookmarked/shared.

Answer: A

---

**Next Steps**: Once you reply with "Approve & Continue" and provide your answers (e.g., Q1:A, Q2:A, Q3:B, Q4:A), I will generate the NFR documentation artifacts and proceed to NFR Design.
