import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_version():
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json()["version"] == "v2.0.0"


@pytest.mark.parametrize("hours", [4, 168])
def test_zone_forecast(hours):
    response = client.get(
        f"/forecast?level=zone&horizon_hours={hours}"
    )
    assert response.status_code == 200

    result = response.json()
    assert result["level"] == "zone"
    assert result["horizon_hours"] == hours
    assert result["data"]
    assert set(result["data"]) == set(result["mapping"])

    for values in result["data"].values():
        assert len(values) == hours
        assert all(value >= 0 for value in values)


@pytest.mark.parametrize("hours", [4, 168])
def test_district_aggregation(hours):
    zone = client.get(
        f"/forecast?level=zone&horizon_hours={hours}"
    ).json()

    district = client.get(
        f"/forecast?level=district&horizon_hours={hours}"
    ).json()

    mapping = zone["mapping"]

    assert district["level"] == "district"
    assert zone["forecast_start"] == district["forecast_start"]
    assert set(district["data"]) == set(mapping.values())

    for district_id, values in district["data"].items():
        assert len(values) == hours

        for hour in range(hours):
            expected = sum(
                zone["data"][zone_id][hour]
                for zone_id, mapped_id in mapping.items()
                if mapped_id == district_id
            )

            assert values[hour] == pytest.approx(expected)


@pytest.mark.parametrize("hours", [0, 169, -1])
def test_invalid_horizon(hours):
    response = client.get(
        f"/forecast?horizon_hours={hours}"
    )
    assert response.status_code == 422


def test_invalid_level():
    response = client.get("/forecast?level=invalid")
    assert response.status_code == 422