import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: Find project folders

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"
clean_path = project_path / "data" / "cleaned"
report_path = project_path / "data" / "reports"

clean_path.mkdir(parents=True, exist_ok=True)
report_path.mkdir(parents=True, exist_ok=True)


# STEP 2: Read vehicle dataset

file_path = raw_path / "logitrack_vehicles_expanded.csv"

df = pd.read_csv(file_path)


# STEP 3: Clean column names

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
)


# STEP 4: Convert data types

df["vehicle_id"] = pd.to_numeric(
    df["vehicle_id"],
    errors="coerce"
)

df["capacity_kg"] = pd.to_numeric(
    df["capacity_kg"],
    errors="coerce"
)


# STEP 5: Check data quality

print("===== VEHICLE DATA CLEANING =====")

print("Total Records:", df.shape[0])

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())


# STEP 6: Remove duplicate records

df = df.drop_duplicates()

# Remove records without vehicle ID

df = df.dropna(subset=["vehicle_id"])


# STEP 7: Save cleaned dataset

df.to_csv(
    clean_path / "vehicles_cleaned.csv",
    index=False
)


# STEP 8: Vehicle summary

print("\n===== VEHICLE SUMMARY =====")

vehicle_summary = pd.DataFrame({

    "Metric": [
        "Total Vehicles",
        "Total Capacity (kg)",
        "Average Capacity (kg)",
        "Maximum Capacity (kg)",
        "Minimum Capacity (kg)"
    ],

    "Value": [
        df["vehicle_id"].nunique(),
        df["capacity_kg"].sum(),
        df["capacity_kg"].mean(),
        df["capacity_kg"].max(),
        df["capacity_kg"].min()
    ]

})

print(vehicle_summary)

vehicle_summary.to_csv(
    report_path / "vehicle_master_summary.csv",
    index=False
)


# STEP 9: Vehicle type analysis

print("\n===== VEHICLE TYPE ANALYSIS =====")

type_report = df.groupby("vehicle_type").agg(
    total_vehicles=("vehicle_id", "count"),
    total_capacity=("capacity_kg", "sum"),
    average_capacity=("capacity_kg", "mean")
).reset_index()

print(type_report)

type_report.to_csv(
    report_path / "vehicle_type_report.csv",
    index=False
)


# STEP 10: Vehicle status analysis

print("\n===== VEHICLE STATUS ANALYSIS =====")

status_report = df.groupby("status").agg(
    total_vehicles=("vehicle_id", "count")
).reset_index()

print(status_report)

status_report.to_csv(
    report_path / "vehicle_status_report.csv",
    index=False
)


# STEP 11: Fuel type analysis

print("\n===== FUEL TYPE ANALYSIS =====")

fuel_report = df.groupby("fuel_type").agg(
    total_vehicles=("vehicle_id", "count")
).reset_index()

print(fuel_report)

fuel_report.to_csv(
    report_path / "vehicle_fuel_report.csv",
    index=False
)


# STEP 12: Top 10 vehicles by capacity

print("\n===== TOP 10 VEHICLES BY CAPACITY =====")

top_vehicles = df.sort_values(
    by="capacity_kg",
    ascending=False
).head(10)

print(
    top_vehicles[
        ["vehicle_id", "vehicle_type", "capacity_kg", "fuel_type", "status"]
    ]
)

top_vehicles.to_csv(
    report_path / "top_capacity_vehicles.csv",
    index=False
)


# STEP 13: Vehicle capacity graph

plt.figure(figsize=(8, 5))

plt.bar(
    type_report["vehicle_type"],
    type_report["total_capacity"]
)

plt.title("Total Capacity by Vehicle Type")
plt.xlabel("Vehicle Type")
plt.ylabel("Total Capacity (kg)")

plt.tight_layout()

plt.savefig(
    report_path / "vehicle_type_capacity_graph.png"
)

plt.show()


# STEP 14: Vehicle status graph

plt.figure(figsize=(7, 5))

plt.pie(
    status_report["total_vehicles"],
    labels=status_report["status"],
    autopct="%1.1f%%"
)

plt.title("Vehicle Status Distribution")

plt.savefig(
    report_path / "vehicle_status_graph.png"
)

plt.show()


# STEP 15: Fuel type graph

plt.figure(figsize=(8, 5))

plt.bar(
    fuel_report["fuel_type"],
    fuel_report["total_vehicles"]
)

plt.title("Vehicles by Fuel Type")
plt.xlabel("Fuel Type")
plt.ylabel("Number of Vehicles")

plt.tight_layout()

plt.savefig(
    report_path / "vehicle_fuel_graph.png"
)

plt.show()


# STEP 16: Final message

print("\nVEHICLE MASTER ANALYSIS COMPLETED!")