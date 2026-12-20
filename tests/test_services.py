from src.services import process_bank_operations, process_bank_search


def test_process_bank_search_success() -> None:
    """Поиск по описанию находит нужные операции без учета регистра."""
    data = [
        {"id": 1, "description": "Открытие вклада"},
        {"id": 2, "description": "Перевод с карты на карту"},
        {"id": 3, "description": "Оплата ЖКХ"},
    ]
    result = process_bank_search(data, "перевод")
    assert len(result) == 1
    assert result[0]["id"] == 2


def test_process_bank_search_empty_search() -> None:
    """Пустая строка поиска возвращает все операции."""
    data = [{"id": 1, "description": "Открытие вклада"}]
    assert process_bank_search(data, "") == data


def test_process_bank_search_no_matches() -> None:
    """Если совпадений нет, возвращается пустой список."""
    data = [{"id": 1, "description": "Открытие вклада"}]
    assert process_bank_search(data, "несуществующее") == []


def test_process_bank_operations_counts() -> None:
    """Подсчет количества операций по категориям."""
    data = [
        {"description": "Перевод с карты на карту"},
        {"description": "Перевод организации"},
        {"description": "Открытие вклада"},
        {"description": "Оплата услуг"},
    ]
    categories = ["Перевод", "Открытие", "Оплата", "Неизвестно"]
    result = process_bank_operations(data, categories)
    assert result == {"Перевод": 2, "Открытие": 1, "Оплата": 1}
