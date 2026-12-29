# FleetSense Phase 2 - Operations Runbook

## 1. Service Overview

- Service: FleetSense Demand Forecasting API
- API Version: v2.0.0
- Framework: FastAPI
- Forecasting Model: Seasonal Naive (168 hours)
- Forecast Levels: Zone and District

## 2. Installation

```bash
git clone https://github.com/pranalindhabale/FleetSense-Phase-2-.git
cd FleetSense-Phase-2-
python -m pip install -r requirements.txt
```

## 3. Start the Application

```bash
python -m uvicorn app.main:app --reload
```

Local URL: http://127.0.0.1:8000

Swagger documentation: http://127.0.0.1:8000/docs

## 4. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Service health |
| GET | /version | Version and uptime |
| GET | /forecast | Demand forecasts |
| GET | /docs | Interactive API documentation |

## 5. Forecast Examples

### Zone-level forecast

GET /forecast?level=zone&horizon_hours=168

### District-level forecast

GET /forecast?level=district&horizon_hours=168

### Four-hour forecast

GET /forecast?level=zone&horizon_hours=4

## 6. Input Validation

- Supported levels: zone and district.
- Minimum forecast horizon: 1 hour.
- Maximum forecast horizon: 168 hours.
- Invalid parameters return HTTP 422.

## 7. Required Data Files

- docs/zone_hourly_demand.parquet
- docs/district_mapping.csv

Both files must be available during application startup.

## 8. Automated Testing

```bash
python -m pytest -v
```

The local test suite includes model evaluation,
client account exclusion, API validation and
district aggregation consistency tests.

## 9. Troubleshooting

| Issue | Resolution |
|---|---|
| Missing dependencies | Reinstall requirements.txt |
| Missing Parquet file | Verify the docs directory |
| Zone mapping mismatch | Validate district_mapping.csv |
| HTTP 422 | Check forecast parameters |
| Port already occupied | Start Uvicorn on another port |

## 10. Deployment

Documented Render deployment:

https://fleetsense-phase-2-api.onrender.com

Verify the health, version and forecast endpoints
after deployment.

## 11. Rollback Procedure

- Identify the previous stable commit.
- Restore the previously validated deployment.
- Restart the prediction service.
- Verify health and forecast endpoints.
- Run the automated test suite.

## 12. Monitoring

Monitor API availability, response latency,
forecast consistency and unexpected errors.