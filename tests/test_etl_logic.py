from unittest.mock import patch
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from src.extract import extract_table
from src.load import load_batch


def test_extract_rejects_unsupported_table():
    connection = MagicMock()

    with pytest.raises(ValueError, match="Unsupported source table"):
        list(extract_table(connection, "unknown_table"))


def test_extract_rejects_invalid_chunk_size():
    connection = MagicMock()

    with pytest.raises(ValueError, match="chunk_size"):
        list(extract_table(connection, "customers", chunk_size=0))


def test_extract_returns_records_in_batches():
    connection = MagicMock()
    result = connection.execution_options.return_value.execute.return_value

    row1 = SimpleNamespace(
        _mapping={"customer_id": 1, "name": "Alice"}
    )
    row2 = SimpleNamespace(
        _mapping={"customer_id": 2, "name": "Bob"}
    )
    row3 = SimpleNamespace(
        _mapping={"customer_id": 3, "name": "Carol"}
    )

    result.fetchmany.side_effect = [
        [row1, row2],
        [row3],
        []
    ]

    batches = list(
        extract_table(connection, "customers", chunk_size=2)
    )

    assert len(batches) == 2
    assert len(batches[0]) == 2
    assert len(batches[1]) == 1
    assert batches[0][0]["name"] == "Alice"
    assert batches[1][0]["name"] == "Carol"

    result.close.assert_called_once()


def test_extract_uses_incremental_watermark():
    connection = MagicMock()
    result = connection.execution_options.return_value.execute.return_value
    result.fetchmany.return_value = []

    list(
        extract_table(
            connection,
            "orders",
            last_updated_at="2026-12-01 00:00:00"
        )
    )

    execute_call = connection.execution_options.return_value.execute.call_args
    statement = str(execute_call.args[0])
    parameters = execute_call.args[1]

    assert "last_updated_at" in statement
    assert "NOW()" in statement
    assert parameters["last_updated_at"] == "2026-12-01 00:00:00"

    result.close.assert_called_once()


def test_load_rejects_unsupported_table():
    engine = MagicMock()

    with pytest.raises(ValueError, match="Unsupported staging table"):
        load_batch(engine, "unknown_table", [{"id": 1}])


def test_load_handles_empty_batch():
    engine = MagicMock()

    result = load_batch(engine, "customers", [])

    assert result == 0
    engine.begin.assert_not_called()
def test_extract_closes_result_when_fetch_fails():
    connection = MagicMock()
    result = connection.execution_options.return_value.execute.return_value

    result.fetchmany.side_effect = RuntimeError("Database read failed")

    with pytest.raises(RuntimeError, match="Database read failed"):
        list(extract_table(connection, "customers"))

    result.close.assert_called_once()

def test_load_ignores_unknown_columns():
    engine = MagicMock()

    table = MagicMock()
    table.columns.keys.return_value = ["customer_id", "name"]
    table.columns.__iter__.return_value = iter([
        SimpleNamespace(name="customer_id"),
        SimpleNamespace(name="name")
    ])
    table.c.__getitem__.return_value = MagicMock()

    statement = MagicMock()

    with patch("src.load.Table", return_value=table):
        with patch("src.load.insert", return_value=statement) as mock_insert:
            rows = [
                {
                    "customer_id": 1,
                    "name": "Alice",
                    "unexpected_column": "ignore this"
                }
            ]

            result = load_batch(engine, "customers", rows)

    assert result == 1
    mock_insert.assert_called_once_with(table)
    statement.values.assert_called_once_with([
        {"customer_id": 1, "name": "Alice"}
    ])