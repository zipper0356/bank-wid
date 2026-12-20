from typing import Any


def filter_by_state(
    operations: list[dict[str, Any]], state: str = "EXECUTED"
) -> list[dict[str, Any]]:
    """
    Фильтрует список операций по заданному состоянию (state).

    :param operations: Список словарей с операциями.
    :param state: Состояние операции для фильтрации.
    :return: Отфильтрованный список операций.
    """
    return [op for op in operations if op.get("state") == state]


def sort_by_date(
    operations: list[dict[str, Any]], reverse: bool = False
) -> list[dict[str, Any]]:
    """
    Сортирует список операций по дате.

    :param operations: Список словарей с операциями.
    :param reverse: Флаг направления сортировки (False — по возрастанию).
    :return: Отсортированный список операций.
    """
    return sorted(
        operations, key=lambda x: str(x.get("date", "")), reverse=reverse
    )
