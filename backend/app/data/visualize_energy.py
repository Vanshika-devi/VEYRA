from argparse import ArgumentParser
from pathlib import Path

import plotly.express as px

from energy_loader import EnergyDataLoader


PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATASET_ROOT = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "Industrial Asset-Level Electrical Energy Dataset from a Manufacturing Facility (15-Minute Aggregates)"
)


def parse_arguments():
    """Read asset and date from the terminal."""

    parser = ArgumentParser(
        description="Visualize industrial energy demand and reliability."
    )

    parser.add_argument(
        "--asset",
        required=True,
        help="Asset ID, for example p_a or p_b.",
    )

    parser.add_argument(
        "--date",
        required=True,
        help="UTC date in YYYY-MM-DD format.",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    loader = EnergyDataLoader(DATASET_ROOT)

    df = loader.load_day(
        asset_id=args.asset,
        date=args.date,
    )

    df = (
        df
        .sort_values("window_start_utc")
        .reset_index(drop=True)
    )

    df["Reliability"] = df["IsReliableWindow"].map(
        {
            1: "Reliable",
            0: "Unreliable",
        }
    )

    fig = px.scatter(
        df,
        x="window_start_utc",
        y="Demand_kW",
        color="Reliability",
        title=(
            f"{args.asset} — Demand and Measurement Reliability "
            f"({args.date})"
        ),
        labels={
            "window_start_utc": "Time (UTC)",
            "Demand_kW": "Demand (kW)",
            "Reliability": "Measurement",
        },
        hover_data=[
            "ReliableCoveragePct",
            "Energy_kWh_15m",
        ],
    )

    fig.update_traces(
        marker={"size": 8},
    )

    fig.update_layout(
        template="plotly_white",
        hovermode="closest",
    )

    fig.show()


if __name__ == "__main__":
    main()