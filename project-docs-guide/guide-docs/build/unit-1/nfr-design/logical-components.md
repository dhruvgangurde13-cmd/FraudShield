# Logical Components (Unit 1)

## Architecture Visualization
```mermaid
graph TD
    subgraph TDD Testing Layer
        T1[Pytest Runner] --> Fix[SessionGenerator Fixture]
        Fix -->|Overrides Database Dependency| SQLM
    end
    
    subgraph Core Engine Logic
        Exh[Exhaustive Logic Evaluator \n No Short-Circuiting]
    end
    
    subgraph Data Repository Layer
        SQLM[SQLModel Dependency Provider]
        SQLM -->|Yield Session| Exec[Raw Execution Node]
    end
    
    Exh -->|Queries Schema| Exec
```

## Component Definitions

### SessionGenerator Fixture (TDD Environment)
- **Role**: Overrides production database connection logic conditionally during execution of standard backend endpoints.
- **Constraints**: Forces an active internal Rollback parameter on the target SQLite `.db` mapping immediately terminating and reverting any schema insertions after assertion checks validate.

### SQLModel Dependency Provider (Production Environment)
- **Role**: FastApi mapped Generator `def get_session():` handling logical OS file-locks internally to protect Standard Database transactions from bottleneck limits mapped under 4GB RAM environments.
