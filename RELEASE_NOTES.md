# FleetSense Phase 2 - Release Notes

## Version v2.0.0

## Features Proposed for Integration

- Data-driven seasonal-naive forecasting.
- Zone and district-level demand predictions.
- Configurable forecast horizons from 1 to 168 hours.
- Dynamic forecast start date.
- District aggregation consistency.
- Interactive FastAPI documentation.
- Health and version endpoints.

## Testing

- 20 automated tests passed locally.
- Four-hour and seven-day forecasts tested.
- District aggregation consistency verified.
- Invalid input handling verified.
- API pull request CI passed.

## Baseline Performance

| Metric | Value |
|---|---:|
| MAE | 2.6181 |
| RMSE | 3.2358 |

Evaluation period: November 2026.

## Deployment

https://fleetsense-phase-2-api.onrender.com

## Known Limitations

- Limited historical data.
- External demand factors are excluded.
- Prediction intervals remain pending.

## Pending Verification

- Final integration into main.
- Release tag CI confirmation.
- Live deployment and latency validation.
- Final model comparison.
