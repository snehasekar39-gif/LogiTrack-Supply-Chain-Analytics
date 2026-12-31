import pandas as pd
from pathlib import Path

report_path = Path("../data/reports")

# STEP 1: Read reports

kpi = pd.read_csv(
    report_path / "kpi_summary.csv"
)

findings = pd.read_csv(
    report_path / "project_findings.csv"
)

# STEP 2: Create conclusion

conclusion = [
    "PROJECT TITLE: Supply Chain & Logistics Performance Analytics",

    "OBJECTIVE: Analyse warehouse capacity and shipment operations.",

    "The project uses Python, Pandas and Matplotlib.",

    "Warehouse capacity and shipment workload were analysed.",

    "Driver, vehicle and route shipment counts were calculated.",

    "Shipment priority distribution was identified.",

    "CSV reports and graphical visualisations were created.",

    "Actual delivery delays and on-time performance cannot be measured without delivery dates."
]

# STEP 3: Display conclusion

print("===== PROJECT CONCLUSION =====")

for point in conclusion:
    print(point)

print("\n===== KEY FINDINGS =====")

print(findings)

# STEP 4: Save conclusion

with open(
    report_path / "project_conclusion.txt",
    "w",
    encoding="utf-8"
) as file:

    for point in conclusion:
        file.write(point + "\n")

    file.write("\nKEY FINDINGS\n")

    file.write(
        findings.to_string(index=False)
    )

print("\nPROJECT CONCLUSION CREATED!")