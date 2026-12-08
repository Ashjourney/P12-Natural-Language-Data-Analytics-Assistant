# Member 2 – Allowlisted Pandas Engine

## 1. Objective

To develop a safe Pandas execution engine that processes structured analytical queries received from the Natural-Language Data Analytics Assistant.

## 2. My Responsibilities

- Define allowed operations and validation rules.
- Develop the Pandas execution engine.
- Validate columns, operators and aggregation functions.
- Execute filtering, aggregation, Top-K and descriptive statistics.
- Write and execute unit tests.

## 3. Files Developed

| File | Responsibility |
|---|---|
| src/allowlist.py | Defines permitted operations, columns, operators and aggregations |
| src/executor.py | Executes validated analytical operations using Pandas |
| src/contracts.py | Defines QueryPlan, FilterState and ExecutionResult |
| tests/test_executor.py | Tests the execution engine |
| run_executor.py | Demonstrates the engine using the Superstore dataset |

## 4. Supported Operations

1. Filter
2. Group-wise aggregation
3. Top-K analysis
4. Descriptive statistics
5. Reset-filter request handling

## 5. Dataset

Dataset: Sample Superstore

Total records: 9,994

Total columns: 21

## 6. Validation

The engine checks:
- Allowed operations
- Valid dataset columns
- Comparison operators
- Aggregation functions
- Numeric metrics
- Top-K limits and sorting order

Invalid inputs are rejected.

## 7. Testing

Nine unit tests have been created to test normal operations, filter context and invalid inputs.

Test command:

python -m pytest -v

## 8. Execution Result

The engine successfully executed Sales by Region using the Superstore dataset.

## 9. Integration

The engine receives a QueryPlan and optional FilterState and returns an ExecutionResult.

Persistent filter memory and actual filter clearing are handled by the Memory Manager during team integration.

## 10. Individual Contribution

Member 2: Allowlisted Pandas Engine implementation, validation, execution logic and unit testing.