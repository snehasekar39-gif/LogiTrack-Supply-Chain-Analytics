import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

clean_path = Path("../data/cleaned")
report_path = Path("../data/reports")

report_path.mkdir(parents=True, exist_ok=True)

files = list(clean_path.glob("*shipment*_cleaned.csv"))

if not files:
    print("Shipment dataset not found!")

else:
    df = pd.read_csv(files[0])

    df["shipment_dt"] = pd.to_datetime(df["shipment_dt"])

    print("===== SHIPMENT SUMMARY =====")

    print("Total Shipments:", df["shipment_id"].count())
    print("Total Weight:", df["weight_kg"].sum())
    print("Average Weight:", df["weight_kg"].mean())
    print("Maximum Weight:", df["weight_kg"].max())
    print("Minimum Weight:", df["weight_kg"].min())

    print("\n===== PRIORITY ANALYSIS =====")

    priority_report = df.groupby("priority").agg(
        shipment_count=("shipment_id", "count"),
        total_weight=("weight_kg", "sum"),
        average_weight=("weight_kg", "mean")
    ).reset_index()

    print(priority_report)

    priority_report.to_csv(
        report_path / "shipment_priority_report.csv",
        index=False
    )

    print("\n===== WAREHOUSE SHIPMENT ANALYSIS =====")

    warehouse_report = df.groupby("warehouse_id").agg(
        total_shipments=("shipment_id", "count"),
        total_weight=("weight_kg", "sum")
    ).reset_index()

    print(warehouse_report)

    warehouse_report.to_csv(
        report_path / "shipment_warehouse_report.csv",
        index=False
    )

    print("\n===== MONTHLY SHIPMENT ANALYSIS =====")

    df["month"] = df["shipment_dt"].dt.to_period("M").astype(str)

    monthly_report = df.groupby("month").agg(
        total_shipments=("shipment_id", "count"),
        total_weight=("weight_kg", "sum")
    ).reset_index()

    print(monthly_report)

    monthly_report.to_csv(
        report_path / "monthly_shipment_report.csv",
        index=False
    )

    plt.figure(figsize=(10, 5))

    plt.bar(
        monthly_report["month"],
        monthly_report["total_shipments"]
    )

    plt.title("Monthly Shipment Analysis")
    plt.xlabel("Month")
    plt.ylabel("Total Shipments")
    plt.xticks(rotation=90)

    plt.tight_layout()

    plt.savefig(report_path / "monthly_shipment_graph.png")

    plt.show()

    print("\nSHIPMENT ANALYSIS COMPLETED!")