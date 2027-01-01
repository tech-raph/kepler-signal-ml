# kepler-signal-ml

Exoplanet transit vetting on NASA Kepler light curves: signal processing plus a PyTorch 1D-CNN classifier.

## Data

Download the [Kepler Labelled Time Series Data](https://www.kaggle.com/datasets/keplersmachines/kepler-labelled-time-series-data) from Kaggle and place the two CSV files here:

```
data/raw/exoTrain.csv
data/raw/exoTest.csv
```

`data/` is git-ignored, so the files stay local.

## Development setup

Requires Python 3.13.

From the project root, install the package in editable mode:

```bash
pip install -e ".[dev]"
```

Then run it from any folder with:

```bash
kepler_ml
```

(`python -m kepler_ml` also works.)

## Tests and checks

Run these from the project root with the virtual environment activated:

```bash
pytest          # run the tests
mypy            # check type hints
ruff check      # lint (add --fix to apply safe fixes)
ruff format     # format the code in place
```

Run everything before committing:

```bash
ruff format && ruff check && mypy && pytest
```
