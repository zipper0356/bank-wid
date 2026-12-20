import re
from typing import Any

from src.file_readers import read_csv_transactions, read_excel_transactions
from src.masks import get_mask_account, get_mask_card_number
from src.processing import sort_by_date
from src.services import process_bank_search
from src.utils import load_operations

ALLOWED_STATUSES = ("EXECUTED", "CANCELED", "PENDING")


def format_date(date_str: str) -> str:
    """
    Преобразует дату из ISO-формата в формат ДД.ММ.ГГГГ.

    :param date_str: Строка с датой.
    :return: Отформатированная дата.
    """
    match = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(date_str))
    if match:
        year, month, day = match.groups()
        return f"{day}.{month}.{year}"
    return str(date_str)


def mask_requisite(value: str) -> str:
    """
    Маскирует номер карты или счета, сохраняя платежную систему.

    :param value: Исходная строка с реквизитом.
    :return: Замаскированная строка.
    """
    if not value:
        return ""
    digits = re.sub(r"\D", "", value)
    if not digits:
        return value
    if value.lower().startswith("счет") or len(digits) == 20:
        return f"Счет {get_mask_account(digits)}"

    prefix_match = re.match(r"^([^\d]+)", value.strip())
    prefix = prefix_match.group(1).strip() if prefix_match else ""
    masked_card = get_mask_card_number(digits)
    if prefix:
        return f"{prefix} {masked_card}"
    return masked_card


def get_transaction_amount_and_currency(
    operation: dict[str, Any],
) -> tuple[float, str]:
    """
    Извлекает сумму и код валюты из словаря операции.

    :param operation: Словарь с данными транзакции.
    :return: Кортеж (сумма, код валюты).
    """
    op_amount = operation.get("operationAmount")
    if isinstance(op_amount, dict):
        raw_amount = op_amount.get("amount", 0)
        amount = float(raw_amount)
        currency_info = op_amount.get("currency", {})
        currency = (
            str(currency_info.get("code", "RUB"))
            if isinstance(currency_info, dict)
            else "RUB"
        )
        return amount, currency

    raw_flat_amount = operation.get("amount", 0)
    amount = float(raw_flat_amount or 0)
    currency = str(operation.get("currency_code") or operation.get("currency") or "RUB")
    return amount, currency


