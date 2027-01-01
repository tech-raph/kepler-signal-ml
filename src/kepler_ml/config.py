from dataclasses import dataclass
from pathlib import Path

# src/kepler_ml/config.py -> project root (valid for editable installs).
PROJECT_ROOT: Path = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class DatasetPaths:
    """Paths to raw Kepler CSV files."""

    raw_dir: Path = PROJECT_ROOT / "data" / "raw"
    train_filename: str = "exoTrain.csv"
    test_filename: str = "exoTest.csv"

    @property
    def train_csv(self) -> Path:
        """Path to training data."""
        return self.raw_dir / self.train_filename

    @property
    def test_csv(self) -> Path:
        """Path to test data."""
        return self.raw_dir / self.test_filename
