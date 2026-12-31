import pandas as pd
from pathlib import Path
from openpyxl import load_workbook

# STEP 1: Find project folder

project_path = Path(__file__).resolve().parent.parent

report_path = project_path / "data" / "reports"

report_path.mkdir(parents=True, exist_ok=True)


# STEP 2: List all dataset reports

report_files = {

    # Warehouse and shipment reports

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

    # Driver master reports

    "Driver Master Summary": "driver_master_summary.csv",
    "Driver Experience": "driver_experience_report.csv",
    "Top Rated Drivers": "top_rated_drivers.csv",

    # Vehicle master reports

    "Vehicle Master Summary": "vehicle_master_summary.csv",
    "Vehicle Type Analysis": "vehicle_type_report.csv",
    "Vehicle Status Analysis": "vehicle_status_report.csv",
    "Vehicle Fuel Analysis": "vehicle_fuel_report.csv",
    "Top Capacity Vehicles": "top_capacity_vehicles.csv",

    # Route master reports

    "Route Master Summary": "route_master_summary.csv",
    "Route Type Analysis": "route_type_report.csv",
    "Route Origin Analysis": "route_origin_report.csv",
    "Route Destination Analysis": "route_destination_report.csv",
    "Longest Routes": "top_longest_routes.csv",

    # Delivery master reports

    "Delivery Master Summary": "delivery_master_summary.csv",
    "Delivery Status Analysis": "delivery_status_report.csv",
    "Monthly Delivery Analysis": "monthly_delivery_report.csv",
    "Top Delayed Deliveries": "top_delayed_deliveries.csv",

    # Feedback master reports

    "Feedback Master Summary": "feedback_master_summary.csv",
    "Feedback Rating Analysis": "feedback_rating_report.csv",
    "Feedback Comment Analysis": "feedback_comment_report.csv",
    "Monthly Feedback Analysis": "monthly_feedback_report.csv"
}


# STEP 3: Create Excel file

final_file = report_path / "LogiTrack_Final_Report.xlsx"

added_count = 0

missing_files = []

with pd.ExcelWriter(
    final_file,
    engine="openpyxl"
) as writer:

    for sheet_name, file_name in report_files.items():

        file_path = report_path / file_name

        if file_path.exists():

            df = pd.read_csv(file_path)

            df.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False
            )

            print(sheet_name, "Added")

            added_count += 1

        else:

            print("MISSING:", file_name)

            missing_files.append(file_name)


# STEP 4: Verify Excel report

workbook = load_workbook(
    final_file,
    read_only=True
)

print("\n===== FINAL PROJECT REPORT =====")

print("Total Excel Sheets:", len(workbook.sheetnames))

print("\n===== ALL EXCEL SHEETS =====")

for sheet in workbook.sheetnames:
    print(sheet)

workbook.close()


# STEP 5: Final summary

print("\nTotal Expected Reports:", len(report_files))

print("Reports Added:", added_count)

print("Reports Missing:", len(missing_files))

print("\nFINAL EXCEL REPORT CREATED!")
print("File Location:", final_file)