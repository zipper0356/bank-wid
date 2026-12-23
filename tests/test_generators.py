from typing import Any

from src.generators import (
    card_number_generator,
    filter_by_currency,
    transaction_descriptions,
)

SAMPLE_TRANSACTIONS: list[dict[str, Any]] = [
    {
        "id": 1,
        "description": "Перевод организации",
        "operationAmount": {"currency": {"code": "USD"}},
    },
    {
        "id": 2,
        "description": "Перевод со счета на счет",
        "operationAmount": {"currency": {"code": "EUR"}},
    },
    {
        "id": 3,
        "description": "Открытие вклада",
        "operationAmount": {"currency": {"code": "USD"}},
    },
]


def test_filter_by_currency() -> None:
    """Генератор возвращает только операции с нужной валютой."""
    result = list(filter_by_currency(SAMPLE_TRANSACTIONS, "USD"))

    assert len(result) == 2
    assert result[0]["id"] == 1
    assert result[1]["id"] == 3


def test_filter_by_currency_empty() -> None:
    """Если операций с валютой нет — генератор пустой."""
    result = list(filter_by_currency(SAMPLE_TRANSACTIONS, "RUB"))

    assert result == []


def test_transaction_descriptions() -> None:
    """Генератор по очереди выдаёт описания операций."""
    descriptions = list(transaction_descriptions(SAMPLE_TRANSACTIONS))

    assert descriptions == [
        "Перевод организации",
        "Перевод со счета на счет",
        "Открытие вклада",
    ]


def test_card_number_generator() -> None:
    """Генератор номеров карт форматирует числа в 16 цифр."""
    cards = list(card_number_generator(1, 3))

    assert cards == [
        "0000 0000 0000 0001",
        "0000 0000 0000 0002",
        "0000 0000 0000 0003",
    ]
