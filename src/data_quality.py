import duckdb
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def validate_data(
    parquet_path: str,
    zone_lookup_path: str,
    database_path: str = "data_quality.duckdb"
):
    con = duckdb.connect(database_path)

    try:
        logger.info("Starting data quality validation")

        con.execute("""
            CREATE OR REPLACE TABLE raw_trips AS
            SELECT * FROM read_parquet(?)
        """, [parquet_path])

        con.execute("""
            CREATE OR REPLACE TABLE zones AS
            SELECT * FROM read_csv_auto(?)
        """, [zone_lookup_path])

        sql_path = Path(__file__).with_name(
            "data_quality.sql"
        )

        con.execute(sql_path.read_text(encoding="utf-8"))

        input_rows = con.execute(
            "SELECT COUNT(*) FROM raw_trips"
        ).fetchone()[0]

        accepted_rows = con.execute(
            "SELECT COUNT(*) FROM clean_trips"
        ).fetchone()[0]

        rejected_rows = con.execute(
            "SELECT COUNT(*) FROM quarantine"
        ).fetchone()[0]

        logger.info("Input rows: %s", input_rows)
        logger.info("Accepted rows: %s", accepted_rows)
        logger.info("Rejected rows: %s", rejected_rows)

        if input_rows != accepted_rows + rejected_rows:
            raise RuntimeError("Row count mismatch")

        if input_rows == 0:
            raise ValueError("Input dataset is empty")

        if rejected_rows > 0:
            raise ValueError(
                f"Validation failed: {rejected_rows} "
                "records quarantined. Pipeline stopped."
            )

        logger.info("Validation passed")

        return {
            "input_rows": input_rows,
            "accepted_rows": accepted_rows,
            "rejected_rows": rejected_rows
        }

    except Exception:
        logger.exception("Data quality validation failed")
        raise

    finally:
        con.close()
