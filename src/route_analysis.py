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

    print("===== ROUTE PERFORMANCE ANALYSIS =====")

    route_report = df.groupby("route_id").agg(
        total_shipments=("shipment_id", "count"),
        total_weight=("weight_kg", "sum"),
        average_weight=("weight_kg", "mean")
    ).reset_index()

    print(route_report)

    route_report.to_csv(
        report_path / "route_performance_report.csv",
        index=False
    )

    top_routes = route_report.sort_values(
        by="total_shipments",
        ascending=False
    ).head(10)

    print("\n===== TOP 10 ROUTES =====")
    print(top_routes)

    plt.figure(figsize=(10, 5))

    plt.bar(
        top_routes["route_id"].astype(str),
        top_routes["total_shipments"]
    )

    plt.title("Top 10 Routes by Shipments")
    plt.xlabel("Route ID")
    plt.ylabel("Total Shipments")

    plt.tight_layout()

    plt.savefig(report_path / "route_performance_graph.png")

    plt.show()

    print("\nROUTE ANALYSIS COMPLETED!")