def filter_rub(transactions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    Оставляет только рублевые транзакции.

    :param transactions: Список операций.
    :return: Отфильтрованный список рублевых операций.
    """
    result: list[dict[str, Any]] = []
    for op in transactions:
        _, currency = get_transaction_amount_and_currency(op)
        if currency.upper() == "RUB":
            result.append(op)
    return result


def ask_yes_no(prompt: str) -> bool:
    """
    Запрашивает у пользователя ответ Да/Нет.

    :param prompt: Текст вопроса.
    :return: True, если пользователь ответил «да», иначе False.
    """
    while True:
        print(f"{prompt} Да/Нет")
        answer = input().strip().lower()
        if answer in ("да", "нет"):
            return answer == "да"
        print("Пожалуйста, введите 'Да' или 'Нет'.")


def format_requisites(from_val: str, to_val: str) -> str:
    """
    Формирует строку с замаскированными реквизитами.

    :param from_val: Реквизит отправителя.
    :param to_val: Реквизит получателя.
    :return: Строка с реквизитами.
    """
    if from_val and to_val:
        return f"{mask_requisite(from_val)} -> {mask_requisite(to_val)}"
    if to_val:
        return mask_requisite(to_val)
    if from_val:
        return mask_requisite(from_val)
    return ""


def format_amount_line(amount: float, currency: str) -> str:
    """
    Формирует строку с суммой операции.

    :param amount: Сумма операции.
    :param currency: Код валюты.
    :return: Строка вида 'Сумма: 100 руб.'.
    """
    currency_label = "руб." if currency.upper() == "RUB" else currency
    amount_str = str(int(amount)) if amount.is_integer() else str(amount)
    return f"Сумма: {amount_str} {currency_label}"


def print_transaction(operation: dict[str, Any]) -> None:
    """
    Выводит одну транзакцию в консоль.

    :param operation: Словарь с данными транзакции.
    :return: None
    """
    date_str = format_date(str(operation.get("date", "")))
    description = str(operation.get("description", ""))
    from_val = str(operation.get("from", "") or "")
    to_val = str(operation.get("to", "") or "")
    amount, currency = get_transaction_amount_and_currency(operation)

    print()
    print(f"{date_str} {description}")
    requisites = format_requisites(from_val, to_val)
    if requisites:
        print(requisites)
    print(format_amount_line(amount, currency))


def print_transactions(transactions: list[dict[str, Any]]) -> None:
    """
    Выводит отформатированный список транзакций в консоль.

    :param transactions: Список операций для вывода.
    :return: None
    """
    if not transactions:
        print(
            "Не найдено ни одной транзакции, " "подходящей под ваши условия фильтрации"
        )
        return

    print(f"Всего банковских операций в выборке: {len(transactions)}")
    for operation in transactions:
        print_transaction(operation)


def choose_transactions() -> list[dict[str, Any]]:
    """
    Выводит меню и загружает транзакции из выбранного источника.

    :return: Список транзакций.
    """
    print("Привет! Добро пожаловать в программу работы " "с банковскими транзакциями.")
    print("Выберите необходимый пункт меню:")
    print("1. Получить информацию о транзакциях из JSON-файла")
    print("2. Получить информацию о транзакциях из CSV-файла")
    print("3. Получить информацию о транзакциях из XLSX-файла")

    choice = input().strip()
    while choice not in ("1", "2", "3"):
        print("Некорректный пункт меню. Введите 1, 2 или 3:")
        choice = input().strip()

    if choice == "1":
        print("Для обработки выбран JSON-файл.")
        return load_operations("data/operations.json")
    if choice == "2":
        print("Для обработки выбран CSV-файл.")
        return read_csv_transactions("data/transactions.csv")
    print("Для обработки выбран XLSX-файл.")
    return read_excel_transactions("data/transactions_excel.xlsx")


def prompt_status() -> str:
    """
    Запрашивает у пользователя статус операции.

    :return: Код статуса в верхнем регистре.
    """
    statuses_str = ", ".join(ALLOWED_STATUSES)
    status = ""
    while status not in ALLOWED_STATUSES:
        print("Введите статус, по которому необходимо выполнить фильтрацию")
        print(f"Доступные для фильтровки статусы: {statuses_str}")
        raw_status = input().strip()
        status = raw_status.upper()
        if status not in ALLOWED_STATUSES:
            print(f'Статус операции "{raw_status}" недоступен.')
    return status


def apply_date_sorting(
    transactions: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """
    Спрашивает пользователя о сортировке и сортирует операции по дате.

    :param transactions: Список операций.
    :return: Отсортированный или исходный список.
    """
    if not ask_yes_no("Отсортировать операции по дате?"):
        return transactions

    order = ""
    while order not in ("по возрастанию", "по убыванию"):
        print("Отсортировать по возрастанию или по убыванию?")
        order = input().strip().lower()
    return sort_by_date(transactions, reverse=(order == "по убыванию"))


def apply_additional_filters(
    transactions: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """
    Применяет фильтр по рублям и поиск по описанию.

    :param transactions: Список операций.
    :return: Отфильтрованный список.
    """
    filtered = transactions
    if ask_yes_no("Выводить только рублевые транзакции?"):
        filtered = filter_rub(filtered)

    question = "Отфильтровать список транзакций " "по определенному слову в описании?"
    if ask_yes_no(question):
        print("Введите слово для поиска:")
        word = input().strip()
        filtered = process_bank_search(filtered, word)
    return filtered


def main() -> None:
    """
    Основная логика работы программы с банковскими транзакциями.

    :return: None
    """
    transactions = choose_transactions()
    status = prompt_status()
    print(f'Операции отфильтрованы по статусу "{status}"')
    filtered = [op for op in transactions if str(op.get("state", "")).upper() == status]
    filtered = apply_date_sorting(filtered)
    filtered = apply_additional_filters(filtered)
    print("Распечатываю итоговый список транзакций...")
    print_transactions(filtered)


if __name__ == "__main__":
    main()
