# P12 – Natural-Language Data Analytics Assistant

## Project Overview

This project develops a Natural-Language Data Analytics Assistant using Python and Pandas. It uses the Sample Superstore dataset to perform structured analytical operations.

## Member 2 – Allowlisted Pandas Engine

### Responsibilities
- Define allowed operations and validation rules.
- Implement safe Pandas execution.
- Support filtering, group aggregation, Top-K and descriptive statistics.
- Test valid and invalid inputs.

### Technologies
- Python
- Pandas
- Pytest

### Dataset
Sample Superstore Dataset
- 9,994 records
- 21 columns

### Main Files
- `src/allowlist.py`
- `src/executor.py`
- `src/contracts.py`
- `tests/test_executor.py`
- `run_executor.py`

### Run the Project

Install dependencies:

`pip install -r requirements.txt`

Run the executor:

`python run_executor.py`

Run tests:

`python -m pytest -v`

### Test Results

Nine executor unit tests passed in the verified test run.

### Team Integration

The executor receives a QueryPlan and optional FilterState and returns an ExecutionResult. Persistent filter management is handled by the Memory Manager.