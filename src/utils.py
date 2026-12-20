import json
from typing import Any

from src.logger_setup import utils_logger


def load_operations(file_path: str) -> list[dict[str, Any]]:
    """
    Читает JSON-файл с данными о финансовых транзакциях.

    :param file_path: Путь к JSON-файлу.
    :return: Список словарей с транзакциями или пустой список при ошибке.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            parsed: Any = json.load(file)

        if not isinstance(parsed, list):
            utils_logger.error("JSON не является списком")
            return []

        result: list[dict[str, Any]] = [
            item for item in parsed if isinstance(item, dict)
        ]
        utils_logger.info(f"Файл {file_path} успешно прочитан.")
        return result
    except FileNotFoundError:
        utils_logger.error(f"Файл {file_path} не найден.")
        return []
    except json.JSONDecodeError:
        utils_logger.error(f"Ошибка декодирования JSON в {file_path}.")
        return []
    except Exception as e:
        utils_logger.error(f"Неизвестная ошибка: {e}")
        return []
