import pandas as pd
from pathlib import Path

# STEP 1: Define folders

clean_path = Path("../data/cleaned")
report_path = Path("../data/reports")

report_path.mkdir(parents=True, exist_ok=True)


# STEP 2: Find cleaned CSV files

files = list(clean_path.glob("*_cleaned.csv"))

print("Total cleaned files:", len(files))

all_reports = []


# STEP 3: Read each cleaned file

for file in files:

    print("\n==============================")

    print("FILE:", file.name)

    df = pd.read_csv(file)

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])


    # STEP 4: Basic analysis

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nNumerical summary:")
    print(df.describe())


    # STEP 5: Create dataset summary

    report = {
        "dataset": file.name,
        "total_rows": df.shape[0],
        "total_columns": df.shape[1],
        "missing_values": df.isnull().sum().sum(),
        "duplicate_rows": df.duplicated().sum()
    }

    all_reports.append(report)


# STEP 6: Convert summary into DataFrame

summary_df = pd.DataFrame(
    all_reports,
    columns=[
        "dataset",
        "total_rows",
        "total_columns",
        "missing_values",
        "duplicate_rows"
    ]
)

print("\n===== ALL DATASET SUMMARY =====")
print(summary_df.to_string(index=False))


# STEP 7: Save final summary

output_file = report_path / "all_dataset_summary.csv"

summary_df.to_csv(output_file, index=False)

print("\nAnalysis Completed Successfully!")

print("Report saved:", output_file)