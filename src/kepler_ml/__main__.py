from kepler_ml.config import DatasetPaths
from kepler_ml.preprocess import load_kepler_data


def main() -> None:
    paths = DatasetPaths()
    labels, flux = load_kepler_data(paths.test_csv)
    print(labels.shape)
    print(flux.shape)

if __name__ == "__main__":
    main()