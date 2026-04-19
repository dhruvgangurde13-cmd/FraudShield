# Unit Dependencies

## Mermaid Dependency Matrix

```mermaid
graph TD
    U3[Unit 3: Dashboard Frontend] -->|Network HTTP Calls| U2[Unit 2: Backend REST & AI]
    U2 -->|Native Python Importing| U1[Unit 1: Core Engine & Data]
    
    subgraph Execution Priority
        U1 -. "Developed First (TDD isolation)" .-> U2
        U2 -. "Developed Second (Test APIs)" .-> U3
    end
```

## Development Sequence
Following the elected "Bottom-Up" design:
1. **Phase 1 (Unit 1)**: Core logic must map and guarantee evaluation correctness prior to wrapping in APIs. Tests enforce pure math and database write assertions.
2. **Phase 2 (Unit 2)**: Focus isolates fully on asynchronous HTTP throughput bounds and securely mapping Python models accurately to standard endpoints.
3. **Phase 3 (Unit 3)**: Dashboard mounts without risking unstable schema shifts beneath it. Focuses exactly on Streamlit layouts and API data ingest.
