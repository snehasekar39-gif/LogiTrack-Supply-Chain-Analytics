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

    print("===== VEHICLE PERFORMANCE ANALYSIS =====")

    vehicle_report = df.groupby("vehicle_id").agg(
        total_shipments=("shipment_id", "count"),
        total_weight=("weight_kg", "sum"),
        average_weight=("weight_kg", "mean")
    ).reset_index()

    print(vehicle_report)

    vehicle_report.to_csv(
        report_path / "vehicle_performance_report.csv",
        index=False
    )

    top_vehicles = vehicle_report.sort_values(
        by="total_shipments",
        ascending=False
    ).head(10)

    print("\n===== TOP 10 VEHICLES =====")
    print(top_vehicles)

    plt.figure(figsize=(10, 5))

    plt.bar(
        top_vehicles["vehicle_id"].astype(str),
        top_vehicles["total_shipments"]
    )

    plt.title("Top 10 Vehicles by Shipments")
    plt.xlabel("Vehicle ID")
    plt.ylabel("Total Shipments")

    plt.tight_layout()

    plt.savefig(report_path / "vehicle_performance_graph.png")

    plt.show()

    print("\nVEHICLE ANALYSIS COMPLETED!")