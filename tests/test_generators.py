import pytest

from decorators import log


def test_log_success_console(capsys: pytest.CaptureFixture) -> None:
    """Тест: успешное выполнение с выводом в консоль."""

    @log()
    def add(a: int, b: int) -> int:
        return a + b

    assert add(1, 2) == 3
    captured = capsys.readouterr()
    assert captured.out == "add ok\n"


def test_log_error_console(capsys: pytest.CaptureFixture) -> None:
    """Тест: обработка ошибки с выводом в консоль."""

    @log()
    def divide(a: int, b: int) -> float:
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(1, 0)

    captured = capsys.readouterr()
    assert captured.out == "divide error: division by zero. Inputs: (1, 0), {}\n"


def test_log_success_file(tmp_path) -> None:
    """Тест: успешное выполнение с записью в файл."""
    file_path = tmp_path / "test_log.txt"

    @log(filename=str(file_path))
    def multiply(a: int, b: int) -> int:
        return a * b

    assert multiply(2, 3) == 6

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    assert content == "multiply ok\n"


def test_log_error_file(tmp_path) -> None:
    """Тест: обработка ошибки с записью в файл."""
    file_path = tmp_path / "test_error_log.txt"

    @log(filename=str(file_path))
    def faulty_func(a: int) -> None:
        raise ValueError("Custom error")

    with pytest.raises(ValueError):
        faulty_func(5)

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    assert content == "faulty_func error: Custom error. Inputs: (5,), {}\n"
