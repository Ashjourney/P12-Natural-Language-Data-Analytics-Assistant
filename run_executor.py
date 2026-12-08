
from src.executor import SafeExecutor
from src.contracts import QueryPlan

# Initialize the executor
engine = SafeExecutor(
    "data/Sample - Superstore.csv"
)

# Ask for total sales by region
plan = QueryPlan(
    operation="group_agg",
    columns=["Region"],
    metric="Sales",
    aggregation="sum"
)

# Execute analysis
result = engine.execute(plan)

print("\nStatus:", result.status)
print("Message:", result.message)

print("\nSales by Region:")

for record in result.records:
    print(record)
