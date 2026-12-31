import pandas as pd
from pathlib import Path

# STEP 1: Find project folder

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"

# STEP 2: Find feedback dataset

files = list(raw_path.glob("*feedback*.csv"))

if not files:

    print("Feedback dataset not found!")

else:

    # STEP 3: Read feedback dataset

    df = pd.read_csv(files[0])

    # STEP 4: Check dataset information

    print("===== FEEDBACK DATASET INFORMATION =====")

    print("\nTOTAL ROWS AND COLUMNS:")
    print(df.shape)

    print("\nCOLUMN NAMES:")
    print(df.columns.tolist())

    print("\nFIRST 10 ROWS:")
    print(df.head(10))

    print("\nMISSING VALUES:")
    print(df.isnull().sum())

    print("\nDUPLICATE COUNT:")
    print(df.duplicated().sum())

    print("\nDATA TYPES:")
    print(df.dtypes)

    print("\nFEEDBACK DATASET CHECK COMPLETED!")