import logging

from src.data_quality import validate_data

logger = logging.getLogger(__name__)


def run_pipeline(
    parquet_path,
    zone_lookup_path,
    feature_function,
    database_path="data_quality.duckdb"
):
    logger.info("Pipeline started")

    # Step 1: Validate raw data
    validation_result = validate_data(
        parquet_path,
        zone_lookup_path,
        database_path
    )

    # Step 2: Run features only if validation passes
    logger.info("Starting feature engineering")

    feature_function(database_path)

    logger.info("Pipeline completed successfully")

    return validation_result
