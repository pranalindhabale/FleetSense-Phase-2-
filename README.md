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

## Repository Structure

```text
├── src/
│   └── exclusion.py          # Filters pre-booked company accounts & generates zone-month share report
├── tests/
│   └── test_exclusion.py     # Unit tests verifying zero company IDs remain & share accuracy
└── README.md
