# Business Logic Model (Unit 1)

## Logic Flow Visualization
```mermaid
flowchart TD
    Start([Receive Single Transaction]) --> Fetch[Fetch Base Rules]
    Fetch --> Eval1{Evaluate Geographic Rule}
    Eval1 --> |True| Add35[Risk Score += 35]
    Eval1 --> |False| Eval2{Evaluate Velocity Check}
    Add35 --> Eval2
    
    Eval2 --> |True| Add25[Risk Score += 25]
    Eval2 --> |False| Eval3{Evaluate Unusual Hours}
    Add25 --> Eval3
    
    Eval3 --> |True| Add20[Risk Score += 20]
    Eval3 --> |False| Eval4{Evaluate High Value}
    Add20 --> Eval4
    
    Eval4 --> |True| Add15[Risk Score += 15]
    Eval4 --> |False| Eval5{Evaluate Category}
    Add15 --> Eval5
    
    Eval5 --> |True| Add5[Risk Score += 5]
    Eval5 --> |False| Final([Return Computed 0-100 Risk Score])
    Add5 --> Final
```

## System Workflow Description
The Core Rule Engine operates purely as an iterator strategy pattern. Given a singular `Transaction` object traversing the **Mixed Type** domain boundaries (Online/POS), the engine pulls every registered Python object sub-classing `BaseRule`. 

It sequentially executes the `evaluate(transaction)` function block mapped to each rule class. Any returned `True` boolean forces the pipeline parent iterator to accumulate the pre-assigned weight into the `Total Risk Score` field bounding the evaluated row natively.
