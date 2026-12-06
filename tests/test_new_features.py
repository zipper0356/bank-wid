import json
from unittest.mock import mock_open, patch
import pytest
from src.utils import load_operations
from src.external_api import convert_to_rub


# ========== ТЕСТЫ ДЛЯ UTILS ==========

@patch("builtins.open", new_callable=mock_open, read_data='[{"id": 1}, {"id": 2}]')
def test_load_operations_success(mock_file) -> None:
    """Тест успешного чтения списка."""
    result = load_operations("dummy_path.json")
    assert result == [{"id": 1}, {"id": 2}]
    mock_file.assert_called_once_with("dummy_path.json", 'r', encoding='utf-8')


@patch("builtins.open", new_callable=mock_open, read_data='{"id": 1}')
def test_load_operations_not_a_list(mock_file) -> None:
    """Тест: если в файле словарь, а не список — возвращаем []."""
    result = load_operations("dummy_path.json")
    assert result == []


@patch("builtins.open", side_effect=FileNotFoundError)
def test_load_operations_file_not_found(mock_file) -> None:
    """Тест: если файл не найден — возвращаем []."""
    result = load_operations("nonexistent.json")
    assert result == []


# ========== ТЕСТЫ ДЛЯ EXTERNAL_API ==========

def test_convert_to_rub_already_rub() -> None:
    """Тест: если валюта уже рубли, API не вызывается."""
    transaction = {"operationAmount": {"amount": "1000.0", "currency": {"code": "RUB"}}}
    assert convert_to_rub(transaction) == 1000.0


@patch("src.external_api.requests.get")
def test_convert_to_rub_usd_api_call(mock_get) -> None:
    """Тест: конвертация USD через Mock API."""
    transaction = {"operationAmount": {"amount": "100.0", "currency": {"code": "USD"}}}

    # Имитируем успешный ответ от API
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"result": 7500.0}

    result = convert_to_rub(transaction)
    assert result == 7500.0
    mock_get.assert_called_once()


@patch("src.external_api.requests.get")
def test_convert_to_rub_api_error(mock_get) -> None:
    """Тест: если API вернул ошибку, возвращаем 0.0."""
    transaction = {"operationAmount": {"amount": "100.0", "currency": {"code": "EUR"}}}

    # Имитируем ошибку сети или 500-й ответ
    mock_get.side_effect = Exception("API Error")

    result = convert_to_rub(transaction)
    assert result == 0.0
