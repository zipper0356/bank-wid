                                   # Виджет банковских операций клиннта 

Проект представляет собой набор функций для обработки данных о банковских операциях клиента.

## Установка
1.Клонируйте репозиторий.
2.Установите зависимости 'poetry install'.

## Функционал
* Маскировка номеров карт и счетов ('src/widget.py').
* Форматирование даты ('src/widget.py').
* Фильтрация операций по статусу ('src/ processing.py').
* Сортировка операций по дате ('src/ processing.py').

## Примеры использования

'''python
from src. Processing import filter_by_state, sort_by_date

operations = [
    {'id': 41428829, 'state': 'EXECUTED', 'date': '2019-07-03T18:35:29.512364'},
    {'id': 939719570, 'state': 'EXECUTED', 'date': '2018-06-30T02:08:58.425572'},
    {'id': 594226727, ' state': 'CANCELED', 'date': '2018-09-12T21:27:25.241689'}
]

# Фильтрация
executed_ops = filter_by_state(operations)
print(executed_ops)

# Сортировка
sorted_ops = sort_by_date(operations, reverse=False)
print(sorted_ops)

## Модуль 17. Регулярные выражения и сборка модулей

* **Поиск по описанию (`re`):** Функция `process_bank_search` в модуле `src/services.py`.
* **Подсчет категорий (`Counter`):** Функция `process_bank_operations` в модуле `src/services.py`.
* **Интерактивный интерфейс:** Модуль `main.py` объединяет чтение JSON/CSV/XLSX, фильтрацию, сортировку и поиск.
* **Тестирование:** Добавлены тесты `tests/test_services.py` и `tests/test_main.py`.
* 