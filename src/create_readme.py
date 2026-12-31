from pathlib import Path

# STEP 1: Find project folders

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"
report_path = project_path / "data" / "reports"

# STEP 2: Get dataset names

if raw_path.exists():

    datasets = sorted([
        file.name
        for file in raw_path.glob("*.csv")
    ])

else:
    datasets = []

# STEP 3: Get generated report names

if report_path.exists():

    reports = sorted([
        file.name
        for file in report_path.iterdir()
        if file.is_file()
    ])

else:
    reports = []

# STEP 4: Create README content

readme_content = [
    "# LogiTrack - Supply Chain & Logistics Performance Analytics",

    "",
    "## 1. Project Overview",

    "LogiTrack is a data analytics project focused on warehouse capacity and shipment operations.",

    "",
    "## 2. Project Objectives",

    "- Analyse warehouse capacity.",
    "- Study shipment volume and shipment weight.",
    "- Analyse driver and vehicle shipment counts.",
    "- Analyse route-wise shipment activity.",
    "- Understand shipment priority distribution.",
    "- Generate reports and visualizations.",

    "",
    "## 3. Technologies Used",

    "- Python",
    "- Pandas",
    "- Matplotlib",
    "- Excel",
    "- OpenPyXL",

    "",
    "## 4. Raw Datasets"
]

# Add actual dataset names

if datasets:

    for dataset in datasets:
        readme_content.append(f"- {dataset}")

else:
    readme_content.append("- No CSV datasets found.")

# Add workflow

readme_content.extend([
    "",
    "## 5. Project Workflow",

    "1. Data inspection",
    "2. Data cleaning",
    "3. Data analysis",
    "4. Graph generation",
    "5. Report creation",
    "6. KPI summary",
    "7. Project findings",
    "8. Final Excel report",

    "",
    "## 6. Generated Reports"
])

# Add actual report names

if reports:

    for report in reports:
        readme_content.append(f"- {report}")

else:
    readme_content.append("- No reports found.")

# Add limitation

readme_content.extend([
    "",
    "## 7. Project Limitation",

    "The available shipment dataset does not contain actual delivery dates, expected delivery dates or delivery status.",

    "Therefore, on-time delivery percentage and delivery delay analysis cannot be calculated from this dataset.",

    "",
    "## 8. Conclusion",

    "This project demonstrates data cleaning, data analysis, grouping, reporting and visualization using Python.",

    "The generated reports help understand warehouse capacity and shipment operations."
])

# STEP 5: Save README file

readme_file = project_path / "README.md"

readme_file.write_text(
    "\n".join(readme_content),
    encoding="utf-8"
)

print("README FILE CREATED SUCCESSFULLY!")

print("File Location:", readme_file)