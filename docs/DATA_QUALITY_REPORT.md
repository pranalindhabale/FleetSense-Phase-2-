
# FleetSense Phase 2 - Data Quality Report

**Prepared by:** Devamshu Paruchuri
**Project:** FleetSense Phase 2
**Date:** 26 December 2026

## 1. Objective

Ensure that the input data used for demand forecasting
is consistent, reliable and suitable for model training
and evaluation.

## 2. Data Sources

- NYC TLC Yellow Taxi Trip Records
- Historical data from 2024
- Zone-level hourly demand data
- District mapping data

## 3. Dataset Structure

The hourly demand dataset contains the following fields:

| Field | Description |
|---|---|
| pickup_hour | Hourly pickup timestamp |
| zone_id | Taxi zone identifier |
| demand | Number of trips |

## 4. Data Quality Validation

The validation framework addresses the following checks:

- Missing or invalid values
- Invalid pickup and drop-off timestamps
- Negative or invalid trip distances
- Invalid zone identifiers
- District mapping consistency
- Duplicate records
- Invalid demand values

## 5. Quarantine Strategy

Invalid records should be separated from valid records
and documented with appropriate rejection reasons.

Only validated records should be used for downstream
aggregation and forecasting.

## 6. District Mapping

Each zone must map to exactly one district.

Unmapped zones must be identified and excluded or
quarantined before district-level aggregation.

District-level demand must equal the sum of demand
from its corresponding zones.

## 7. Testing

Data quality and pipeline validation tests were
developed during Phase 2.

The tests cover validation behaviour and pipeline
handling of invalid input records.

Local tests passed during development.

## 8. Validation Status

| Component | Status |
|---|---|
| Validation framework | Developed |
| Pipeline testing | Locally tested |
| District mapping | Dataset available |
| Full dataset rejection counts | Pending confirmation |
| Final data quality certification | Pending |

## 9. Individual Contribution

- Developed data quality validation components.
- Contributed to pipeline validation testing.
- Tested invalid input handling.
- Documented data quality requirements.
- Submitted implementation through GitHub.

## 10. References

- Phase 2 PRD Summary
- District mapping dataset
- Zone hourly demand dataset
- Data quality validation feature branch
- Pull Request #7

## 11. Conclusion

The validation framework supports reliable forecasting
by identifying invalid input records and maintaining
data consistency.

Final dataset-level validation statistics must be
confirmed before production certification.
