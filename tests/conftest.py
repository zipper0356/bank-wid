import sys
from pathlib import Path

import pytest

# Добавляем корень проекта в пути поиска
root_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root_dir))


@pytest.fixture
def sample_operations() -> list[dict[str, object]]:
    """Фикстура с тестовыми данными операций для проверки сортировки."""
    return [
        {"id": 1, "state": "EXECUTED", "date": "2023-01-01"},
        {"id": 2, "state": "CANCELED", "date": "2023-05-15"},  # Самая новая дата
        {"id": 3, "state": "EXECUTED", "date": "2022-12-31"},  # Самая старая дата
        {"id": 4, "state": "PENDING", "date": "2023-02-01"},
    ]
