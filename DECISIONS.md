# Decisions Log — FleetSense Phase 2
- Best model: Seasonal Naive (168h)
- Reason: Baseline reference; team MLflow run sync pending
- MLflow Run ID: pending-team-sync
- Data version: yellow_tripdata_2024-01.parquet
- Seed: 42

## Week 3: Model Comparison (3 Rolling-Origin Folds)
- **Baseline:** Seasonal-Naive
- **Model Family 1:** LightGBM (`LGBMRegressor` with hour, dayofweek, lag_1, lag_24)
- **Model Family 2:** statsmodels ARIMA (`order=(1,0,1)`)
- **Validation:** 3 rolling-origin folds evaluated on MAE and RMSE.
