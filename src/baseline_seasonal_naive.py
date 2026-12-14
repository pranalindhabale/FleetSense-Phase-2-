from pathlib import Path
import mlflow
import numpy as np
import pandas as pd

DEMAND_PATH = "data/zone_hourly_demand.parquet"
MAPPING_PATH = "data/district_mapping.csv"
OUTPUT_SCORES_PATH = "outputs/seasonal_naive_fold_scores.csv"

ZONE_COL = "zone_id"
TS_COL = "pickup_hour"
TARGET_COL = "demand"

LAG_HOURS = 168
VAL_HOURS = 168
STEP_HOURS = 168
N_FOLDS = 3
SEED = 42
DATA_VERSION = "fleetsense_p2_w2_v1"
EXPERIMENT_NAME = "FleetSense_Phase2_Baseline"
RUN_NAME = "seasonal_naive_168h"


def main():
    np.random.seed(SEED)
    Path("outputs").mkdir(parents=True, exist_ok=True)

    df = pd.read_parquet(DEMAND_PATH)
    mapping = pd.read_csv(MAPPING_PATH)

    df[TS_COL] = pd.to_datetime(df[TS_COL])
    df[ZONE_COL] = df[ZONE_COL].astype(int)
    mapping[ZONE_COL] = mapping[ZONE_COL].astype(int)

    df = df.merge(mapping[[ZONE_COL, "district_id", "district_name"]], on=ZONE_COL, how="left")
    df = df.sort_values([ZONE_COL, TS_COL]).reset_index(drop=True)

    df["y_pred_naive"] = df.groupby(ZONE_COL)[TARGET_COL].shift(LAG_HOURS)

    min_ts = df[TS_COL].min()
    first_week_end = min_ts + pd.Timedelta(hours=LAG_HOURS)
    assert df.loc[df[TS_COL] < first_week_end, "y_pred_naive"].isna().all()

    district_df = (
        df.groupby(["district_id", "district_name", TS_COL], as_index=False)[[TARGET_COL, "y_pred_naive"]]
        .sum(min_count=1)
        .rename(columns={TARGET_COL: "district_actual", "y_pred_naive": "district_pred_naive"})
    )
    district_df.to_parquet("outputs/district_hourly_baseline.parquet", index=False)

    max_ts = df[TS_COL].max()
    rows = []

    windows = []
    for i in range(N_FOLDS):
        val_end = max_ts - pd.Timedelta(hours=i * STEP_HOURS)
        val_start = val_end - pd.Timedelta(hours=VAL_HOURS) + pd.Timedelta(hours=1)
        windows.append((val_start, val_end))
    windows.reverse()

    for fold, (val_start, val_end) in enumerate(windows, start=1):
        val_df = df[(df[TS_COL] >= val_start) & (df[TS_COL] <= val_end)].dropna(
            subset=[TARGET_COL, "y_pred_naive"]
        )
        err = val_df[TARGET_COL] - val_df["y_pred_naive"]
        mae = float(np.mean(np.abs(err)))
        rmse = float(np.sqrt(np.mean(np.square(err))))
        rows.append(
            {
                "fold": fold,
                "val_start": val_start,
                "val_end": val_end,
                "mae": round(mae, 4),
                "rmse": round(rmse, 4),
            }
        )

    scores_df = pd.DataFrame(rows)
    scores_df.to_csv(OUTPUT_SCORES_PATH, index=False)
    print(scores_df.to_string(index=False))

    mlflow.set_experiment(EXPERIMENT_NAME)
    with mlflow.start_run(run_name=RUN_NAME):
        mlflow.log_param("lag_hours", LAG_HOURS)
        mlflow.log_param("val_hours", VAL_HOURS)
        mlflow.log_param("step_hours", STEP_HOURS)
        mlflow.log_param("n_folds", N_FOLDS)
        mlflow.log_param("seed", SEED)
        mlflow.log_param("data_version", DATA_VERSION)

        mlflow.log_metric("cv_mean_mae", float(scores_df["mae"].mean()))
        mlflow.log_metric("cv_mean_rmse", float(scores_df["rmse"].mean()))

        for _, r in scores_df.iterrows():
            mlflow.log_metric("fold_mae", float(r["mae"]), step=int(r["fold"]))
            mlflow.log_metric("fold_rmse", float(r["rmse"]), step=int(r["fold"]))

        mlflow.log_artifact(OUTPUT_SCORES_PATH)


if __name__ == "__main__":
    main()
