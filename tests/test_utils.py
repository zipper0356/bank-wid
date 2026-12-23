from typing import Any
from unittest.mock import mock_open, patch

from src.utils import load_operations


@patch(
    "builtins.open",
    new_callable=mock_open,
    read_data='[{"id": 1, "state": "EXECUTED"}]',
)
def test_load_operations_success(mock_file: Any) -> None:
    """Успешное чтение JSON-списка."""
    result = load_operations("data/operations.json")

    assert result == [{"id": 1, "state": "EXECUTED"}]
    mock_file.assert_called_once_with("data/operations.json", "r", encoding="utf-8")


@patch("builtins.open", new_callable=mock_open, read_data='{"id": 1}')
def test_load_operations_not_a_list(mock_file: Any) -> None:
    """Если JSON не список — возвращается пустой список."""
    result = load_operations("data/operations.json")

    assert result == []


@patch(
    "builtins.open",
    new_callable=mock_open,
    read_data='[{"id": 1}, "not_a_dict", 42]',
)
def test_load_operations_filters_non_dicts(mock_file: Any) -> None:
    """Из списка оставляются только словари."""
    result = load_operations("data/operations.json")

    assert result == [{"id": 1}]


@patch("builtins.open", side_effect=FileNotFoundError)
def test_load_operations_file_not_found(mock_file: Any) -> None:
    """Отсутствие файла возвращает пустой список."""
    result = load_operations("data/missing.json")

    assert result == []


@patch(
    "builtins.open",
    new_callable=mock_open,
    read_data="invalid json {",
)
def test_load_operations_invalid_json(mock_file: Any) -> None:
    """Некорректный JSON возвращает пустой список."""
    result = load_operations("data/broken.json")

    assert result == []


@patch("builtins.open", side_effect=PermissionError("No access"))
def test_load_operations_general_error(mock_file: Any) -> None:
    """Любая другая ошибка возвращает пустой список."""
    result = load_operations("data/secret.json")

    assert result == []
