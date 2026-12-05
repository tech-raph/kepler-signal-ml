from kepler_ml.config import DatasetPaths

def main() -> None:
    paths = DatasetPaths()
    print(paths.train_csv.exists())
    print(paths.test_csv)

if __name__ == "__main__":
    main()