import json
from typing import Any


def load_operations(file_path: str) -> list[dict[str, Any]]:
    """
    Читает JSON-файл с операциями.

    :param file_path: Путь к JSON-файлу.
    :return: Список словарей с данными о транзакциях.
             Возвращает пустой список при ошибках.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)

            # Проверка, что загружен именно список
            if not isinstance(data, list):
                return []
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        return []
