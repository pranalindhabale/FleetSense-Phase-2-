import time
from fastapi import FastAPI
from fastapi import FastAPI

app = FastAPI(title="FleetSense Phase 2 API", version="v2.0.0")


@app.get("/")
def root():
    return {"status": "ok", "service": "FleetSense Phase 2 API"}


@app.get("/version")
def get_version():
    return {"version": "v2.0.0", "service": "FleetSense Phase 2 API"}
@app.get("/version")
def get_version():
    return {"version": "v2.0.0", "service": "FleetSense Phase 2 API"}

app = FastAPI(title="FleetSense Phase 2 API", version="2.0.0")
START_TIME = time.time()

# Fixed zone-to-district mapping (client rule)
ZONE_TO_DISTRICT = {
    "zone_1": "district_a",
    "zone_2": "district_a",
    "zone_3": "district_b",
}

# 7-day (168 hr) cached forecast placeholder
ZONE_FORECASTS = {z: [10.0] * 168 for z in ZONE_TO_DISTRICT}
DISTRICT_FORECASTS = {
    "district_a": [20.0] * 168,
    "district_b": [10.0] * 168,
}

@app.get("/version")
def get_version():
    return {
        "service": "fleetsense-fastapi",
        "version": "v2.0.0",
        "uptime_sec": round(time.time() - START_TIME, 2),
    }

@app.get("/forecast")
def get_forecast(level: str = "zone", horizon_hours: int = 168):
    h = max(1, min(horizon_hours, 168))
    if level == "district":
        return {"level": "district", "horizon_hours": h, "data": {k: v[:h] for k, v in DISTRICT_FORECASTS.items()}}
    return {
        "level": "zone",
        "mapping": ZONE_TO_DISTRICT,
        "horizon_hours": h,
        "data": {k: v[:h] for k, v in ZONE_FORECASTS.items()},
    }

@app.get("/version")
def get_version():
    return {"version": "v2.0.0", "service": "FleetSense Phase 2 API"}
