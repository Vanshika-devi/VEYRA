from pathlib import Path

from energy_loader import EnergyDataLoader


PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATASET_ROOT = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "Industrial Asset-Level Electrical Energy Dataset from a Manufacturing Facility (15-Minute Aggregates)"
)


def main() -> None:
    loader = EnergyDataLoader(DATASET_ROOT)

    all_data = loader.load_day(
        asset_id="p_a",
        date="2025-02-21",
    )

    reliable_data = loader.load_day(
        asset_id="p_a",
        date="2025-02-21",
        reliable_only=True,
    )

    print("--- Energy Loader Test ---")

    print(f"All ALL-phase rows: {len(all_data)}")
    print(f"Reliable ALL-phase rows: {len(reliable_data)}")

    print(
        f"Removed unreliable rows: "
        f"{len(all_data) - len(reliable_data)}"
    )


if __name__ == "__main__":
    main()