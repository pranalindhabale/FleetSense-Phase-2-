import duckdb
import pytest
from unittest.mock import Mock

from src.pipeline import run_pipeline


def create_data(tmp_path, distance):
    parquet = tmp_path / "trips.parquet"
    zones = tmp_path / "zones.csv"
    database = tmp_path / "test.duckdb"

    with duckdb.connect() as con:
        con.execute("""
            CREATE TABLE trips AS
            SELECT
                TIMESTAMP '2024-01-01 10:00:00'
                    AS tpep_pickup_datetime,
                TIMESTAMP '2024-01-01 10:30:00'
                    AS tpep_dropoff_datetime,
                ? AS trip_distance,
                1 AS PULocationID,
                2 AS DOLocationID
        """, [distance])

        con.execute(
            "COPY trips TO ? (FORMAT PARQUET)",
            [str(parquet)]
        )

    zones.write_text("LocationID\n1\n2\n")

    return str(parquet), str(zones), str(database)


# Test 1: Valid data allows feature engineering
def test_pipeline_runs_features(tmp_path):
    parquet, zones, database = create_data(tmp_path, 5.0)
    feature_function = Mock()

    run_pipeline(
        parquet, zones, feature_function, database
    )

    feature_function.assert_called_once_with(database)


# Test 2: Invalid data stops the pipeline
def test_pipeline_stops_on_invalid_data(tmp_path):
    parquet, zones, database = create_data(tmp_path, -5.0)
    feature_function = Mock()

    with pytest.raises(ValueError, match="Validation failed"):
        run_pipeline(
            parquet, zones, feature_function, database
        )

    feature_function.assert_not_called()


# Tests 3-6: Remaining validation rules
@pytest.mark.parametrize("change,reason", [
    (
        "tpep_pickup_datetime = NULL",
        "Missing required values"
    ),
    (
        "tpep_dropoff_datetime = tpep_pickup_datetime",
        "Invalid trip duration"
    ),
    (
        "PULocationID = 999",
        "Invalid pickup zone"
    ),
    (
        "DOLocationID = 999",
        "Invalid dropoff zone"
    ),
])
def test_remaining_rules(tmp_path, change, reason):
    parquet, zones, database = create_data(tmp_path, 5.0)

    with duckdb.connect() as con:
        con.execute(
            "CREATE TABLE trips AS SELECT * FROM read_parquet(?)",
            [parquet]
        )

        con.execute(f"UPDATE trips SET {change}")

        con.execute(
            "COPY trips TO ? (FORMAT PARQUET)",
            [parquet]
        )

    feature_function = Mock()

    with pytest.raises(ValueError, match="Validation failed"):
        run_pipeline(
            parquet, zones, feature_function, database
        )

    feature_function.assert_not_called()

    with duckdb.connect(database) as con:
        result = con.execute(
            "SELECT reason FROM quarantine"
        ).fetchone()[0]

    assert result == reason


# Test 7: Verify row-count logging
def test_row_count_logging(tmp_path, caplog):
    parquet, zones, database = create_data(tmp_path, 5.0)

    with caplog.at_level("INFO"):
        run_pipeline(
            parquet, zones, Mock(), database
        )

    assert "Input rows: 1" in caplog.text
    assert "Accepted rows: 1" in caplog.text
    assert "Rejected rows: 0" in caplog.text
