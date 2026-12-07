import duckdb
import pandas as pd


def filter_client_accounts(
    parquet_url: str,
    excluded_account_ids: list[str],
    output_clean_path: str = "data/cleaned_trips.parquet",
    output_report_path: str = "reports/excluded_share_report.csv",
) -> pd.DataFrame:
    """Filters out pre-booked company account trips and generates a zone-month summary."""
    con = duckdb.connect()
    ids_str = ", ".join(f"'{acc_id}'" for acc_id in excluded_account_ids)

    report_query = f"""
    WITH tagged_trips AS (
        SELECT
            PULocationID AS zone,
            strftime(tpep_pickup_datetime, '%Y-%m') AS month,
            CASE WHEN account_id IN ({ids_str}) THEN 1 ELSE 0 END AS is_excluded
        FROM read_parquet('{parquet_url}')
    )
    SELECT
        zone,
        month,
        COUNT(*) AS total_trips,
        SUM(is_excluded) AS excluded_trips,
        ROUND((SUM(is_excluded) * 100.0) / COUNT(*), 2) AS excluded_share_pct
    FROM tagged_trips
    GROUP BY zone, month
    ORDER BY month, zone;
    """
    report_df = con.execute(report_query).df()
    report_df.to_csv(output_report_path, index=False)

    clean_query = f"""
    COPY (
        SELECT *
        FROM read_parquet('{parquet_url}')
        WHERE account_id NOT IN ({ids_str})
    ) TO '{output_clean_path}' (FORMAT PARQUET);
    """
    con.execute(clean_query)
    con.close()

    return report_df
