import pandas as pd
from src.exclusion import filter_client_accounts


def test_client_account_exclusion(tmp_path):
    sample_data = pd.DataFrame({
        "PULocationID": [101, 101, 102, 102],
        "tpep_pickup_datetime": pd.to_datetime([
            "2024-01-05 10:00:00",
            "2024-01-06 11:00:00",
            "2024-01-07 12:00:00",
            "2024-01-08 13:00:00",
        ]),
        "account_id": ["CORP_01", "REGULAR", "CORP_02", "REGULAR"],
        "fare_amount": [25.0, 15.0, 30.0, 18.0],
    })

    input_parquet = tmp_path / "sample.parquet"
    clean_parquet = tmp_path / "clean.parquet"
    report_csv = tmp_path / "report.csv"
    sample_data.to_parquet(input_parquet)

    report_df = filter_client_accounts(
        parquet_url=str(input_parquet),
        excluded_account_ids=["CORP_01", "CORP_02"],
        output_clean_path=str(clean_parquet),
        output_report_path=str(report_csv),
    )

    cleaned_df = pd.read_parquet(clean_parquet)
    assert len(cleaned_df) == 2
    assert not cleaned_df["account_id"].isin(["CORP_01", "CORP_02"]).any()
    assert (report_df["excluded_share_pct"] == 50.0).all()
