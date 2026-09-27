from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATASET_ROOT = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "Industrial Asset-Level Electrical Energy Dataset from a Manufacturing Facility (15-Minute Aggregates)"
)

PARQUET_FILE = (
    DATASET_ROOT
    / "data_parquet"
    / "asset_id=p_a"
    / "dt_utc=2025-02-21"
    / "part-2025-02-21.parquet"
)


def main() -> None:
    print(f"Reading: {PARQUET_FILE}")

    if not PARQUET_FILE.exists():
        print("ERROR: Parquet file not found.")
        return

    df = pd.read_parquet(PARQUET_FILE)

    print("\n--- Basic profile ---")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    print("\n--- Asset ---")
    print(df["AssetId"].unique())

    print("\n--- Phases ---")
    print(df["Phase"].unique())

    print("\n--- Timestamps ---")
    print(f"Unique timestamps: {df['window_start_utc'].nunique()}")
    print(f"First timestamp: {df['window_start_utc'].min()}")
    print(f"Last timestamp: {df['window_start_utc'].max()}")

    print("\n--- Demand ---")
    print(f"Minimum: {df['Demand_kW'].min():.2f} kW")
    print(f"Maximum: {df['Demand_kW'].max():.2f} kW")
    print(f"Mean: {df['Demand_kW'].mean():.2f} kW")

    print("\n--- Reliability ---")
    print(
        f"Reliable windows: "
        f"{df['IsReliableWindow'].sum()} / {len(df)}"
    )

    print(
        f"Average reliable coverage: "
        f"{df['ReliableCoveragePct'].mean():.2f}%"
    )

    print("\n--- Missing values ---")
    print(
        f"Missing AvgPower_kW_15m: "
        f"{df['AvgPower_kW_15m'].isna().sum()}"
    )

    print("\n--- Phase comparison ---")

    first_timestamp = df["window_start_utc"].min()

    first_window = df[
        df["window_start_utc"] == first_timestamp
    ][
        [
            "window_start_utc",
            "Phase",
            "Energy_kWh_15m",
            "Demand_kW",
            "AvgPower_kW_15m",
            "IsReliableWindow",
            "ReliableCoveragePct",
        ]
    ].sort_values("Phase")

    print(first_window.to_string(index=False))

    print("\n--- ALL vs phase sum ---")

    phase_data = df[df["Phase"].isin(["L1", "L2", "L3"])]

    phase_sum = (
        phase_data
        .groupby("window_start_utc")["Demand_kW"]
        .sum()
    )

    all_data = (
        df[df["Phase"] == "ALL"]
        .set_index("window_start_utc")["Demand_kW"]
    )

    comparison = pd.DataFrame({
        "phase_sum_kw": phase_sum,
        "all_kw": all_data,
    })

    comparison["difference_kw"] = (
        comparison["phase_sum_kw"] - comparison["all_kw"]
    )

    print(comparison.head(10).to_string())

    print("\nMaximum absolute difference:")
    print(f"{comparison['difference_kw'].abs().max():.6f} kW")

    print("\n--- ALL reliability ---")

    all_data = df[df["Phase"] == "ALL"].copy()

    print(f"ALL rows: {len(all_data)}")
    print(
        f"Reliable ALL windows: "
        f"{all_data['IsReliableWindow'].sum()} / {len(all_data)}"
    )

    print(
        f"Average ALL reliable coverage: "
        f"{all_data['ReliableCoveragePct'].mean():.2f}%"
    )

    print(
        f"Minimum ALL reliable coverage: "
        f"{all_data['ReliableCoveragePct'].min():.2f}%"
    )

    print(
        f"Maximum ALL reliable coverage: "
        f"{all_data['ReliableCoveragePct'].max():.2f}%"
    )


if __name__ == "__main__":
    main()