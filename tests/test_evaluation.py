
import pandas as pd
import pytest

from src.evaluation import evaluate_models, get_hour_band


def sample_data():
    return pd.DataFrame({
        "fold": [1, 2, 3, 3],
        "timestamp": [
            "2024-10-01 08:00:00",
            "2024-11-01 14:00:00",
            "2024-12-01 20:00:00",
            "2024-12-02 02:00:00",
        ],
        "zone_id": [1, 2, 1, 2],
        "zone_group": [
            "Manhattan",
            "Brooklyn",
            "Manhattan",
            "Brooklyn",
        ],
        "actual": [100, 100, 100, 100],
        "seasonal_naive": [90, 90, 90, 90],
        "lightgbm": [95, 80, 95, 80],
        "statsmodels": [85, 95, 85, 95],
    })


def test_hour_bands():
    assert get_hour_band(2) == "Night (00-06)"
    assert get_hour_band(8) == "Morning (06-12)"
    assert get_hour_band(14) == "Afternoon (12-18)"
    assert get_hour_band(20) == "Evening (18-24)"


def test_invalid_hour():
    with pytest.raises(ValueError):
        get_hour_band(24)


def test_overall_errors():
    report, _ = evaluate_models(sample_data())

    overall = report[
        report["category"] == "overall"
    ].set_index("model")

    assert overall.loc["seasonal_naive", "mae"] == 10
    assert overall.loc["lightgbm", "mae"] == 12.5
    assert overall.loc["statsmodels", "mae"] == 10
    assert overall.loc["lightgbm", "rmse"] == pytest.approx(
        14.5773797
    )


def test_zone_group_errors():
    report, _ = evaluate_models(sample_data())

    zones = report[
        report["category"] == "zone_group"
    ]

    assert set(zones["segment"]) == {
        "Manhattan", "Brooklyn"
    }

    assert len(zones) == 6


def test_hour_band_errors():
    report, _ = evaluate_models(sample_data())

    bands = report[
        report["category"] == "hour_band"
    ]

    assert bands["segment"].nunique() == 4
    assert len(bands) == 12


def test_losing_segments():
    _, losing = evaluate_models(sample_data())

    zones = losing[
        losing["category"] == "zone_group"
    ]

    assert set(zip(zones["model"], zones["segment"])) == {
        ("lightgbm", "Brooklyn"),
        ("statsmodels", "Manhattan"),
    }


def test_missing_columns():
    data = sample_data().drop(columns=["actual"])

    with pytest.raises(ValueError):
        evaluate_models(data)


def test_duplicate_records():
    data = sample_data()
    data = pd.concat([data, data.iloc[[0]]])

    with pytest.raises(ValueError):
        evaluate_models(data)


def test_missing_values():
    data = sample_data()
    data.loc[0, "actual"] = None

    with pytest.raises(ValueError):
        evaluate_models(data)
