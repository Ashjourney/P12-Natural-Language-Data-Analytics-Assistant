
import pandas as pd

from src.allowlist import (
    validate_operation,
    validate_column,
    validate_operator,
    validate_aggregation
)

from src.contracts import ExecutionResult


class SafeExecutor:

    def __init__(self, dataset_path):

        # Load the Superstore dataset
        self.df = pd.read_csv(
            dataset_path,
            encoding="cp1252"
        )

        # Convert date columns
        self.df["Order Date"] = pd.to_datetime(
            self.df["Order Date"],
            errors="coerce"
        )

        self.df["Ship Date"] = pd.to_datetime(
            self.df["Ship Date"],
            errors="coerce"
        )

        print("Superstore dataset loaded successfully!")

    # Validate requested dataset columns
    def _check_column(self, column):

        if not validate_column(column):
            raise ValueError(
                f"Column is not allowed: {column}"
            )

        if column not in self.df.columns:
            raise ValueError(
                f"Column does not exist: {column}"
            )

    # Apply an individual filter
    def _apply_filter(self, data, condition):

        required_keys = {
            "column", "operator", "value"
        }

        if not isinstance(condition, dict):
            raise ValueError("Filter must be a dictionary.")

        if not required_keys.issubset(condition):
            raise ValueError("Filter is missing required fields.")

        column = condition["column"]
        operator = condition["operator"]
        value = condition["value"]

        self._check_column(column)

        if not validate_operator(operator):
            raise ValueError("Invalid comparison operator.")

        series = data[column]

        # Safely handle date comparisons
        if pd.api.types.is_datetime64_any_dtype(series):
            value = pd.to_datetime(value, errors="coerce")

            if pd.isna(value):
                raise ValueError("Invalid date value.")

        # Comparison operations
        operations = {
            "==": lambda: series == value,
            "!=": lambda: series != value,
            ">": lambda: series > value,
            "<": lambda: series < value,
            ">=": lambda: series >= value,
            "<=": lambda: series <= value
        }

        try:
            mask = operations[operator]()
            return data.loc[mask].copy()

        except (TypeError, ValueError):
            raise ValueError(
                f"Invalid value for column: {column}"
            )

    # Main execution function
    def execute(self, query_plan, filter_state=None):

        try:

            operation = query_plan.operation

            # Validate operation
            if not validate_operation(operation):

                return ExecutionResult(
                    status="blocked",
                    message="This operation is not permitted."
                )

            # Handle reset request
            if operation == "reset_filters":

                return ExecutionResult(
                    status="ok",
                    applied_filters=[],
                    message="Filters reset requested. "
                            "Memory Manager should clear stored filters."
                )

            # Work on a copy; never modify original dataset
            data = self.df.copy()

            applied_filters = []

            # Apply filters retained from previous turns
            if filter_state:

                for condition in filter_state.filters:

                    data = self._apply_filter(
                        data, condition
                    )

                    applied_filters.append(condition)

            # Apply new filters from current query
            for condition in query_plan.filters:

                data = self._apply_filter(
                    data, condition
                )

                applied_filters.append(condition)

            # Operation 1: Filter
            if operation == "filter":

                result = data

            # Operation 2: Group aggregation
            elif operation == "group_agg":

                group_columns = query_plan.columns
                metric = query_plan.metric
                aggregation = query_plan.aggregation

                if not group_columns:
                    raise ValueError(
                        "At least one group column is required."
                    )

                for column in group_columns:
                    self._check_column(column)

                self._check_column(metric)

                if not validate_aggregation(aggregation):
                    raise ValueError(
                        "Aggregation function is not permitted."
                    )

                if aggregation != "count":
                    if not pd.api.types.is_numeric_dtype(
                        data[metric]
                    ):
                        raise ValueError(
                            "Aggregation requires a numeric column."
                        )

                result = (
                    data.groupby(group_columns)[metric]
                    .agg(aggregation)
                    .reset_index()
                )

            # Operation 3: Top K records
            elif operation == "top_k":

                metric = query_plan.metric

                self._check_column(metric)

                if not pd.api.types.is_numeric_dtype(
                    data[metric]
                ):
                    raise ValueError(
                        "Top K requires a numeric column."
                    )

                limit = query_plan.limit

                if not isinstance(limit, int) or isinstance(limit, bool):
                    raise ValueError("Limit must be an integer.")

                if not 1 <= limit <= 100:
                    raise ValueError(
                        "Limit must be between 1 and 100."
                    )

                if query_plan.sort_order == "desc":
                    result = data.nlargest(limit, metric)

                elif query_plan.sort_order == "asc":
                    result = data.nsmallest(limit, metric)

                else:
                    raise ValueError(
                        "Sort order must be asc or desc."
                    )

            # Operation 4: Dataset description
            elif operation == "describe":

                numeric_columns = data.select_dtypes(
                    include="number"
                )

                if query_plan.columns:

                    for column in query_plan.columns:
                        self._check_column(column)

                    numeric_columns = numeric_columns[
                        query_plan.columns
                    ]

                result = numeric_columns.describe()

                result.index.name = "Statistic"
                result = result.reset_index()

            else:

                raise ValueError(
                    "Unsupported operation."
                )

            # Convert output into records
            records = result.head(100).to_dict(
                orient="records"
            )

            # Make results JSON-friendly
            clean_records = []

            for record in records:

                clean_record = {}

                for key, value in record.items():

                    if pd.isna(value):
                        clean_record[key] = None

                    elif isinstance(value, pd.Timestamp):
                        clean_record[key] = value.isoformat()

                    elif hasattr(value, "item"):
                        clean_record[key] = value.item()

                    else:
                        clean_record[key] = value

                clean_records.append(clean_record)

            return ExecutionResult(
                status="ok",
                applied_filters=applied_filters,
                records=clean_records,
                summary={
                    "rows_returned": len(result),
                    "rows_displayed": len(clean_records)
                },
                message="Analysis completed successfully."
            )

        except Exception as error:

            return ExecutionResult(
                status="error",
                message=str(error)
            )
