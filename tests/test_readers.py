from unittest.mock import MagicMock, patch

from src.file_readers import read_csv_transactions, read_excel_transactions


@patch("src.file_readers.pd.read_csv")
def test_read_csv_transactions_success(mock_read_csv: MagicMock) -> None:
    """Тест успешного чтения CSV с разделителем ';' через Mock и patch."""
    mock_df = MagicMock()
    mock_df.fillna.return_value = mock_df
    mock_df.to_dict.return_value = [
        {
            "id": "1",
            "state": "EXECUTED",
            "amount": "100.0",
            "currency_code": "RUB",
        },
        {
            "id": "2",
            "state": "CANCELED",
            "amount": "50.0",
            "currency_code": "USD",
        },
    ]
    mock_read_csv.return_value = mock_df

    result = read_csv_transactions("data/transactions.csv")

    assert len(result) == 2
    assert result[0]["id"] == "1"
    assert result[0]["currency_code"] == "RUB"
    mock_read_csv.assert_called_once_with("data/transactions.csv", sep=";")


@patch("src.file_readers.pd.read_csv")
def test_read_csv_transactions_error(mock_read_csv: MagicMock) -> None:
    """Тест обработки ошибки при чтении CSV."""
    mock_read_csv.side_effect = FileNotFoundError("File not found")

    result = read_csv_transactions("data/nonexistent.csv")

    assert result == []


@patch("src.file_readers.pd.read_excel")
def test_read_excel_transactions_success(mock_read_excel: MagicMock) -> None:
    """Тест успешного чтения Excel с использованием Mock и patch."""
    mock_df = MagicMock()
    mock_df.fillna.return_value = mock_df
    mock_df.to_dict.return_value = [
        {
            "id": 10,
            "state": "EXECUTED",
            "amount": 250.0,
            "currency_code": "EUR",
        },
    ]
    mock_read_excel.return_value = mock_df

    result = read_excel_transactions("data/transactions_excel.xlsx")

    assert len(result) == 1
    assert result[0]["id"] == 10
    mock_read_excel.assert_called_once_with("data/transactions_excel.xlsx")


@patch("src.file_readers.pd.read_excel")
def test_read_excel_transactions_error(mock_read_excel: MagicMock) -> None:
    """Тест обработки ошибки при чтении Excel."""
    mock_read_excel.side_effect = Exception("Corrupted file")

    result = read_excel_transactions("data/broken.xlsx")

    assert result == []
