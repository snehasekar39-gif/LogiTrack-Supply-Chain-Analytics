from pathlib import Path
from openpyxl import load_workbook

# Find Excel file

project_path = Path(__file__).resolve().parent.parent

excel_file = (
    project_path
    / "data"
    / "reports"
    / "LogiTrack_Final_Report.xlsx"
)

# Check Excel file

if excel_file.exists():

    workbook = load_workbook(
        excel_file,
        read_only=True
    )

    print("EXCEL REPORT OPENED SUCCESSFULLY!")

    print("Total Excel Sheets:", len(workbook.sheetnames))

    print("\n===== SHEET NAMES =====")

    for sheet in workbook.sheetnames:
        print(sheet)

    workbook.close()

else:
    print("Excel report not found!")