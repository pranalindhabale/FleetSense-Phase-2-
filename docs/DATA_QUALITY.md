# FleetSense Phase 2 – Data Quality Validation

## Objective

Ensure that taxi trip data meets quality standards before feature engineering and forecasting.

## Validation Rules

1. Required fields must not contain null values.
2. Pickup time must be earlier than drop-off time.
3. Trip distance must be greater than zero.
4. Pickup zone IDs must exist in the zone lookup table.
5. Drop-off zone IDs must exist in the zone lookup table.

## Quarantine Mechanism

Invalid records are stored in a separate DuckDB quarantine table along with their rejection reasons. Valid records are stored in the clean_trips table.

## Pipeline Integration

The pipeline wrapper executes data-quality validation before invoking feature engineering. If validation fails, an exception is raised and feature engineering is prevented from running.

The current implementation follows a strict zero-invalid-record policy.

## Logging

The validation module records:

- Total input rows
- Accepted rows
- Rejected rows
- Validation success or failure

## Testing

Ten automated data-quality and pipeline tests cover validation rules, quarantine reasons, pipeline execution control and row-count logging.

All tests passed during local execution, as reported by the developer.

Run the tests using:

`python -m pytest -v`

## Files Implemented

- src/data_quality.sql
- src/data_quality.py
- src/pipeline.py
- tests/test_data_quality.py
- tests/test_pipeline.py

## Pending Integration

The actual feature engineering function must be connected to the pipeline wrapper and configured to consume the clean_trips table.

## Individual Contribution

**Developer:** Devamshu

**Phase:** Phase 2 – Week 2

**Task:** Data-quality checks and quarantine

**Tools:** Python, DuckDB, Pandas, Pytest and GitHub.
