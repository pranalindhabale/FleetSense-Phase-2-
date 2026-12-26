
# FleetSense Phase 2 - Metric Definitions

**Prepared by:** Devamshu Paruchuri
**Project:** FleetSense Phase 2
**Date:** 26 December 2026

## 1. Objective

Define standardized evaluation metrics for comparing
forecasting models against the seasonal-naive baseline.

## 2. Mean Absolute Error (MAE)

MAE measures the average absolute difference between
actual demand and predicted demand.

Formula:

MAE = sum(abs(actual - predicted)) / N

Interpretation:

- Lower MAE indicates better forecasting accuracy.
- MAE is expressed in the same units as demand.
- Zero indicates perfect predictions.

## 3. Root Mean Squared Error (RMSE)

RMSE measures prediction error while assigning
greater importance to large forecasting errors.

Formula:

RMSE = sqrt(sum((actual - predicted)^2) / N)

Interpretation:

- Lower RMSE indicates better performance.
- RMSE is sensitive to large prediction errors.

## 4. Seasonal-Naive Baseline

The seasonal-naive model predicts future demand
using observations from a previous seasonal period.

Seasonal period: 168 hours (7 days).

The baseline provides a reference for evaluating
candidate forecasting models.

## 5. Baseline Improvement

Formula:

Improvement (%) =
((Baseline Error - Model Error) / Baseline Error) * 100

| Result | Interpretation |
|---|---|
| Positive | Model outperforms baseline |
| Zero | Model matches baseline |
| Negative | Model underperforms baseline |

Percentage improvement is undefined when the
baseline error is zero.

## 6. Evaluation Levels

| Level | Description |
|---|---|
| Overall | Performance across all evaluated observations |
| Zone Group | Performance across defined zone groups |
| Hour Band | Performance across time segments |
| District | Performance across district-level forecasts |

## 7. Hour Band Definitions

| Hour Band | Time Range |
|---|---|
| Night | 00:00 - 05:59 |
| Morning | 06:00 - 11:59 |
| Afternoon | 12:00 - 17:59 |
| Evening | 18:00 - 23:59 |

## 8. Losing Segment Identification

A losing segment occurs when a candidate model
produces a higher error than the seasonal-naive
baseline for the same evaluation segment and metric.

Model Error > Baseline Error

These segments should be documented and investigated
before selecting a model for deployment.

## 9. Rolling-Origin Backtesting

Rolling-origin backtesting evaluates forecasting
models across multiple chronological data splits.

Training data must precede evaluation data to
prevent future information leakage.

## 10. Evaluation Consistency

All model comparisons must use:

- Identical evaluation periods
- Identical actual demand observations
- Consistent forecasting horizons
- Consistent metric definitions
- Consistent segment definitions

## 11. Model Selection Guidelines

- Prefer models with lower forecasting errors.
- Investigate segments that underperform the baseline.
- Consider consistency across evaluation folds.
- Retain the baseline when candidate models fail
  to demonstrate sufficient improvement.

## 12. Implementation Status

MAE, RMSE, zone group analysis, hour band analysis
and losing segment identification were developed
in the model evaluation feature branch.

Actual comparative results require corresponding
model predictions and evaluation data.

## 13. Conclusion

Standardized metric definitions ensure consistent,
transparent and reproducible model comparisons
throughout FleetSense Phase 2.
