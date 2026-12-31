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


# STEP 2: Read delivery dataset

file_path = raw_path / "logitrack_deliveries_expanded.csv"

df = pd.read_csv(file_path)


# STEP 3: Clean column names

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
)


# STEP 4: Convert data types

df["actual_dt"] = pd.to_datetime(
    df["actual_dt"],
    errors="coerce"
)

df["delay_hours"] = pd.to_numeric(
    df["delay_hours"],
    errors="coerce"
)

df["status"] = df["status"].str.strip().str.title()


# STEP 5: Check data quality

print("===== DELIVERY DATA CLEANING =====")

print("Total Records:", df.shape[0])

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())


# STEP 6: Remove duplicates and invalid records

df = df.drop_duplicates()

df = df.dropna(
    subset=[
        "delivery_id",
        "shipment_id",
        "actual_dt",
        "status",
        "delay_hours"
    ]
)


# STEP 7: Save cleaned dataset

df.to_csv(
    clean_path / "deliveries_cleaned.csv",
    index=False
)


# STEP 8: Delivery summary

print("\n===== DELIVERY SUMMARY =====")

delivery_summary = pd.DataFrame({

    "Metric": [
        "Total Deliveries",
        "Unique Shipments",
        "Delivered Count",
        "Delayed Count",
        "Total Delay Hours",
        "Average Delay Hours",
        "Maximum Delay Hours"
    ],

    "Value": [
        df["delivery_id"].nunique(),
        df["shipment_id"].nunique(),
        (df["status"] == "Delivered").sum(),
        (df["status"] == "Delayed").sum(),
        df["delay_hours"].sum(),
        df["delay_hours"].mean(),
        df["delay_hours"].max()
    ]

})

print(delivery_summary)

delivery_summary.to_csv(
    report_path / "delivery_master_summary.csv",
    index=False
)


# STEP 9: Delivery status analysis

print("\n===== DELIVERY STATUS ANALYSIS =====")

status_report = df.groupby("status").agg(
    total_deliveries=("delivery_id", "count"),
    average_delay_hours=("delay_hours", "mean"),
    total_delay_hours=("delay_hours", "sum")
).reset_index()

status_report["percentage"] = (
    status_report["total_deliveries"] / len(df) * 100
)

print(status_report)

status_report.to_csv(
    report_path / "delivery_status_report.csv",
    index=False
)


# STEP 10: Monthly delivery analysis

print("\n===== MONTHLY DELIVERY ANALYSIS =====")

df["month"] = df["actual_dt"].dt.to_period("M").astype(str)

df["is_delayed"] = (
    df["status"] == "Delayed"
)

monthly_report = df.groupby("month").agg(
    total_deliveries=("delivery_id", "count"),
    delayed_deliveries=("is_delayed", "sum"),
    total_delay_hours=("delay_hours", "sum"),
    average_delay_hours=("delay_hours", "mean")
).reset_index()

print(monthly_report)

monthly_report.to_csv(
    report_path / "monthly_delivery_report.csv",
    index=False
)


# STEP 11: Top 10 delayed deliveries

print("\n===== TOP 10 DELAYED DELIVERIES =====")

top_delays = df.sort_values(
    by="delay_hours",
    ascending=False
).head(10)

print(
    top_delays[
        [
            "delivery_id",
            "shipment_id",
            "status",
            "delay_hours"
        ]
    ]
)

top_delays.to_csv(
    report_path / "top_delayed_deliveries.csv",
    index=False
)


# STEP 12: Delivery status graph

plt.figure(figsize=(7, 5))

plt.pie(
    status_report["total_deliveries"],
    labels=status_report["status"],
    autopct="%1.1f%%"
)

plt.title("Delivery Status Distribution")

plt.savefig(
    report_path / "delivery_status_graph.png"
)

plt.show()


# STEP 13: Monthly delivery graph

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_report["month"],
    monthly_report["total_deliveries"],
    marker="o"
)

plt.title("Monthly Delivery Trend")
plt.xlabel("Month")
plt.ylabel("Total Deliveries")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig(
    report_path / "monthly_delivery_graph.png"
)

plt.show()


# STEP 14: Average delay graph

plt.figure(figsize=(10, 5))

plt.bar(
    monthly_report["month"],
    monthly_report["average_delay_hours"]
)

plt.title("Monthly Average Delivery Delay")
plt.xlabel("Month")
plt.ylabel("Average Delay Hours")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig(
    report_path / "monthly_delivery_delay_graph.png"
)

plt.show()


# STEP 15: Final message

print("\nDELIVERY MASTER ANALYSIS COMPLETED!")