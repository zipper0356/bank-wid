from typing import Any

from src.processing import filter_by_state, sort_by_date


def test_filter_by_state_default(sample_operations: list[dict[str, Any]]) -> None:
    """Тест фильтрации по умолчанию (state='EXECUTED')."""
    result = filter_by_state(sample_operations)
    assert len(result) == 2
    assert result[0]["id"] == 1
    assert result[1]["id"] == 3


def test_filter_by_state_custom(sample_operations: list[dict[str, Any]]) -> None:
    """Тест фильтрации по заданному состоянию ('CANCELED')."""
    result = filter_by_state(sample_operations, state='CANCELED')
    assert len(result) == 1
    assert result[0]["id"] == 2


def test_filter_by_state_empty(sample_operations: list[dict[str, Any]]) -> None:
    """Тест фильтрации по несуществующему состоянию."""
    result = filter_by_state(sample_operations, state='UNKNOWN')
    assert result == []


def test_sort_by_date_ascending(sample_operations: list[dict[str, Any]]) -> None:
    """Тестирование сортировки по возрастанию (по умолчанию)."""
    result = sort_by_date(sample_operations)
    assert result[0]["id"] == 3  # Самая старая дата
    assert result[-1]["id"] == 2  # Самая новая дата


def test_sort_by_date_descending(sample_operations: list[dict[str, Any]]) -> None:
    """Тестирование сортировки по убыванию (от новых к старым)."""
    result = sort_by_date(sample_operations, reverse=True)
    assert result[0]["id"] == 2  # Самая новая дата
    assert result[-1]["id"] == 3  # Самая старая дата
