from pathlib import Path

import numpy as np
import pandas as pd


def load_kepler_data(csv_path: Path) -> tuple[np.ndarray, np.ndarray]:

    if not csv_path.exists():
        raise FileNotFoundError(f"File not found: {csv_path}. Check README for data files setup.")

    df = pd.read_csv(csv_path)

    if "LABEL" not in df.columns:
        raise ValueError(f"Expected Value not found in {csv_path}.")

    raw_labels = df["LABEL"].to_numpy(dtype=np.int64)
    unique_labels = np.unique(raw_labels)
    if np.all(np.isin(unique_labels, [0, 1])):
        labels = raw_labels
    elif np.all(np.isin(unique_labels, [1, 2])):
        labels = (raw_labels == 2).astype(np.int64)
    else:
        raise ValueError(f"Unexpected labels: {unique_labels}. Expected [0, 1] or [1, 2].")

    flux = df.drop(columns=["LABEL"]).to_numpy(dtype=np.float32)
    if flux.shape[1] == 0 or flux.ndim != 2:
        raise ValueError(f"Invalid Flux data shape: {flux.shape}.")

    return labels, flux


# def normalize_star_series(flux: np.ndarray) -> np.ndarray:
