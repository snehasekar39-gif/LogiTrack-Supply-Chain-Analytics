import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: Project folders

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"
clean_path = project_path / "data" / "cleaned"
report_path = project_path / "data" / "reports"

clean_path.mkdir(parents=True, exist_ok=True)
report_path.mkdir(parents=True, exist_ok=True)

# STEP 2: Read driver dataset

file_path = raw_path / "logitrack_drivers_expanded.csv"

df = pd.read_csv(file_path)

# STEP 3: Clean column names

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
)

# STEP 4: Convert data types

df["experience"] = pd.to_numeric(
    df["experience"],
    errors="coerce"
)

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

df["join_date"] = pd.to_datetime(
    df["join_date"],
    errors="coerce"
)

# STEP 5: Check data quality

print("===== DRIVER DATA CLEANING =====")

print("Total Records:", df.shape[0])

print("Missing Values:")
print(df.isnull().sum())

print("Duplicate Records:", df.duplicated().sum())

# STEP 6: Remove exact duplicates

df = df.drop_duplicates()

# STEP 7: Save cleaned dataset

df.to_csv(
    clean_path / "drivers_cleaned.csv",
    index=False
)

# STEP 8: Driver summary

print("\n===== DRIVER SUMMARY =====")

summary = pd.DataFrame({
    "Metric": [
        "Total Drivers",
        "Average Experience",
        "Average Rating",
        "Maximum Experience",
        "Maximum Rating"
    ],

    "Value": [
        df["driver_id"].nunique(),
        df["experience"].mean(),
        df["rating"].mean(),
        df["experience"].max(),
        df["rating"].max()
    ]
})

print(summary)

summary.to_csv(
    report_path / "driver_master_summary.csv",
    index=False
)

# STEP 9: Experience analysis

experience_report = df.groupby("experience").agg(
    driver_count=("driver_id", "count"),
    average_rating=("rating", "mean")
).reset_index()

print("\n===== EXPERIENCE ANALYSIS =====")

print(experience_report)

experience_report.to_csv(
    report_path / "driver_experience_report.csv",
    index=False
)

# STEP 10: Top rated drivers

top_drivers = df.sort_values(
    by="rating",
    ascending=False
).head(10)

print("\n===== TOP 10 RATED DRIVERS =====")

print(
    top_drivers[
        ["driver_id", "name", "experience", "rating"]
    ]
)

top_drivers.to_csv(
    report_path / "top_rated_drivers.csv",
    index=False
)

# STEP 11: Rating graph

plt.figure(figsize=(8, 5))

plt.hist(df["rating"].dropna(), bins=10)

plt.title("Driver Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Drivers")

plt.tight_layout()

plt.savefig(
    report_path / "driver_rating_distribution.png"
)

plt.show()

print("\nDRIVER MASTER ANALYSIS COMPLETED!")