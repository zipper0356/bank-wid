from typing import Any


def filter_by_state(
    operations: list[dict[str, Any]], state: str = "EXECUTED"
) -> list[dict[str, Any]]:
    """
    Фильтрует список операций по заданному состоянию (state).
    """
    return [op for op in operations if op.get("state") == state]


def sort_by_date(
    operations: list[dict[str, Any]], reverse: bool = False
) -> list[dict[str, Any]]:
    """
    Сортирует список операций по дате.
    """
    return sorted(operations, key=lambda x: x.get("date", ""), reverse=reverse)
