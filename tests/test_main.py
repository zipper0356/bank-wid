from typing import Any
from unittest.mock import patch

import pytest

from main import (
    filter_rub,
    format_date,
    get_transaction_amount_and_currency,
    main,
    mask_requisite,
    print_transactions,
)


def test_format_date() -> None:
    """Проверка преобразования даты."""
    assert format_date("2019-12-08T12:00:00") == "08.12.2019"
    assert format_date("не дата") == "не дата"


def test_mask_requisite() -> None:
    """Проверка маскирования карт и счетов."""
    assert mask_requisite("Счет 73654108430135874305") == "Счет **4305"
    assert (
        mask_requisite("MasterCard 7158300734726758")
        == "MasterCard 7158 30** **** 6758"
    )
    assert mask_requisite("") == ""
    assert mask_requisite("abc") == "abc"


def test_amount_and_filter_rub() -> None:
    """Проверка извлечения суммы/валюты и фильтрации по RUB."""
    data: list[dict[str, Any]] = [
        {
            "operationAmount": {
                "amount": "1000",
                "currency": {"code": "RUB"},
            }
        },
        {
            "operationAmount": {
                "amount": "50",
                "currency": {"code": "USD"},
            }
        },
        {"amount": 200, "currency_code": "RUB"},
    ]
    assert get_transaction_amount_and_currency(data[0]) == (1000.0, "RUB")
    assert len(filter_rub(data)) == 2


def test_print_transactions_empty(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Проверка вывода при пустом списке транзакций."""
    print_transactions([])
    captured = capsys.readouterr()
    assert "Не найдено ни одной транзакции" in captured.out


def test_print_transactions_full(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Проверка форматированного вывода операций."""
    transactions: list[dict[str, Any]] = [
        {
            "date": "2019-12-08T12:00:00",
            "description": "Открытие вклада",
            "to": "Счет 73654108430135874305",
            "operationAmount": {
                "amount": "40542",
                "currency": {"code": "RUB"},
            },
        }
    ]
    print_transactions(transactions)
    captured = capsys.readouterr()
    assert "08.12.2019 Открытие вклада" in captured.out
    assert "Счет **4305" in captured.out
    assert "Сумма: 40542 руб." in captured.out


@patch("main.load_operations")
@patch("builtins.input")
def test_main_full_flow(
    mock_input: Any,
    mock_load: Any,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Проверка полного сценария работы функции main."""
    mock_load.return_value = [
        {
            "state": "EXECUTED",
            "date": "2019-12-08T12:00:00",
            "description": "Открытие вклада",
            "to": "Счет 73654108430135874305",
            "operationAmount": {
                "amount": "40542",
                "currency": {"code": "RUB"},
            },
        }
    ]
    mock_input.side_effect = [
        "1",
        "test",
        "executed",
        "да",
        "по возрастанию",
        "нет",
        "нет",
    ]
    main()
    captured = capsys.readouterr()
    assert 'Статус операции "test" недоступен.' in captured.out
    assert 'Операции отфильтрованы по статусу "EXECUTED"' in captured.out
    assert "Всего банковских операций в выборке: 1" in captured.out
