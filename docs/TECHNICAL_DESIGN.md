
# FleetSense Phase 2 - Technical Design

**Prepared by:** Devamshu Paruchuri
**Project:** FleetSense Phase 2
**Date:** 26 December 2026

## 1. Project Overview

FleetSense Phase 2 is a demand forecasting system
designed to predict hourly taxi demand at zone
and district levels.

The target forecasting horizon is 168 hours (7 days).

## 2. System Objectives

- Process historical taxi trip records.
- Maintain data quality and consistency.
- Generate hourly demand forecasts.
- Compare forecasting models against a baseline.
- Identify underperforming model segments.
- Support operational decision-making.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing |
| NumPy | Numerical calculations |
| DuckDB | Data querying and processing |
| LightGBM | Candidate forecasting model |
| Statsmodels | Statistical forecasting |
| MLflow | Experiment tracking |
| Pytest | Automated testing |
| Docker | Containerization |
| GitHub | Version control |

## 4. Proposed System Architecture

    Historical Taxi Data
            |
    Data Quality Validation
            |
    Hourly Demand Aggregation
            |
    Zone-to-District Mapping
            |
    Feature Engineering
            |
    Forecasting Models
            |
    Model Error Evaluation
            |
    Forecasting Application

## 5. Data Processing Layer

Historical taxi records are processed to generate
hourly demand observations.

Invalid records should be identified and excluded
or quarantined before aggregation.

Each taxi zone must map to exactly one district.

## 6. Forecasting Layer

The forecasting design considers:

- Seasonal-naive baseline
- LightGBM
- Statistical forecasting models

Seasonal-naive uses historical seasonal observations
as a reference for model performance.

Rolling-origin backtesting is used to assess
forecasting performance across multiple folds.

## 7. Model Evaluation Layer

Forecasting performance is measured using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

Evaluation is performed at the following levels:

- Overall model performance
- Zone group performance
- Hour band performance

Segments where candidate models perform worse
than the seasonal-naive baseline are identified
for further investigation.

## 8. Hour Band Definitions

| Hour Band | Time Range |
|---|---|
| Night | 00:00 - 05:59 |
| Morning | 06:00 - 11:59 |
| Afternoon | 12:00 - 17:59 |
| Evening | 18:00 - 23:59 |

## 9. Application Layer

The application is intended to present forecasting
results and support demand analysis.

The design supports zone-level and district-level
forecast exploration.

## 10. Testing Strategy

- Unit testing
- Data validation testing
- Pipeline testing
- Model evaluation testing
- Integration testing

## 11. Deployment Strategy

Docker provides a reproducible application
environment.

GitHub supports source code management,
collaboration and release tracking.

## 12. Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Invalid input records | Validation and quarantine |
| Missing district mappings | Mapping consistency checks |
| Model underperformance | Seasonal-naive comparison |
| Inconsistent forecasts | Rolling-origin evaluation |
| Integration failures | Automated testing |

## 13. Implementation Status

The repository contains baseline forecasting code,
data files, application code and deployment
configuration.

Additional evaluation components were developed
on a separate feature branch.

Full model integration, segment-level results
and production readiness require confirmation.

## 14. Conclusion

The technical design establishes a modular
forecasting architecture with data validation,
model comparison and reproducible testing.

The architecture supports future improvements
without requiring major changes to existing
components.
