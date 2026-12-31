import pandas as pd
from pathlib import Path

raw_path = Path("../data/raw")

files = list(raw_path.glob("*.csv"))

print("TOTAL CSV FILES:", len(files))

for file in files:

    print("\n==============================")

    print("FILE NAME:", file.name)

    df = pd.read_csv(file)

    print("SHAPE:", df.shape)

    print("\nCOLUMN NAMES:")
    print(df.columns.tolist())

    print("\nFIRST 5 ROWS:")
    print(df.head())

    print("\nMISSING VALUES:")
    print(df.isnull().sum())

    print("\nDUPLICATE COUNT:")
    print(df.duplicated().sum())

    print("\nDATA TYPES:")
    print(df.dtypes)