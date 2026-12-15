
# FleetSense Phase 2 - Model Evaluation Report

**Prepared by:** Devamshu Paruchuri
**Week:** 3
**Status:** Implementation tested; actual results pending

## 1. Objective

Evaluate forecasting models against the seasonal-naive
baseline using rolling-origin backtesting predictions.

## 2. Models

- Seasonal-naive baseline
- LightGBM
- Statsmodels

## 3. Evaluation Metrics

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

## 4. Evaluation Segments

- Overall performance
- Zone group performance
- Hour band performance

## 5. Hour Bands

- Night: 00:00-05:59
- Morning: 06:00-11:59
- Afternoon: 12:00-17:59
- Evening: 18:00-23:59

## 6. Evaluation Results

Pending actual model predictions from the training team.

## 7. Losing Segments

Segments where model errors exceed seasonal-naive
errors will be identified and reported here.

## 8. Testing

All nine evaluation unit tests passed.
Existing project tests also passed locally.

## 9. Individual Contribution

- Developed the model evaluation script.
- Implemented MAE and RMSE calculations.
- Implemented zone group and hour band comparisons.
- Implemented automatic losing segment identification.
- Developed and executed nine unit tests.
