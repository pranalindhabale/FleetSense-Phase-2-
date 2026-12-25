# FleetSense-Phase-2-
# FleetSense Phase 2: Forecasting Models and Prediction Service

Hourly taxi demand forecasting system (7-day / 168-hour horizon per zone) built with DuckDB, LightGBM/scikit-learn, FastAPI, Prefect, and Streamlit.

## Team Roles & Ownership (PRD Section 8)

| Role | Owner | Owned Part | Shared Responsibility |
| :--- | :--- | :--- | :--- |
| **Data & Feature Engineering Lead** | Pranali | Client account exclusion filtering (zone-month report), DuckDB pipeline, lag/rolling features | Code reviews & 1-page PRD summary |
| **Modeling & Backtesting Lead** | Ampujam | Seasonal-naive baseline, 7-day hourly forecasting models, time-based split, MLflow tracking | Design document & model evaluation metrics |
| **API & Orchestration Lead** | Viren | FastAPI `/predict` & `/health` endpoints, Prefect workflow orchestration, schema validation | Integration testing & API contract docs |
| **DevOps, QA & Dashboard Lead** | Sakthi | Repo setup (`Makefile`, locked deps, GitHub Actions CI), Docker, Streamlit UI | Final presentation deck & end-to-end QA |

# Live Deployment

- **Service:** [FleetSense-Phase-2-api](https://fleetsense-phase-2-api.onrender.com) (Render — Docker, `singapore`)
- **API Docs (Swagger):** https://fleetsense-phase-2-api.onrender.com/docs
- **Version / Health Check:** https://fleetsense-phase-2-api.onrender.com/version
- **Forecast Endpoint:** https://fleetsense-phase-2-api.onrender.com/forecast?level=zone&horizon_hours=24

> Note: Free tier instance inactive asel tar pahilya request la cold start mule ~30–50 seconds lagu shaktat.
>

# Week 3: Model Comparison (3 Rolling-Origin Folds)
- **Baseline:** Seasonal-Naive
- **Model Family 1:** LightGBM (`LGBMRegressor` with hour, dayofweek, lag_1, lag_24)
- **Model Family 2:** statsmodels ARIMA (`order=(1,0,1)`)
- **Validation:** 3 rolling-origin folds evaluated on MAE and RMSE.

#

## Repository Structure

```text
├── src/
│   └── exclusion.py          # Filters pre-booked company accounts & generates zone-month share report
├── tests/
│   └── test_exclusion.py     # Unit tests verifying zero company IDs remain & share accuracy
└── README.md


#
