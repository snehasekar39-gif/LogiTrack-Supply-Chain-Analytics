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

    print("===== DRIVER PERFORMANCE ANALYSIS =====")

    driver_report = df.groupby("driver_id").agg(
        total_shipments=("shipment_id", "count"),
        total_weight=("weight_kg", "sum"),
        average_weight=("weight_kg", "mean")
    ).reset_index()

    print(driver_report)

    driver_report.to_csv(
        report_path / "driver_performance_report.csv",
        index=False
    )

    top_drivers = driver_report.sort_values(
        by="total_shipments",
        ascending=False
    ).head(10)

    print("\n===== TOP 10 DRIVERS =====")
    print(top_drivers)

    plt.figure(figsize=(10, 5))

    plt.bar(
        top_drivers["driver_id"].astype(str),
        top_drivers["total_shipments"]
    )

    plt.title("Top 10 Drivers by Shipments")
    plt.xlabel("Driver ID")
    plt.ylabel("Total Shipments")

    plt.tight_layout()

    plt.savefig(report_path / "driver_performance_graph.png")

    plt.show()

    print("\nDRIVER ANALYSIS COMPLETED!")