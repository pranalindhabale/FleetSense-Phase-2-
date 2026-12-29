# FleetSense Phase 2 - Model Evaluation Report

**Prepared by:** Devamshu Paruchuri
**Updated:** 29 December 2026

## 1. Objective

Evaluate hourly demand forecasting accuracy using
rolling-origin backtesting and identify segments
with higher prediction errors.

## 2. Evaluation Dataset

- Historical period: 1-28 November 2026
- Total records: 4,032
- Zones: 6
- Districts: 3
- Validation folds: 3

## 3. Evaluation Metrics

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

## 4. Seasonal-Naive Baseline Results

| Fold | MAE | RMSE |
|---|---:|---:|
| 1 | 2.6101 | 3.2372 |
| 2 | 2.6349 | 3.2654 |
| 3 | 2.6091 | 3.2047 |
| Average | 2.6180 | 3.2358 |

## 5. Hour Band Performance

| Hour Band | MAE | RMSE |
|---|---:|---:|
| Night | 2.5397 | 3.1802 |
| Morning | 2.7288 | 3.3323 |
| Afternoon | 2.6071 | 3.1900 |
| Evening | 2.5966 | 3.2385 |

## 6. Zone-Level Performance

| Zone | MAE | RMSE |
|---|---:|---:|
| Zone 1 | 2.6647 | 3.3408 |
| Zone 2 | 2.6567 | 3.2505 |
| Zone 3 | 2.6091 | 3.2186 |
| Zone 4 | 2.6270 | 3.2660 |
| Zone 5 | 2.6052 | 3.1795 |
| Zone 6 | 2.5456 | 3.1563 |

## 7. Key Findings

- Morning hours recorded the highest MAE.
- Night hours recorded the lowest MAE.
- Zone 1 recorded the highest prediction error.
- Zone 6 recorded the lowest prediction error.

## 8. Model Comparison

| Model | Status |
|---|---|
| Seasonal Naive | Evaluated |
| LightGBM | Verified results pending |
| ARIMA | Verified results pending |

## 9. Conclusion

The seasonal-naive baseline provides a reference
for evaluating alternative forecasting models.
Morning demand and Zone 1 require particular
attention during future model improvements.
