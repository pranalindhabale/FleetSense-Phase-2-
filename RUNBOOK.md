
# Operations Runbook — FleetSense Phase 2 Prediction Service

## 1. Service Overview
- **Service:** FastAPI demand forecasting API (`v2.0.0`)
- **Repository:** `pranalindhabale/FleetSense-Phase-2-`
- **Endpoints:**
  - `GET /docs` — Interactive OpenAPI documentation
  - `GET /version` — Returns current release tag (`v2.0.0`)
  - `POST /predict` — Returns 7-day hourly demand forecast for requested zones (target latency: < 300 ms at p95)

## 2. Running Locally
```bash
git clone [https://github.com/pranalindhabale/FleetSense-Phase-2-.git](https://github.com/pranalindhabale/FleetSense-Phase-2-.git)
cd FleetSense-Phase-2-
pip install -r requirements.txt
uvicorn app.main:app (https://fleetsense-api.onrender.com/docs)
