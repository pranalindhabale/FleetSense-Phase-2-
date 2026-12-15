
import argparse
from pathlib import Path

import numpy as np
import pandas as pd


BASELINE = "seasonal_naive"


def get_hour_band(hour):
    if 0 <= hour < 6:
        return "Night (00-06)"
    elif 6 <= hour < 12:
        return "Morning (06-12)"
    elif 12 <= hour < 18:
        return "Afternoon (12-18)"
    elif 18 <= hour < 24:
        return "Evening (18-24)"
    raise ValueError("Invalid hour")


def evaluate_models(data):
    df = data.copy()

    required = [
        "fold",
        "timestamp",
        "zone_id",
        "zone_group",
        "actual",
        "seasonal_naive",
        "lightgbm",
        "statsmodels",
    ]

    missing = set(required) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    if df.empty or df[required].isna().any().any():
        raise ValueError("Empty data or missing values")

    if df.duplicated(
        ["fold", "timestamp", "zone_id"]
    ).any():
        raise ValueError("Duplicate forecast records")

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["hour"] = df["timestamp"].dt.hour
    df["hour_band"] = df["hour"].apply(get_hour_band)

    models = [
        BASELINE,
        "lightgbm",
        "statsmodels",
    ]

    for column in ["actual"] + models:
        df[column] = pd.to_numeric(
            df[column], errors="raise"
        )

        if not np.isfinite(df[column]).all():
            raise ValueError(f"Invalid values in {column}")

    results = []

    def calculate_errors(group, category, segment):
        actual = group["actual"]

        baseline_mae = np.mean(
            np.abs(actual - group[BASELINE])
        )

        baseline_rmse = np.sqrt(
            np.mean((actual - group[BASELINE]) ** 2)
        )

        for model in models:
            error = actual - group[model]

            mae = np.mean(np.abs(error))
            rmse = np.sqrt(np.mean(error ** 2))

            results.append({
                "category": category,
                "segment": segment,
                "model": model,
                "samples": len(group),
                "mae": mae,
                "rmse": rmse,
                "baseline_mae": baseline_mae,
                "baseline_rmse": baseline_rmse,
                "loses_mae": mae > baseline_mae,
                "loses_rmse": rmse > baseline_rmse,
            })

    # Overall evaluation
    calculate_errors(df, "overall", "All zones")

    # Zone group evaluation
    for zone, group in df.groupby("zone_group"):
        calculate_errors(group, "zone_group", zone)

    # Hour band evaluation
    for band, group in df.groupby("hour_band"):
        calculate_errors(group, "hour_band", band)

    report = pd.DataFrame(results)

    losing_segments = report[
        (report["model"] != BASELINE)
        & (report["category"] != "overall")
        & (report["loses_mae"] | report["loses_rmse"])
    ].copy()

    return report, losing_segments


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        required=True,
        help="CSV file containing backtest predictions",
    )

    parser.add_argument(
        "--output",
        default="reports",
        help="Output directory",
    )

    args = parser.parse_args()

    data = pd.read_csv(args.input)

    report, losing_segments = evaluate_models(data)

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)

    report.to_csv(
        output / "model_error_report.csv",
        index=False,
    )

    losing_segments.to_csv(
        output / "losing_segments.csv",
        index=False,
    )

    print("\nMODEL EVALUATION REPORT")
    print(report.to_string(index=False))

    print("\nLOSING SEGMENTS")

    if losing_segments.empty:
        print("No losing segments found.")
    else:
        print(losing_segments.to_string(index=False))

    print(f"\nReports saved to: {output}")


if __name__ == "__main__":
    main()
