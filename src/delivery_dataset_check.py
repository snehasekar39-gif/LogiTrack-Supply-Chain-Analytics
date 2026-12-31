import pandas as pd
from pathlib import Path

# STEP 1: Find project folder

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"

# STEP 2: Read delivery dataset

file_path = raw_path / "logitrack_deliveries_expanded.csv"

df = pd.read_csv(file_path)

# STEP 3: Check dataset information

print("===== DELIVERY DATASET INFORMATION =====")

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

print("\nDELIVERY DATASET CHECK COMPLETED!")