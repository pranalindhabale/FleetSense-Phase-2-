import duckdb
import pandas as pd
import pytest

from src.data_quality import validate_data


def create_test_data(tmp_path, invalid=False):
    trips = pd.DataFrame({
        "tpep_pickup_datetime": pd.to_datetime([
            "2024-01-01 10:00:00"
        ]),
        "tpep_dropoff_datetime": pd.to_datetime([
            "2024-01-01 10:30:00"
        ]),
        "trip_distance": [-5.0 if invalid else 5.0],
        "PULocationID": [1],
        "DOLocationID": [2]
    })

    zones = pd.DataFrame({
        "LocationID": [1, 2]
    })

    parquet_path = tmp_path / "trips.parquet"
    zone_path = tmp_path / "zones.csv"
    db_path = tmp_path / "test.duckdb"

    con = duckdb.connect()
    con.register("trips", trips)
    con.execute(
        "COPY trips TO ? (FORMAT PARQUET)",
        [str(parquet_path)]
    )
    con.close()

    zones.to_csv(zone_path, index=False)

    return str(parquet_path), str(zone_path), str(db_path)


def test_valid_records(tmp_path):
    paths = create_test_data(tmp_path)

    result = validate_data(*paths)

    assert result["input_rows"] == 1
    assert result["accepted_rows"] == 1
    assert result["rejected_rows"] == 0


def test_invalid_records_stop_pipeline(tmp_path):
    paths = create_test_data(tmp_path, invalid=True)

    with pytest.raises(ValueError, match="Validation failed"):
        validate_data(*paths)


def test_quarantine_reason(tmp_path):
    paths = create_test_data(tmp_path, invalid=True)

    with pytest.raises(ValueError):
        validate_data(*paths)

    con = duckdb.connect(paths[2])

    reason = con.execute(
        "SELECT reason FROM quarantine"
    ).fetchone()[0]

    con.close()

    assert reason == "Invalid trip distance"
