from src.logger_setup import masks_logger


def get_mask_card_number(card_number: str) -> str:
    """
    Возвращает маску номера карты в формате: 7000 79** **** 6361.

    :param card_number: Номер карты (строка из 16 цифр).
    :return: Замаскированный номер карты или сообщение об ошибке.
    """
    try:
        clean_card = str(card_number).replace(" ", "")
        if not clean_card.isdigit() or len(clean_card) != 16:
            raise ValueError("Некорректный номер карты")

        masked = (
            f"{clean_card[:4]} {clean_card[4:6]}** "
            f"**** {clean_card[-4:]}"
        )
        masks_logger.info(f"Успешно замаскирована карта: {masked}")
        return masked
    except Exception as e:
        masks_logger.error(f"Ошибка при маскировании карты: {e}")
        return "Некорректный номер карты"


def get_mask_account(account_number: str) -> str:
    """
    Возвращает маску номера счета в формате: **4305.

    :param account_number: Номер счета.
    :return: Замаскированный номер счета или сообщение об ошибке.
    """
    try:
        clean_acc = str(account_number).replace(" ", "")
        if not clean_acc.isdigit():
            raise ValueError("Некорректный номер счета")

        masked = f"**{clean_acc[-4:]}"
        masks_logger.info(f"Успешно замаскирован счет: {masked}")
        return masked
    except Exception as e:
        masks_logger.error(f"Ошибка при маскировании счета: {e}")
        return "Некорректный номер счета"
