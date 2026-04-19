# Application Components

## Mermaid Component Validation

To enable C4 standard rendering syntax across multiple clients natively, we are utilizing a simplified component boundary structure.

```mermaid
flowchart TD
    %% Boundaries
    subgraph Dashboard[Streamlit Frontend UI]
        streamlit(Streamlit App Interface)
    end
    
    subgraph Backend[FastAPI Backend Server]
        api(FastAPI Route Layer)
        ruleEng(OOP Object Rule Engine)
        synth(Data Synthesizer)
        dbReq(SQLModel Data Repository)
        aiServ(Gemini AI Integration)
    end
    
    subgraph DB[Database]
        sqlite[(SQLite .db File)]
    end
    
    subgraph External[External APIs]
        geminiCloud>Google Gemini NLP]
    end

    %% Relationships
    streamlit -- HTTP/REST --> api
    api -- invokes --> ruleEng
    api -- triggers --> synth
    synth -- maps schema --> dbReq
    ruleEng -- records output --> dbReq
    api -- routes deep-dive to --> aiServ
    dbReq -- persists logic --> sqlite
    aiServ -- REST Request --> geminiCloud
```

## Component Definitions

### 1. Dashboard UI `[Frontend]`
- **Purpose**: Interactive point-of-entry for the Bank Compliance team.
- **Responsibilities**:
  - Render heavily visual, color-coded tables indexing synthetic transactions.
  - Allow manual refreshing to retrieve re-evaluated batch segments.
  - Present analytics explicitly on top-flagged instances.
- **Interfaces**: Connects outbound to `FastAPI` bounds.

### 2. FastAPI Interface `[REST Adapter]`
- **Purpose**: Exposed logical layer abstracting all calculations from the frontend.
- **Responsibilities**:
  - Take manual signals to refresh state, synthesize data, or fetch transaction arrays.
  - Surface error codes formatted nicely to Streamlit.
- **Interfaces**: Exposes native REST protocol; ingests JSON HTTP.

### 3. Data Synthesizer `[Generation Utility]`
- **Purpose**: Creates the base 1,000 distinct SQL records mimicking financial ledgers.
- **Responsibilities**: 
  - Seed exact attributes (Indian Rupee bounds, varying timestamps for anomaly triggers).
  - Bulk registration ensuring constraints are cleanly imported.
- **Interfaces**: Connects internally to the Data Repository.

### 4. OOP Rule Engine `[Core Evaluator]`
- **Purpose**: Executes pure mathematical/logic tests against Data layers.
- **Responsibilities**:
  - Cycle dynamic subclasses sharing a singular `BaseRule` strategy.
  - Attach cumulative numeric scoring logic ranging 0-100 based on evaluated severity.
- **Interfaces**: Reads from Models, connects heavily to Python internal state.

### 5. Gemini AI Service `[Integrations]`
- **Purpose**: Interfaces with the Google Gemini ecosystem handling API keys.
- **Responsibilities**:
  - Map specific broken tags into an AI prompt payload string.
  - Filter network drops, parse output into actionable internal model.
- **Interfaces**: Outbound connection over internet to LLM provider.

### 6. SQLModel Repository `[Storage Definition]`
- **Purpose**: Handles Object/Relational mapping to eliminate SQL-injection surface and decouple backend engine strictly.
- **Responsibilities**:
  - Creates the SQLite internal node and local storage `.db` mappings.
- **Interfaces**: Interfaces directly to OS-level storage file.
