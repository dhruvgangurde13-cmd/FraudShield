# NFR Requirements (Unit 1)

## Scalability & Performance Limits
1. **Target Evaluation Latency**: The Core OOP Engine must iterate the strategy mapped across all 5 independent `BaseRule` implementations returning an accumulated risk metric within **< 50ms** per standalone mathematical evaluation transaction.
2. **Execution Footprint Capacity**: The synthetic data synthesizer acts natively utilizing bulk Python list structures to stage the mapped 1,000 distinct financial transactions. Standard memory tracking binds this far below the global system maximum constraint natively bounded at **4 GB RAM**. 
3. **Threading Logic**: Operates purely synchronously on the Python Global Interpreter Lock (GIL) maintaining predictable deterministic outputs for testing limits.

## Quality & Availability
1. **90% TDD Enforcement Boundary**: Pipeline explicitly implements standard native `pytest` runners tracking lines utilizing `pytest-cov`, operating inside ephemeral Database contexts purely generated via `sqlite:///:memory:`. 
2. **Static Typing Limit**: Bypasses heavy strict `MyPy` validation requirements in favor of agile Pytest dynamic test assertion parameters securing business features rapidly. 
3. **Security (SQL injections)**: Fully prevented via strict utilization of programmatic ORM bindings mapping object states out explicitly.
