
import time
from pathlib import Path
from typing import Literal

import pandas as pd
from fastapi import FastAPI, Query

app = FastAPI(
    title="FleetSense Phase 2 API",
    version="v2.0.0"
)

START_TIME = time.time()
BASE_DIR = Path(__file__).resolve().parents[1]
HORIZON = 168

# Load historical demand and district mapping
demand = pd.read_parquet(
    BASE_DIR / "docs/zone_hourly_demand.parquet"
)

mapping = pd.read_csv(
    BASE_DIR / "docs/district_mapping.csv"
)

demand["pickup_hour"] = pd.to_datetime(
    demand["pickup_hour"]
)

# Zone-to-district mapping
ZONE_TO_DISTRICT = {
    f"zone_{row.zone_id}": str(row.district_id)
    for row in mapping.itertuples()
}

# Generate seasonal-naive forecasts
ZONE_FORECASTS = {}

for zone, group in demand.groupby("zone_id"):
    recent = group.sort_values(
        "pickup_hour"
    ).tail(HORIZON)

    if len(recent) != HORIZON:
        raise ValueError(
            f"Insufficient history for zone {zone}"
        )

    ZONE_FORECASTS[f"zone_{zone}"] = (
        recent["demand"].astype(float).tolist()
    )

# Validate zone mapping
if set(ZONE_FORECASTS) != set(ZONE_TO_DISTRICT):
    raise ValueError("Zone mapping mismatch")

# Generate district-level forecasts
DISTRICT_FORECASTS = {}

for zone, district in ZONE_TO_DISTRICT.items():

    if district not in DISTRICT_FORECASTS:
        DISTRICT_FORECASTS[district] = [0.0] * HORIZON

    DISTRICT_FORECASTS[district] = [
        a + b
        for a, b in zip(
            DISTRICT_FORECASTS[district],
            ZONE_FORECASTS[zone]
        )
    ]

FORECAST_START = (
    demand["pickup_hour"].max()
    + pd.Timedelta(hours=1)
).isoformat()


# Health endpoint
@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "FleetSense Phase 2 API"
    }


# Version endpoint
@app.get("/version")
def get_version():
    return {
        "service": "fleetsense-fastapi",
        "version": "v2.0.0",
        "uptime_sec": round(
            time.time() - START_TIME, 2
        )
    }


# Forecast endpoint
@app.get("/forecast")
def get_forecast(
    level: Literal["zone", "district"] = "zone",
    horizon_hours: int = Query(168, ge=1, le=168)
):

    forecasts = (
        DISTRICT_FORECASTS
        if level == "district"
        else ZONE_FORECASTS
    )

    response = {
        "level": level,
        "model": "seasonal_naive_168h",
        "forecast_start": FORECAST_START,
        "horizon_hours": horizon_hours,
        "data": {
            key: values[:horizon_hours]
            for key, values in forecasts.items()
        }
    }

    if level == "zone":
        response["mapping"] = ZONE_TO_DISTRICT

    return response
