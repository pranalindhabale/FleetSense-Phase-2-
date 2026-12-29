# FleetSense Phase 2 - Model Card

## 1. Intended Use

The forecasting service predicts hourly demand at zone
and district levels for Saffron Lane Kitchens, according
to the available PRD summary.

The forecasts support delivery planning, staffing and
resource allocation for horizons of up to 168 hours.

## 2. Model Information

- Model: Seasonal Naive
- Seasonal lag: 168 hours
- Forecast horizon: 1 to 168 hours
- Supported levels: Zone and District
- Serving framework: FastAPI

The model uses demand from the corresponding hour
of the previous week.

## 3. Training and Evaluation Data

- Source: docs/zone_hourly_demand.parquet
- Historical period: 1-28 November 2026
- Total records: 4,032
- Zones: 6
- Districts: 3
- Records per zone: 672
- Missing values: 0
- Duplicate zone-hour records: 0

The source and relationship to the proposed 2024 NYC
TLC dataset require confirmation before release.

## 4. Validation Method

Three chronological weekly validation folds were used
to evaluate the seasonal-naive baseline.

Evaluation metrics include Mean Absolute Error (MAE)
and Root Mean Squared Error (RMSE).

## 5. Overall Performance

| Metric | Value |
|---|---:|
| MAE | 2.6181 |
| RMSE | 3.2358 |

## 6. Metrics by Hour Band

| Hour Band | MAE | RMSE |
|---|---:|---:|
| Night (00-05) | 2.5397 | 3.1802 |
| Morning (06-11) | 2.7288 | 3.3323 |
| Afternoon (12-17) | 2.6071 | 3.1900 |
| Evening (18-23) | 2.5966 | 3.2385 |

## 7. Metrics by Zone

| Zone | MAE | RMSE |
|---|---:|---:|
| Zone 1 | 2.6647 | 3.3408 | 
| Zone 2 | 2.6567 | 3.2505 |
| Zone 3 | 2.6091 | 3.2186 |
| Zone 4 | 2.6270 | 3.2660 |
| Zone 5 | 2.6052 | 3.1795 |
| Zone 6 | 2.5456 | 3.1563 |

## 8. Key Findings

- Morning hours recorded the highest forecast error.
- Night hours recorded the lowest forecast error.
- Zone 1 recorded the highest zone-level MAE.
- Zone 6 recorded the lowest zone-level MAE.

## 9. Known Weaknesses

- Historical data covers only four weeks.
- Sudden demand changes may reduce forecast accuracy.
- Weather, holidays and special events are excluded.
- Weekly forecasts depend on previous-week demand.
- Prediction intervals are currently unavailable
  in the reviewed API implementation.

## 10. Model Selection

Seasonal Naive is the current serving baseline.

Final comparative performance against LightGBM
and ARIMA requires verified training results
and MLflow experiment records.