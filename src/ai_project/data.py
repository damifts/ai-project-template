"""Data loading and preprocessing."""

import logging

import pandas as pd

from ai_project.config import config

logger = logging.getLogger(__name__)


def load_dataset(split: str = "train") -> pd.DataFrame:
    """Dummy example: load from CSV. Replace with your real data source."""
    file_path = config.processed_data_dir / f"{split}.csv"
    if not file_path.exists():
        raise FileNotFoundError(f"Data file not found: {file_path}")

    logger.info("Loading data from %s", file_path)
    df = pd.read_csv(file_path)
    return df


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """Example preprocessing – adapt to your needs."""
    # Your preprocessing logic here
    return df
