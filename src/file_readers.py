import logging
from typing import Any, cast

import pandas as pd

logger = logging.getLogger(__name__)


def read_csv_transactions(file_path: str) -> list[dict[str, Any]]:
    """
    Читает финансовые операции из CSV-файла с разделителем ';'.

    :param file_path: Путь к CSV-файлу.
    :return: Список словарей с данными о транзакциях.
    """
    try:
        df = pd.read_csv(file_path, sep=";")
        df = df.fillna("")
        result = cast(list[dict[str, Any]], df.to_dict(orient="records"))
        logger.info(f"Успешно прочитан CSV-файл: {file_path}")
        return result
    except Exception as e:
        logger.error(f"Ошибка чтения CSV-файла {file_path}: {e}")
        return []


def read_excel_transactions(file_path: str) -> list[dict[str, Any]]:
    """
    Читает финансовые операции из Excel-файла (.xlsx).

    :param file_path: Путь к Excel-файлу.
    :return: Список словарей с данными о транзакциях.
    """
    try:
        df = pd.read_excel(file_path)
        df = df.fillna("")
        result = cast(list[dict[str, Any]], df.to_dict(orient="records"))
        logger.info(f"Успешно прочитан Excel-файл: {file_path}")
        return result
    except Exception as e:
        logger.error(f"Ошибка чтения Excel-файла {file_path}: {e}")
        return []
