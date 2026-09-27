from pathlib import Path

import pandas as pd


class EnergyDataLoader:
    """Load asset-level 15-minute energy data."""

    def __init__(self, dataset_root: Path):
        self.dataset_root = dataset_root

    def load_day(
        self,
        asset_id: str,
        date: str,
        reliable_only: bool = False,
    ) -> pd.DataFrame:
        """Load one day of asset-level energy data."""

        parquet_file = (
            self.dataset_root
            / "data_parquet"
            / f"asset_id={asset_id}"
            / f"dt_utc={date}"
            / f"part-{date}.parquet"
        )

        if not parquet_file.exists():
            raise FileNotFoundError(
                f"Energy data not found: {parquet_file}"
            )

        df = pd.read_parquet(parquet_file)

        df = df[df["Phase"] == "ALL"].copy()

        if reliable_only:
            df = df[df["IsReliableWindow"] == 1].copy()

        return df