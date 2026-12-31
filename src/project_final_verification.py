import pandas as pd
from pathlib import Path
from openpyxl import load_workbook

# STEP 1: Find project folders

project_path = Path(__file__).resolve().parent.parent

report_path = project_path / "data" / "reports"
clean_path = project_path / "data" / "cleaned"


# STEP 2: List all expected reports

report_files = {
    "All Dataset Summary": "all_dataset_summary.csv",
    "Warehouse Summary": "warehouse_summary.csv",
    "City Analysis": "city_report.csv",
    "State Analysis": "state_report.csv",
    "Top Warehouses": "top_warehouses.csv",
    "Capacity Analysis": "capacity_report.csv",
    "Shipment Priority": "shipment_priority_report.csv",
    "Shipment Warehouse": "shipment_warehouse_report.csv",
    "Monthly Shipments": "monthly_shipment_report.csv",
    "Driver Performance": "driver_performance_report.csv",
    "Vehicle Performance": "vehicle_performance_report.csv",
    "Route Performance": "route_performance_report.csv",
    "Priority Analysis": "priority_analysis_report.csv",
    "KPI Summary": "kpi_summary.csv",
    "Project Findings": "project_findings.csv",
    "Driver Master Summary": "driver_master_summary.csv",
    "Driver Experience": "driver_experience_report.csv",
    "Top Rated Drivers": "top_rated_drivers.csv",
    "Vehicle Master Summary": "vehicle_master_summary.csv",
    "Vehicle Type Analysis": "vehicle_type_report.csv",
    "Vehicle Status Analysis": "vehicle_status_report.csv",
    "Vehicle Fuel Analysis": "vehicle_fuel_report.csv",
    "Top Capacity Vehicles": "top_capacity_vehicles.csv",
    "Route Master Summary": "route_master_summary.csv",
    "Route Type Analysis": "route_type_report.csv",
    "Route Origin Analysis": "route_origin_report.csv",
    "Route Destination Analysis": "route_destination_report.csv",
    "Longest Routes": "top_longest_routes.csv",
    "Delivery Master Summary": "delivery_master_summary.csv",
    "Delivery Status Analysis": "delivery_status_report.csv",
    "Monthly Delivery Analysis": "monthly_delivery_report.csv",
    "Top Delayed Deliveries": "top_delayed_deliveries.csv",
    "Feedback Master Summary": "feedback_master_summary.csv",
    "Feedback Rating Analysis": "feedback_rating_report.csv",
    "Feedback Comment Analysis": "feedback_comment_report.csv",
    "Monthly Feedback Analysis": "monthly_feedback_report.csv"
}


# STEP 3: Check CSV reports

print("===== REPORT VERIFICATION =====")

found_reports = 0
missing_reports = 0

for sheet_name, file_name in report_files.items():

    file_path = report_path / file_name

    if file_path.exists():

        print("FOUND:", file_name)
        found_reports += 1

    else:

        print("MISSING:", file_name)
        missing_reports += 1


# STEP 4: Check cleaned datasets

cleaned_files = [
    "warehouses_cleaned.csv",
    "drivers_cleaned.csv",
    "vehicles_cleaned.csv",
    "routes_cleaned.csv",
    "deliveries_cleaned.csv",
    "feedback_cleaned.csv"
]

print("\n===== CLEANED DATASET VERIFICATION =====")

for file_name in cleaned_files:

    file_path = clean_path / file_name

    if file_path.exists():
        print("FOUND:", file_name)

    else:
        print("MISSING:", file_name)


# STEP 5: Check final dashboard

dashboard_file = (
    report_path / "LogiTrack_Final_Dashboard.png"
)

print("\n===== DASHBOARD VERIFICATION =====")

if dashboard_file.exists():

    print("FINAL DASHBOARD FOUND!")

else:

    print("FINAL DASHBOARD NOT FOUND!")


# STEP 6: Check Excel workbook

excel_file = (
    report_path / "LogiTrack_Final_Report.xlsx"
)

print("\n===== EXCEL VERIFICATION =====")

if excel_file.exists():

    workbook = load_workbook(
        excel_file,
        read_only=True
    )

    print("Excel Report Opened Successfully!")

    print("Total Excel Sheets:", len(workbook.sheetnames))

    for sheet in workbook.sheetnames:
        print("SHEET:", sheet)

    workbook.close()

else:

    print("FINAL EXCEL REPORT NOT FOUND!")


# STEP 7: Final summary

print("\n===== FINAL PROJECT VERIFICATION =====")

print("Expected CSV Reports:", len(report_files))
print("Reports Found:", found_reports)
print("Reports Missing:", missing_reports)

if missing_reports == 0:
    print("\nALL EXPECTED CSV REPORTS ARE AVAILABLE!")

else:
    print("\nSOME REPORTS ARE STILL MISSING!")

print("\nPROJECT FINAL VERIFICATION COMPLETED!")