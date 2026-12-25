
# Model Card — FleetSense Phase 2

## Intended Use
This model forecasts hourly net bike-dock demand (pickups minus returns per hour) across zones for the Riverside Pedal Network. It is designed to support short-term dock rebalancing, shift staffing, and operational planning via a live FastAPI prediction service.

## Training Data
- **Source:** `docs/zone_hourly_demand.parquet`
- **Structure:** 4,032 rows across 3 columns (`pickup_hour`, `zone_id`, `demand`).
- **Aggregation & Rule:** Aggregated hourly net demand following the client rule (`pickups - returns` per hour per zone).
- **Validation Split:** 3 rolling-origin folds with chronological ordering to prevent data leakage.

## Metrics by Segment
Models evaluated across 3 rolling-origin folds using **MAE** and **RMSE**:

| Model Family | Features / Configuration | Validation Setup | Status |
|---|---|---|---|
| **Seasonal-Naive (Baseline)** | Previous horizon values | 3 rolling-origin folds | Baseline benchmark |
| **LightGBM (`LGBMRegressor`)** | `hour`, `dayofweek`, `lag_1`, `lag_24` | 3 rolling-origin folds | Logged in MLflow |
| **statsmodels ARIMA** | `order=(1, 0, 1)` | 3 rolling-origin folds | Logged in MLflow |

*(Note: Replace or append exact fold-by-fold MAE/RMSE numbers from your Colab `results_df` output table as needed.)*

## Known Weaknesses
- **Limited History:** With a compact historical window, long-horizon weekly seasonality (`lag_168`) and full SARIMA seasonal differencing may underfit or fail to converge on small folds.
- **Exogenous Shocks:** The current model does not incorporate live weather, public holidays, or special city events, which can cause sudden demand spikes or drops.
- **Zone-Level Sparsity:** Low-volume zones can show higher relative error percentages compared to aggregated system-wide hourly demand.
