# STEP 1: Import libraries

import pandas as pd
from pathlib import Path


# STEP 2: Define reports folder

report_path = Path("../data/reports")


# STEP 3: Read all CSV reports

summary = pd.read_csv(
    report_path / "warehouse_summary.csv"
)

city_report = pd.read_csv(
    report_path / "city_report.csv"
)

state_report = pd.read_csv(
    report_path / "state_report.csv"
)

top_warehouses = pd.read_csv(
    report_path / "top_warehouses.csv"
)

capacity_report = pd.read_csv(
    report_path / "capacity_report.csv"
)


# STEP 4: Display report data

print("===== SUMMARY REPORT =====")
print(summary)

print("\n===== CITY REPORT =====")
print(city_report)

print("\n===== STATE REPORT =====")
print(state_report)

print("\n===== TOP WAREHOUSES =====")
print(top_warehouses)

print("\n===== CAPACITY REPORT =====")
print(capacity_report)


# STEP 5: Define Excel file name

excel_file = report_path / "LogiTrack_Warehouse_Report.xlsx"


# STEP 6: Create Excel file with multiple sheets

with pd.ExcelWriter(
    excel_file,
    engine="openpyxl"
) as writer:

    summary.to_excel(
        writer,
        sheet_name="Summary",
        index=False
    )

    city_report.to_excel(
        writer,
        sheet_name="City Analysis",
        index=False
    )

    state_report.to_excel(
        writer,
        sheet_name="State Analysis",
        index=False
    )

    top_warehouses.to_excel(
        writer,
        sheet_name="Top Warehouses",
        index=False
    )

    capacity_report.to_excel(
        writer,
        sheet_name="Capacity Analysis",
        index=False
    )


# STEP 7: Final message

print("\nExcel Report Created Successfully!")

print("File Name:", excel_file)