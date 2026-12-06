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
    amount_str = transaction.get("operationAmount", {}).get("amount", "0")
    currency = transaction.get("operationAmount", {}).get("currency", {}).get("code", "RUB")

    try:
        amount = float(amount_str)
    except ValueError:
        return 0.0

    if currency == "RUB":
        return amount

    api_key = os.getenv("API_KEY")
    url = f"https://api.apilayer.com/exchangerates_data/convert?to=RUB&from={currency}&amount={amount}"
    headers = {"apikey": api_key}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        return float(data.get("result", 0.0))
    except Exception as e:
        print(f"Ошибка при конвертации: {e}")
        return 0.0
