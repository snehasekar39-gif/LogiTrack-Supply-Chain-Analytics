import pandas as pd
from pathlib import Path

raw_path = Path("../data/raw")
report_path = Path("../data/reports")

report_path.mkdir(parents=True, exist_ok=True)

files = sorted(raw_path.glob("*.csv"))

overview = []

for file in files:

    print("\n=========================")
    print("Dataset:", file.name)

    df = pd.read_csv(file)

    for column in df.columns:

        report = {
            "dataset": file.name,
            "column_name": column,
            "data_type": str(df[column].dtype),
            "total_rows": len(df),
            "missing_values": df[column].isnull().sum(),
            "unique_values": df[column].nunique()
        }

        overview.append(report)

overview_df = pd.DataFrame(overview)

print("\n===== PROJECT DATA OVERVIEW =====")

print(overview_df.to_string(index=False))

output_file = report_path / "project_data_overview.csv"

overview_df.to_csv(output_file, index=False)

print("\nPROJECT OVERVIEW CREATED SUCCESSFULLY!")

print("File:", output_file)