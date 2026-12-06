import os
from typing import Any

import requests
from dotenv import load_dotenv

# Загружаем переменные окружения из .env
load_dotenv()


def convert_to_rub(transaction: dict[str, Any]) -> float:
    """
    Конвертирует сумму транзакции в рубли.
    Если валюта RUB, возвращает сумму как есть.
    Если USD или EUR, делает запрос к API.

    :param transaction: Словарь с данными о транзакции.
    :return: Сумма в рублях (float).
    """
    # Безопасно извлекаем сумму и валюту
    operation_amount = transaction.get("operationAmount", {})
    amount_str = operation_amount.get("amount", "0")
    currency = operation_amount.get("currency", {}).get("code", "RUB")

    try:
        amount = float(amount_str)
    except ValueError:
        return 0.0

    # Если валюта уже рубли, API не нужен
    if currency == "RUB":
        return amount

    api_key = os.getenv("API_KEY")

    # Если ключа нет, возвращаем 0.0 (это спасает от ошибки типов в mypy)
    if not api_key:
        return 0.0

    # Разбиваем длинную строку URL на части (решает ошибку flake8 E501)
    url = (
        f"https://api.apilayer.com/exchangerates_data/convert"
        f"?to=RUB&from={currency}&amount={amount}"
    )

    headers = {"apikey": api_key}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        return float(data.get("result", 0.0))
    except Exception:
        # При любой ошибке API (сеть, неверный ключ и т.д.) возвращаем 0.0
        return 0.0
