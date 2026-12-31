import pandas as pd
from pathlib import Path

# STEP 1: Define folders

raw_path = Path("../data/raw")
clean_path = Path("../data/cleaned")

clean_path.mkdir(parents=True, exist_ok=True)

# STEP 2: Find all CSV files

files = list(raw_path.glob("*.csv"))

print("Total CSV files:", len(files))

# STEP 3: Read each CSV file

for file in files:

    print("\n==============================")
    print("FILE:", file.name)

    df = pd.read_csv(file)

    print("Before cleaning:", df.shape)

    # STEP 4: Check missing values

    print("\nMissing values:")
    print(df.isnull().sum())

    # STEP 5: Remove duplicate rows

    duplicate_count = df.duplicated().sum()

    print("Duplicates:", duplicate_count)

    df = df.drop_duplicates()

    # STEP 6: Clean column names

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # STEP 7: Check after cleaning

    print("After cleaning:", df.shape)

    # STEP 8: Save cleaned CSV

    output_file = clean_path / (
        file.stem + "_cleaned.csv"
    )

    df.to_csv(output_file, index=False)

    print("Saved:", output_file)


print("\nALL CSV FILES PROCESSED!")