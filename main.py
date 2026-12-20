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
    """
    match = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(date_str))
    if match:
        year, month, day = match.groups()
        return f"{day}.{month}.{year}"
    return str(date_str)


def mask_requisite(value: str) -> str:
    """
    Маскирует номер карты или счета.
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
    """
    op_amount = operation.get("operationAmount")
    if isinstance(op_amount, dict):
        amount = float(op_amount.get("amount", 0))
        currency_info = op_amount.get("currency", {})
        currency = (
            str(currency_info.get("code", "RUB"))
            if isinstance(currency_info, dict)
            else "RUB"
        )
        return amount, currency

    amount = float(operation.get("amount", 0) or 0)
    currency = str(operation.get("currency_code") or operation.get("currency") or "RUB")
    return amount, currency


def filter_rub(transactions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    Оставляет только рублевые транзакции.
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
    """
    while True:
        print(f"{prompt} Да/Нет")
        answer = input().strip().lower()
        if answer in ("да", "нет"):
            return answer == "да"
        print("Пожалуйста, введите 'Да' или 'Нет'.")


def print_transactions(transactions: list[dict[str, Any]]) -> None:
    """
    Выводит отформатированный список транзакций в консоль.
    """
    if not transactions:
        print(
            "Не найдено ни одной транзакции, " "подходящей под ваши условия фильтрации"
        )
        return

    print(f"Всего банковских операций в выборке: {len(transactions)}")
    for op in transactions:
        date_str = format_date(str(op.get("date", "")))
        description = str(op.get("description", ""))
        from_val = str(op.get("from", "") or "")
        to_val = str(op.get("to", "") or "")
        amount, currency = get_transaction_amount_and_currency(op)

        print()
        print(f"{date_str} {description}")
        if from_val and to_val:
            print(f"{mask_requisite(from_val)} -> {mask_requisite(to_val)}")
        elif to_val:
            print(mask_requisite(to_val))
        elif from_val:
            print(mask_requisite(from_val))

        currency_label = "руб." if currency.upper() == "RUB" else currency
        amount_str = str(int(amount)) if amount.is_integer() else str(amount)
        print(f"Сумма: {amount_str} {currency_label}")


def main() -> None:
    """
    Основная логика работы программы с банковскими транзакциями.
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
        transactions = load_operations("data/operations.json")
    elif choice == "2":
        print("Для обработки выбран CSV-файл.")
        transactions = read_csv_transactions("data/transactions.csv")
    else:
        print("Для обработки выбран XLSX-файл.")
        transactions = read_excel_transactions("data/transactions_excel.xlsx")

    statuses_str = ", ".join(ALLOWED_STATUSES)
    status = ""
    while status not in ALLOWED_STATUSES:
        print("Введите статус, по которому необходимо выполнить фильтрацию")
        print(f"Доступные для фильтровки статусы: {statuses_str}")
        raw_status = input().strip()
        status = raw_status.upper()
        if status not in ALLOWED_STATUSES:
            print(f'Статус операции "{raw_status}" недоступен.')

    print(f'Операции отфильтрованы по статусу "{status}"')
    filtered = [op for op in transactions if str(op.get("state", "")).upper() == status]

    if ask_yes_no("Отсортировать операции по дате?"):
        order = ""
        while order not in ("по возрастанию", "по убыванию"):
            print("Отсортировать по возрастанию или по убыванию?")
            order = input().strip().lower()
        filtered = sort_by_date(filtered, reverse=(order == "по убыванию"))

    if ask_yes_no("Выводить только рублевые транзакции?"):
        filtered = filter_rub(filtered)

    if ask_yes_no("Отфильтровать список транзакций по определенному слову в описании?"):
        print("Введите слово для поиска:")
        word = input().strip()
        filtered = process_bank_search(filtered, word)

    print("Распечатываю итоговый список транзакций...")
    print_transactions(filtered)


if __name__ == "__main__":
    main()
