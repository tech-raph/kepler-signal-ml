# kepler-signal-ml

Exoplanet transit vetting toolbox: scientific signal processing + PyTorch 1D-CNN classifier on NASA Kepler light curves.

## Architecture & Standards
- Python 3.11+, installable package using `src/kepler_ml/` layout and `pyproject.toml`.
- PyTorch only (no TensorFlow). Core scientific stack: numpy, scipy, scikit-learn, matplotlib.
- Strict type hints everywhere; validate with `mypy src/`.
- Format and lint with `ruff check` and `ruff format`.
- Unit tests in `tests/` using `pytest`. Never ship signal-processing or model code without tests.
- Keep notebooks thin: all reusable logic belongs in `src/kepler_ml/`, never inside notebook cells.
- Prevent data leakage: fit scalers, augmentation, and thresholds strictly on training splits.
- Fix random seeds for reproducibility.
