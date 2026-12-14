-- FleetSense Phase 2
-- Raw trip data-quality validation

CREATE OR REPLACE TABLE validated_trips AS
SELECT
    t.*,
    CASE
        WHEN tpep_pickup_datetime IS NULL
          OR tpep_dropoff_datetime IS NULL
          OR trip_distance IS NULL
          OR PULocationID IS NULL
          OR DOLocationID IS NULL
        THEN 'Missing required values'

        WHEN tpep_pickup_datetime >= tpep_dropoff_datetime
        THEN 'Invalid trip duration'

        WHEN trip_distance <= 0
        THEN 'Invalid trip distance'

        WHEN NOT EXISTS (
            SELECT 1 FROM zones z
            WHERE z.LocationID = t.PULocationID
        )
        THEN 'Invalid pickup zone'

        WHEN NOT EXISTS (
            SELECT 1 FROM zones z
            WHERE z.LocationID = t.DOLocationID
        )
        THEN 'Invalid dropoff zone'

        ELSE NULL
    END AS reason
FROM raw_trips t;

-- Store rejected records
CREATE OR REPLACE TABLE quarantine AS
SELECT *
FROM validated_trips
WHERE reason IS NOT NULL;

-- Store valid records
CREATE OR REPLACE TABLE clean_trips AS
SELECT * EXCLUDE (reason)
FROM validated_trips
WHERE reason IS NULL;

-- Validation row counts
SELECT
    (SELECT COUNT(*) FROM raw_trips) AS input_rows,
    (SELECT COUNT(*) FROM clean_trips) AS accepted_rows,
    (SELECT COUNT(*) FROM quarantine) AS rejected_rows;
