from pathlib import Path

import pandas as pd
import plotly.express as px


# ---------------------------------------------------------
# 1. Find the VEYRA project root
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]


# ---------------------------------------------------------
# 2. Define the location of AssetList.csv
# ---------------------------------------------------------

DATASET_ROOT = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "Industrial Asset-Level Electrical Energy Dataset from a Manufacturing Facility (15-Minute Aggregates)"
)

ASSET_LIST_FILE = DATASET_ROOT / "metadata" / "AssetList.csv"


# ---------------------------------------------------------
# 3. Load the asset metadata
# ---------------------------------------------------------

def load_asset_list() -> pd.DataFrame:
    """Load the canonical asset list."""

    if not ASSET_LIST_FILE.exists():
        raise FileNotFoundError(
            f"AssetList.csv not found: {ASSET_LIST_FILE}"
        )

    return pd.read_csv(ASSET_LIST_FILE)


# ---------------------------------------------------------
# 4. Print basic asset information
# ---------------------------------------------------------

def print_asset_summary(df: pd.DataFrame) -> None:
    """Print a basic summary of the monitored assets."""

    print("\n--- Asset Overview ---")

    print(f"Total assets: {len(df)}")

    print("\n--- Asset types ---")

    print(
        df["asset_type"]
        .value_counts()
        .to_string()
    )

    print("\n--- Submeter status ---")

    print(
        df["is_submeter"]
        .value_counts()
        .to_string()
    )


# ---------------------------------------------------------
# 5. Visualize asset types
# ---------------------------------------------------------

def plot_asset_types(df: pd.DataFrame) -> None:
    """Create a bar chart showing assets by type."""

    asset_counts = (
        df["asset_type"]
        .value_counts()
        .reset_index()
    )

    asset_counts.columns = [
        "asset_type",
        "asset_count",
    ]

    fig = px.bar(
        asset_counts,
        x="asset_type",
        y="asset_count",
        title="VEYRA Dataset — Assets by Type",
        labels={
            "asset_type": "Asset Type",
            "asset_count": "Number of Assets",
        },
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_tickangle=-45,
    )

    fig.show()


# ---------------------------------------------------------
# 6. Program entry point
# ---------------------------------------------------------

def main() -> None:

    df = load_asset_list()

    print_asset_summary(df)

    plot_asset_types(df)


if __name__ == "__main__":
    main()