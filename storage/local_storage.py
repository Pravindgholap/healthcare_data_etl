from pathlib import Path
from datetime import datetime
import json

from ingestion.logger import logger


class LocalStorage:
    """Handles saving raw API responses to the local data lake."""

    def __init__(self, base_path: str = "data/raw"):
        self.base_path = Path(base_path)

    def save_json(
        self,
        source: str,
        dataset: str,
        records: list[dict],
    ) -> Path:
        now = datetime.now()

        folder = (
            self.base_path
            / source
            / dataset
            / f"year={now.year}"
            / f"month={now:%m}"
            / f"day={now:%d}"
        )

        folder.mkdir(parents=True, exist_ok=True)

        filename = f"{dataset}_{now:%Y%m%d_%H%M%S}.json"

        file_path = folder / filename

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2)

        logger.info(f"Saved {len(records)} records to {file_path}")

        return file_path