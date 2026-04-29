"""Central configuration file."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Config:
    # Paths
    data_dir: Path = Path("data")
    raw_data_dir: Path = data_dir / "raw"
    processed_data_dir: Path = data_dir / "processed"
    models_dir: Path = Path("models")

    # Training
    batch_size: int = 32
    learning_rate: float = 1e-4
    num_epochs: int = 5
    seed: int = 42

    # Model
    model_name: str = "bert-base-uncased"
    num_labels: int = 2


config = Config()
