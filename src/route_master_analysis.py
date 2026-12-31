import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: Find project folders

project_path = Path(__file__).resolve().parent.parent

raw_path = project_path / "data" / "raw"
clean_path = project_path / "data" / "cleaned"
report_path = project_path / "data" / "reports"

clean_path.mkdir(parents=True, exist_ok=True)
report_path.mkdir(parents=True, exist_ok=True)


# STEP 2: Read route dataset

file_path = raw_path / "logitrack_routes_expanded.csv"

df = pd.read_csv(file_path)


# STEP 3: Clean column names

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
)


# STEP 4: Clean data

df["origin_city"] = df["origin_city"].str.strip()

df["dest_city"] = df["dest_city"].str.strip()

df["route_type"] = df["route_type"].str.strip()

df["distance_km"] = pd.to_numeric(
    df["distance_km"],
    errors="coerce"
)


# STEP 5: Check data quality

print("===== ROUTE DATA CLEANING =====")

print("Total Records Before Cleaning:", df.shape[0])

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())


# STEP 6: Remove duplicates and invalid records

df = df.drop_duplicates()

df = df.dropna(
    subset=[
        "route_id",
        "origin_city",
        "dest_city",
        "distance_km",
        "route_type"
    ]
)


# STEP 7: Save cleaned dataset

df.to_csv(
    clean_path / "routes_cleaned.csv",
    index=False
)


# STEP 8: Route summary

print("\n===== ROUTE SUMMARY =====")

route_summary = pd.DataFrame({

    "Metric": [
        "Total Routes",
        "Total Origin Cities",
        "Total Destination Cities",
        "Total Listed Route Distance (km)",
        "Average Route Distance (km)",
        "Maximum Route Distance (km)",
        "Minimum Route Distance (km)"
    ],

    "Value": [
        df["route_id"].nunique(),
        df["origin_city"].nunique(),
        df["dest_city"].nunique(),
        df["distance_km"].sum(),
        df["distance_km"].mean(),
        df["distance_km"].max(),
        df["distance_km"].min()
    ]

})

print(route_summary)

route_summary.to_csv(
    report_path / "route_master_summary.csv",
    index=False
)


# STEP 9: Route type analysis

print("\n===== ROUTE TYPE ANALYSIS =====")

route_type_report = df.groupby("route_type").agg(
    total_routes=("route_id", "count"),
    average_distance=("distance_km", "mean"),
    total_distance=("distance_km", "sum")
).reset_index()

print(route_type_report)

route_type_report.to_csv(
    report_path / "route_type_report.csv",
    index=False
)


# STEP 10: Origin city analysis

print("\n===== ORIGIN CITY ANALYSIS =====")

origin_report = df.groupby("origin_city").agg(
    total_routes=("route_id", "count"),
    average_distance=("distance_km", "mean")
).reset_index()

print(origin_report)

origin_report.to_csv(
    report_path / "route_origin_report.csv",
    index=False
)


# STEP 11: Destination city analysis

print("\n===== DESTINATION CITY ANALYSIS =====")

destination_report = df.groupby("dest_city").agg(
    total_routes=("route_id", "count"),
    average_distance=("distance_km", "mean")
).reset_index()

print(destination_report)

destination_report.to_csv(
    report_path / "route_destination_report.csv",
    index=False
)


# STEP 12: Top 10 longest routes

print("\n===== TOP 10 LONGEST ROUTES =====")

top_routes = df.sort_values(
    by="distance_km",
    ascending=False
).head(10)

print(
    top_routes[
        [
            "route_id",
            "origin_city",
            "dest_city",
            "distance_km",
            "route_type"
        ]
    ]
)

top_routes.to_csv(
    report_path / "top_longest_routes.csv",
    index=False
)


# STEP 13: Route type graph

plt.figure(figsize=(8, 5))

plt.bar(
    route_type_report["route_type"],
    route_type_report["total_routes"]
)

plt.title("Routes by Route Type")
plt.xlabel("Route Type")
plt.ylabel("Number of Routes")

plt.tight_layout()

plt.savefig(
    report_path / "route_type_graph.png"
)

plt.show()


# STEP 14: Longest routes graph

plt.figure(figsize=(10, 5))

route_labels = (
    top_routes["origin_city"]
    + " - "
    + top_routes["dest_city"]
)

plt.bar(
    route_labels,
    top_routes["distance_km"]
)

plt.title("Top 10 Longest Routes")
plt.xlabel("Routes")
plt.ylabel("Distance (km)")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig(
    report_path / "top_longest_routes_graph.png"
)

plt.show()


# STEP 15: Route distance distribution

plt.figure(figsize=(8, 5))

plt.hist(
    df["distance_km"],
    bins=10
)

plt.title("Route Distance Distribution")
plt.xlabel("Distance (km)")
plt.ylabel("Number of Routes")

plt.tight_layout()

plt.savefig(
    report_path / "route_distance_distribution.png"
)

plt.show()


# STEP 16: Final message

print("\nROUTE MASTER ANALYSIS COMPLETED!")