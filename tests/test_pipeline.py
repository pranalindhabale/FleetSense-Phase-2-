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


def test_pipeline_runs_features(tmp_path):
    parquet, zones, database = create_data(tmp_path, 5.0)
    feature_function = Mock()

    run_pipeline(
        parquet, zones, feature_function, database
    )

    feature_function.assert_called_once_with(database)


def test_pipeline_stops_on_invalid_data(tmp_path):
    parquet, zones, database = create_data(tmp_path, -5.0)
    feature_function = Mock()

    with pytest.raises(ValueError, match="Validation failed"):
        run_pipeline(
            parquet, zones, feature_function, database
        )

    feature_function.assert_not_called()
