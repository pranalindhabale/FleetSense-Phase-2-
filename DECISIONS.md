# FleetSense Phase 2 - Decisions Log

## 1. Forecasting Approach

- Current API model: Seasonal Naive
- Seasonal lag: 168 hours
- Forecast horizon: 1-168 hours
- Random seed: 42

The seasonal-naive model provides a reproducible
baseline for weekly demand forecasting.

## 2. Dataset

- Source: docs/zone_hourly_demand.parquet
- Historical period: 1-28 November 2026
- Total observations: 4,032
- Zones: 6
- Districts: 3

The previous January 2024 NYC TLC dataset reference
requires reconciliation with the current dataset.

## 3. Validation Strategy

- Three rolling-origin validation folds.
- Seven-day validation window per fold.
- Chronological ordering to prevent data leakage.
- MAE and RMSE evaluation metrics.

## 4. Baseline Performance

| Metric | Value |
|---|---:|
| Overall MAE | 2.6181 |
| Overall RMSE | 3.2358 |

## 5. Model Comparison

- Seasonal Naive
- LightGBM
- ARIMA (1,0,1)

Final comparative results and MLflow run IDs
require confirmation from the training team.

## 6. API Design

- FastAPI prediction service.
- Zone and district-level forecasts.
- Dynamic forecast start timestamp.
- Forecast horizon validation.
- District forecasts calculated from zone forecasts.

## 7. Testing Decisions

- Automated testing using Pytest.
- GitHub Actions for continuous integration.
- District aggregation verification for
  4-hour and 168-hour forecasts.

## 8. Pending Decisions

- Production dataset confirmation.
- Final model selection.
- MLflow experiment verification.
- Prediction interval implementation.
- Release tag and deployment verification.
