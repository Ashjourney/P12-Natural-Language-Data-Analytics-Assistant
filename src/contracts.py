
from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class FilterState:
    filters: list = field(default_factory=list)
    group_by: list = field(default_factory=list)
    sort_by: Optional[str] = None
    sort_order: str = "desc"
    turn_count: int = 0


@dataclass
class QueryPlan:
    operation: str
    columns: list = field(default_factory=list)
    filters: list = field(default_factory=list)
    metric: Optional[str] = None
    aggregation: Optional[str] = None
    sort_order: str = "desc"
    limit: int = 5


@dataclass
class ExecutionResult:
    status: str
    applied_filters: list = field(default_factory=list)
    records: list = field(default_factory=list)
    summary: dict = field(default_factory=dict)
    message: str = ""
