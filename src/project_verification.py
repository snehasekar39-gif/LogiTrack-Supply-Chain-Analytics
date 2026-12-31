from pathlib import Path
from openpyxl import load_workbook

# STEP 1: Find project folder

project_path = Path(__file__).resolve().parent.parent

report_path = project_path / "data" / "reports"

# STEP 2: List expected output files

expected_files = [

    "warehouse_summary.csv",
    "city_report.csv",
    "state_report.csv",
    "top_warehouses.csv",
    "capacity_report.csv",

    "all_dataset_summary.csv",

    "shipment_priority_report.csv",
    "shipment_warehouse_report.csv",
    "monthly_shipment_report.csv",

    "driver_performance_report.csv",
    "vehicle_performance_report.csv",
    "route_performance_report.csv",

    "priority_analysis_report.csv",
    "kpi_summary.csv",
    "project_findings.csv",

    "project_conclusion.txt",

    "monthly_shipment_graph.png",
    "driver_performance_graph.png",
    "vehicle_performance_graph.png",
    "route_performance_graph.png",
    "priority_bar_graph.png",
    "priority_pie_chart.png",

    "LogiTrack_Dashboard.png",
    "LogiTrack_Final_Report.xlsx"
]

# STEP 3: Check files

print("===== LOGITRACK PROJECT VERIFICATION =====")

existing_count = 0
missing_count = 0

for file_name in expected_files:

    file_path = report_path / file_name

    if file_path.exists():

        print("FOUND:", file_name)

        existing_count += 1

    else:

        print("MISSING:", file_name)

        missing_count += 1

# STEP 4: Summary

print("\n===== VERIFICATION SUMMARY =====")

print("Total Expected Files:", len(expected_files))

print("Files Found:", existing_count)

print("Files Missing:", missing_count)

# STEP 5: Check Excel sheets

excel_file = report_path / "LogiTrack_Final_Report.xlsx"

if excel_file.exists():

    workbook = load_workbook(excel_file, read_only=True)

    print("\n===== EXCEL SHEETS =====")

    for sheet in workbook.sheetnames:

        print(sheet)

    print("Total Excel Sheets:", len(workbook.sheetnames))

    workbook.close()

# STEP 6: Final status

if missing_count == 0:

    print("\nALL EXPECTED FILES ARE AVAILABLE!")

else:

    print("\nSOME FILES ARE STILL MISSING.")

print("\nPROJECT VERIFICATION COMPLETED!")