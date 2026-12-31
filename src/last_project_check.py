from pathlib import Path

# STEP 1: Find project folders

project_path = Path(__file__).resolve().parent.parent

clean_path = project_path / "data" / "cleaned"
report_path = project_path / "data" / "reports"

# STEP 2: Check shipment cleaned dataset

shipment_files = list(
    clean_path.glob("*shipment*_cleaned.csv")
)

print("===== SHIPMENT DATASET CHECK =====")

if shipment_files:
    for file in shipment_files:
        print("FOUND:", file.name)
else:
    print("SHIPMENT CLEANED DATASET NOT FOUND!")

# STEP 3: Check project conclusion

conclusion_file = report_path / "project_conclusion.txt"

print("\n===== PROJECT CONCLUSION CHECK =====")

if conclusion_file.exists():
    print("PROJECT CONCLUSION FOUND!")
else:
    print("PROJECT CONCLUSION NOT FOUND!")

# STEP 4: Final result

if shipment_files and conclusion_file.exists():
    print("\nALL FINAL FILE CHECKS PASSED!")
else:
    print("\nSOME FINAL FILES ARE MISSING!")