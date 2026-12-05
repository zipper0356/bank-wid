import functools
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec('P')
R = TypeVar('R')


def log(filename: str | None = None) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """
    Декоратор для логирования выполнения функций.

    Записывает имя функции и результат при успехе.
    При ошибке записывает имя функции, текст ошибки и входные аргументы.
    Выводит информацию в консоль, если filename не указан, иначе пишет в файл.

    :param filename: Имя файла для записи логов (необязательный).
    :return: Обернутую функцию.
    """
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            try:
                # Выполняем функцию
                result = func(*args, **kwargs)
                log_message = f"{func.__name__} ok"
                return result  # ВАЖНО: возвращаем результат, как просил наставник
            except Exception as e:
                # Формируем сообщение об ошибке строго по ТЗ
                log_message = f"{func.__name__} error: {e}. Inputs: {args}, {kwargs}"
                raise e  # Пробрасываем ошибку дальше
            finally:
                # Логирование (сработает в любом случае)
                if filename:
                    with open(filename, 'a', encoding='utf-8') as file:
                        file.write(log_message + '\n')
                else:
                    print(log_message)
        return wrapper
    return decorator
