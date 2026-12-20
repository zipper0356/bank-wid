import json
from typing import Any

from src.logger_setup import utils_logger


def load_operations(file_path: str) -> list[dict[str, Any]]:
    """Читает JSON-файл."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            if not isinstance(data, list):
                utils_logger.error("JSON не является списком")
                return []
            utils_logger.info(f"Файл {file_path} успешно прочитан.")
            return data
    except FileNotFoundError:
        utils_logger.error(f"Файл {file_path} не найден.")
        return []
    except json.JSONDecodeError:
        utils_logger.error(f"Ошибка декодирования JSON в {file_path}.")
        return []
    except Exception as e:
        utils_logger.error(f"Неизвестная ошибка: {e}")
        return []
