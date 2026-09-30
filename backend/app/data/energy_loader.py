from pathlib import Path

import pandas as pd


class EnergyDataLoader:
    """Load asset-level 15-minute energy data."""

    def __init__(self, dataset_root: Path):
        self.dataset_root = dataset_root

    def _build_day_path(
        self,
        asset_id: str,
        date: str,
    ) -> Path:
        """Build the path to one daily Parquet file."""

        return (
            self.dataset_root
            / "data_parquet"
            / f"asset_id={asset_id}"
            / f"dt_utc={date}"
            / f"part-{date}.parquet"
        )

    def load_day(
        self,
        asset_id: str,
        date: str,
        reliable_only: bool = False,
    ) -> pd.DataFrame:
        """Load one day of data for one asset."""

        parquet_file = self._build_day_path(
            asset_id,
            date,
        )

        if not parquet_file.exists():
            raise FileNotFoundError(
                f"Energy data not found: {parquet_file}"
            )

        df = pd.read_parquet(parquet_file)

        # Use the asset-level total rather than individual phases.
        df = df[df["Phase"] == "ALL"].copy()

        if reliable_only:
            df = df[df["IsReliableWindow"] == 1].copy()

        return df.sort_values(
            "window_start_utc"
        ).reset_index(drop=True)

    def load_date_range(
        self,
        asset_id: str,
        start_date: str,
        end_date: str,
        reliable_only: bool = False,
    ) -> pd.DataFrame:
        """Load multiple days of data for one asset."""

        dates = pd.date_range(
            start=start_date,
            end=end_date,
            freq="D",
        )

        daily_frames = []

        for date in dates:
            date_string = date.strftime("%Y-%m-%d")

            try:
                day_df = self.load_day(
                    asset_id=asset_id,
                    date=date_string,
                    reliable_only=reliable_only,
                )

                daily_frames.append(day_df)

            except FileNotFoundError:
                continue

        if not daily_frames:
            raise FileNotFoundError(
                f"No energy data found for {asset_id} "
                f"between {start_date} and {end_date}."
            )

        result = pd.concat(
            daily_frames,
            ignore_index=True,
        )

        return result.sort_values(
            "window_start_utc"
        ).reset_index(drop=True)