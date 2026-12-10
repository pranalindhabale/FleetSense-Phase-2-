# FleetSense Phase 2 - PRD Summary

**Client:** Saffron Lane Kitchens
**Prepared by:** Devamshu Paruchuri
**Mentor:** Chandan Mishra
**Deadline:** 7 January 2027

## 1. Project Objective

Develop a demand forecasting system using historical NYC
TLC taxi trip records to predict hourly demand for the
next seven days (168 hours) at zone and district levels.

## 2. Dataset and Data Window

- Source: NYC TLC Yellow Taxi Trip Records.
- Proposed data window: January to December 2024.
- Data format: Monthly Parquet files.
- Key fields: Pickup timestamp, zone ID and trip counts.
- Reuse validated historical data from Phase 1.

## 3. Functional Requirements

- Build lag, rolling, calendar and public-holiday features.
- Establish a seasonal-naive forecasting baseline.
- Compare at least two model families.
- Perform rolling-origin backtesting with at least three folds.
- Report errors by zone group and hour band.
- Track experiments, parameters and metrics using MLflow.
- Develop a FastAPI prediction service with validation
  and OpenAPI documentation.
- Prepare a model card documenting training data,
  intended use, performance and limitations.

## 4. Client-Specific Business Question

How can Saffron Lane Kitchens use zone-level and
district-level hourly demand forecasts to improve
delivery planning and resource allocation?

### Client Requirements

- Group zones into delivery districts using a fixed
  mapping table.
- Store and serve forecasts at both zone and district levels.
- Ensure district forecasts are consistent with the
  sum of their corresponding zone forecasts.

## 5. Expected Outcome

A reliable forecasting platform that provides seven-day
hourly demand predictions, supports district-level
planning and delivers forecasts through an API.

## 6. Technology Stack

Python, DuckDB, Pandas, Scikit-learn, LightGBM,
MLflow, FastAPI, Docker and GitHub Actions.

Note: This summary is based on the available Team Workspace
requirements. The historical data window is provisional,
as the full Phase 2 PRD was unavailable.
