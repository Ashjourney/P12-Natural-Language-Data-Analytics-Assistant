
import pytest

from src.executor import SafeExecutor
from src.contracts import QueryPlan, FilterState


@pytest.fixture
def engine():
    return SafeExecutor(
        "data/Sample - Superstore.csv"
    )


# Test 1: Sales by region
def test_sales_by_region(engine):

    plan = QueryPlan(
        operation="group_agg",
        columns=["Region"],
        metric="Sales",
        aggregation="sum"
    )

    result = engine.execute(plan)

    assert result.status == "ok"
    assert len(result.records) == 4


# Test 2: Profit by category
def test_profit_by_category(engine):

    plan = QueryPlan(
        operation="group_agg",
        columns=["Category"],
        metric="Profit",
        aggregation="sum"
    )

    result = engine.execute(plan)

    assert result.status == "ok"
    assert len(result.records) == 3


# Test 3: Top five products by sales
def test_top_five_sales(engine):

    plan = QueryPlan(
        operation="top_k",
        metric="Sales",
        limit=5
    )

    result = engine.execute(plan)

    assert result.status == "ok"
    assert len(result.records) == 5


# Test 4: Filter South region
def test_filter_south(engine):

    plan = QueryPlan(
        operation="filter",
        filters=[
            {
                "column": "Region",
                "operator": "==",
                "value": "South"
            }
        ]
    )

    result = engine.execute(plan)

    assert result.status == "ok"
    assert len(result.records) > 0

    assert all(
        row["Region"] == "South"
        for row in result.records
    )


# Test 5: Preserve previous filter context
def test_previous_filter_context(engine):

    memory = FilterState(
        filters=[
            {
                "column": "Region",
                "operator": "==",
                "value": "South"
            }
        ]
    )

    plan = QueryPlan(
        operation="filter",
        filters=[
            {
                "column": "Sales",
                "operator": ">",
                "value": 1000
            }
        ]
    )

    result = engine.execute(plan, memory)

    assert result.status == "ok"

    assert all(
        row["Region"] == "South"
        and row["Sales"] > 1000
        for row in result.records
    )


# Test 6: Dataset description
def test_dataset_description(engine):

    plan = QueryPlan(
        operation="describe",
        columns=["Sales"]
    )

    result = engine.execute(plan)

    assert result.status == "ok"
    assert len(result.records) > 0


# Test 7: Reject invalid operation
def test_invalid_operation(engine):

    plan = QueryPlan(
        operation="delete"
    )

    result = engine.execute(plan)

    assert result.status == "blocked"


# Test 8: Reject invalid column
def test_invalid_column(engine):

    plan = QueryPlan(
        operation="group_agg",
        columns=["InvalidColumn"],
        metric="Sales",
        aggregation="sum"
    )

    result = engine.execute(plan)

    assert result.status == "error"


# Test 9: Reject invalid operator
def test_invalid_operator(engine):

    plan = QueryPlan(
        operation="filter",
        filters=[
            {
                "column": "Sales",
                "operator": "contains",
                "value": 100
            }
        ]
    )

    result = engine.execute(plan)

    assert result.status == "error"
