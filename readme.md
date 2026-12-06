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

# Тестирование
Для запуска тестов и проверки покрытия
используйте команду:
'''bash
pytest --cov=src --cov-report=html

## Модуль `generators` (Генераторы)

Модуль предназначен для эффективной обработки больших объемов данных (транзакций) с использованием генераторов Python.

### Функции:

1. `filter_by_currency(transactions, currency)`:
   Фильтрует список транзакций по заданной валюте (например, 'USD' или 'RUB'). Возвращает итератор, который поочередно выдает подходящие транзакции.

2. `transaction_descriptions(transactions)`:
   Принимает список транзакций и возвращает генератор, который поочередно выдает описания (поле `description`) для каждой транзакции.

3. `card_number_generator(start, stop)`:
   Генератор номеров банковских карт. Принимает начальное и конечное значения диапазона и выдает номера карт в формате `XXXX XXXX XXXX XXXX`.

### Примеры использования:

```python
from src.generators import filter_by_currency, transaction_descriptions

# Фильтрация транзакций по валюте
usd_transactions = filter_by_currency(transactions, "USD")
print(next(usd_transactions))

# Получение описаний транзакций
descriptions = transaction_descriptions(transactions)
print(next(descriptions))

## Модуль 13. Работа с JSON, API и тестирование

В рамках этого модуля в проект были добавлены следующие функции:

*   **Чтение JSON-файлов:** Реализована функция `load_operations` в модуле `src/utils.py` для безопасного чтения данных о финансовых транзакциях из файла `data/operations.json`.
*   **Конвертация валют:** В модуле `src/external_api.py` реализована функция `convert_to_rub`, которая конвертирует суммы в USD и EUR в рубли с использованием внешнего API (apilayer). Секретные ключи скрыты в переменных окружения (`.env`).
*   **Тестирование:** Написаны тесты с использованием библиотеки `unittest.mock` (Mock и patch) для изоляции запросов к API и чтения файлов. Покрытие кода тестами составляет более 80%.
*   **Типизация:** Весь новый код типизирован и успешно проходит проверку `mypy`.
