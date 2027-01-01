from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]



DATA_DIR = PROJECT_ROOT / "data" / "raw"


def inspect_datasets():

    csv_files = list(DATA_DIR.glob("*.csv"))

    if not csv_files:
        print("No CSV files found in data/raw!")
        return

    print(f"\nTotal CSV files found: {len(csv_files)}")

    for file in csv_files:

        print("\n" + "=" * 65)
        print(f"DATASET: {file.name}")
        print("=" * 65)

        df = pd.read_csv(file, low_memory=False)

        print("\nShape:")
        print(df.shape)

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMemory Usage:")
        print(f"{df.memory_usage(deep=True).sum() / (1024 ** 2):.2f} MB")


if __name__ == "__main__":
    inspect_datasets()
