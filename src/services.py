import re
from collections import Counter
from typing import Any


def process_bank_search(
    data: list[dict[str, Any]], search: str
) -> list[dict[str, Any]]:
    """
    Ищет банковские операции, в описании которых встречается заданная строка.

    :param data: Список словарей с данными о транзакциях.
    :param search: Строка для поиска в поле description.
    :return: Список словарей с подходящими операциями.
    """
    if not search:
        return data
    pattern = re.compile(re.escape(search), re.IGNORECASE)
    result: list[dict[str, Any]] = []
    for operation in data:
        description = str(operation.get("description", ""))
        if pattern.search(description):
            result.append(operation)
    return result


def process_bank_operations(
    data: list[dict[str, Any]], categories: list[str]
) -> dict[str, int]:
    """
    Подсчитывает количество операций по заданным категориям.

    :param data: Список словарей с данными о транзакциях.
    :param categories: Список названий категорий для подсчета.
    :return: Словарь, где ключи — категории, а значения — количество операций.
    """
    found_categories: list[str] = []
    for operation in data:
        description = str(operation.get("description", "")).lower()
        for category in categories:
            if category.lower() in description:
                found_categories.append(category)
    return dict(Counter(found_categories))
