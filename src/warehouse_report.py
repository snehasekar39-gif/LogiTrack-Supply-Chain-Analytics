# STEP 1: Import libraries

import pandas as pd
from pathlib import Path


# STEP 2: Read cleaned data

df = pd.read_csv("../data/cleaned/warehouses_cleaned.csv")


# STEP 3: Basic project summary

total_warehouses = len(df)
total_capacity = df["capacity"].sum()
average_capacity = df["capacity"].mean()
maximum_capacity = df["capacity"].max()
minimum_capacity = df["capacity"].min()

summary = pd.DataFrame({
    "Metric": [
        "Total Warehouses",
        "Total Capacity",
        "Average Capacity",
        "Maximum Capacity",
        "Minimum Capacity"
    ],
    "Value": [
        total_warehouses,
        total_capacity,
        average_capacity,
        maximum_capacity,
        minimum_capacity
    ]
})

print("\n===== WAREHOUSE SUMMARY =====")
print(summary)


# STEP 4: City-wise warehouse report

city_report = df.groupby("city").agg(
    warehouse_count=("warehouse_id", "count"),
    total_capacity=("capacity", "sum"),
    average_capacity=("capacity", "mean"),
    maximum_capacity=("capacity", "max"),
    minimum_capacity=("capacity", "min")
).reset_index()

city_report = city_report.sort_values(
    by="total_capacity",
    ascending=False
)

print("\n===== CITY WISE REPORT =====")
print(city_report.to_string(index=False))


# STEP 5: State-wise warehouse report

state_report = df.groupby("state").agg(
    warehouse_count=("warehouse_id", "count"),
    total_capacity=("capacity", "sum"),
    average_capacity=("capacity", "mean")
).reset_index()

state_report = state_report.sort_values(
    by="total_capacity",
    ascending=False
)

print("\n===== STATE WISE REPORT =====")
print(state_report.to_string(index=False))


# STEP 6: Top 5 warehouses

top_warehouses = df.sort_values(
    by="capacity",
    ascending=False
).head(5)

print("\n===== TOP 5 WAREHOUSES =====")
print(top_warehouses.to_string(index=False))


# STEP 7: High and low capacity report

capacity_report = df.groupby("capacity_level").agg(
    warehouse_count=("warehouse_id", "count"),
    total_capacity=("capacity", "sum")
).reset_index()

print("\n===== CAPACITY LEVEL REPORT =====")
print(capacity_report.to_string(index=False))


# STEP 8: Identify highest capacity city

highest_city = city_report.iloc[0]

print("\n===== KEY INSIGHTS =====")
print("Highest Capacity City:", highest_city["city"])
print("City Capacity:", highest_city["total_capacity"])
print("Warehouse Count:", highest_city["warehouse_count"])


# STEP 9: Create report folder automatically

report_path = Path("../data/reports")

report_path.mkdir(parents=True, exist_ok=True)


# STEP 10: Save reports as CSV

summary.to_csv(
    report_path / "warehouse_summary.csv",
    index=False
)

city_report.to_csv(
    report_path / "city_report.csv",
    index=False
)

state_report.to_csv(
    report_path / "state_report.csv",
    index=False
)

top_warehouses.to_csv(
    report_path / "top_warehouses.csv",
    index=False
)

capacity_report.to_csv(
    report_path / "capacity_report.csv",
    index=False
)


# STEP 11: Final message

print("\nReports Saved Successfully!")
print("Warehouse Report Generation Completed!")