import pandas as pd
from pathlib import Path

# Project folders

project_path = Path(__file__).resolve().parent.parent

clean_path = project_path / "data" / "cleaned"

report_path = project_path / "data" / "reports"

report_path.mkdir(parents=True, exist_ok=True)

# Find cleaned datasets

warehouse_files = list(
    clean_path.glob("*warehouse*_cleaned.csv")
)

shipment_files = list(
    clean_path.glob("*shipment*_cleaned.csv")
)

if not warehouse_files or not shipment_files:

    print("Required datasets not found!")

    print("Warehouse files:", warehouse_files)

    print("Shipment files:", shipment_files)

else:

    warehouse = pd.read_csv(warehouse_files[0])

    # Fix warehouse column names

    warehouse.columns = (
        warehouse.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    if "warehouse_capacity" in warehouse.columns:
        warehouse.rename(
            columns={"warehouse_capacity": "capacity"},
            inplace=True
        )

    shipment = pd.read_csv(shipment_files[0])

    print("Warehouse Columns:", warehouse.columns.tolist())
    # Create KPI summary

    kpi_report = pd.DataFrame({

        "KPI": [
            "Total Warehouses",
            "Total Warehouse Capacity",
            "Total Shipments",
            "Total Shipment Weight (kg)",
            "Average Shipment Weight (kg)",
            "Total Drivers",
            "Total Vehicles",
            "Total Routes",
            "High Priority Shipments"
        ],

        "Value": [
            warehouse["warehouse_id"].nunique(),
            warehouse["capacity"].sum(),
            shipment["shipment_id"].nunique(),
            shipment["weight_kg"].sum(),
            shipment["weight_kg"].mean(),
            shipment["driver_id"].nunique(),
            shipment["vehicle_id"].nunique(),
            shipment["route_id"].nunique(),
            (shipment["priority"] == "High").sum()
        ]

    })

    print("===== LOGITRACK KPI SUMMARY =====")

    print(kpi_report)

    kpi_report.to_csv(
        report_path / "kpi_summary.csv",
        index=False
    )

    print("\nKPI REPORT CREATED!")

    print(report_path / "kpi_summary.csv")