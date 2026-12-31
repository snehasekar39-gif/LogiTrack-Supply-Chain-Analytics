import pandas as pd
from pathlib import Path

report_path = Path("../data/reports")

findings = []

# STEP 1: Warehouse findings

warehouse = pd.read_csv(
    report_path / "warehouse_summary.csv"
)

city = pd.read_csv(
    report_path / "city_report.csv"
)

top_city = city.sort_values(
    "total_capacity",
    ascending=False
).iloc[0]

findings.append({
    "Category": "Warehouse",
    "Finding": "City with highest warehouse capacity",
    "Value": top_city["city"],
    "Metric": top_city["total_capacity"]
})

# STEP 2: Shipment findings

monthly = pd.read_csv(
    report_path / "monthly_shipment_report.csv"
)

top_month = monthly.sort_values(
    "total_shipments",
    ascending=False
).iloc[0]

findings.append({
    "Category": "Shipment",
    "Finding": "Month with highest shipments",
    "Value": top_month["month"],
    "Metric": top_month["total_shipments"]
})

# STEP 3: Driver findings

driver = pd.read_csv(
    report_path / "driver_performance_report.csv"
)

top_driver = driver.sort_values(
    "total_shipments",
    ascending=False
).iloc[0]

findings.append({
    "Category": "Driver",
    "Finding": "Driver with highest shipments",
    "Value": top_driver["driver_id"],
    "Metric": top_driver["total_shipments"]
})

# STEP 4: Vehicle findings

vehicle = pd.read_csv(
    report_path / "vehicle_performance_report.csv"
)

top_vehicle = vehicle.sort_values(
    "total_shipments",
    ascending=False
).iloc[0]

findings.append({
    "Category": "Vehicle",
    "Finding": "Vehicle with highest shipments",
    "Value": top_vehicle["vehicle_id"],
    "Metric": top_vehicle["total_shipments"]
})

# STEP 5: Route findings

route = pd.read_csv(
    report_path / "route_performance_report.csv"
)

top_route = route.sort_values(
    "total_shipments",
    ascending=False
).iloc[0]

findings.append({
    "Category": "Route",
    "Finding": "Route with highest shipments",
    "Value": top_route["route_id"],
    "Metric": top_route["total_shipments"]
})

# STEP 6: Priority findings

priority = pd.read_csv(
    report_path / "priority_analysis_report.csv"
)

top_priority = priority.sort_values(
    "total_shipments",
    ascending=False
).iloc[0]

findings.append({
    "Category": "Priority",
    "Finding": "Most common shipment priority",
    "Value": top_priority["priority"],
    "Metric": top_priority["total_shipments"]
})

# STEP 7: Create final findings report

findings_report = pd.DataFrame(findings)

print("===== PROJECT FINDINGS =====")

print(findings_report)

findings_report.to_csv(
    report_path / "project_findings.csv",
    index=False
)

print("PROJECT FINDINGS CREATED!")