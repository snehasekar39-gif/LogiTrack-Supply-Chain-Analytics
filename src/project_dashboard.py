import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: Find project folders

project_path = Path(__file__).resolve().parent.parent

report_path = project_path / "data" / "reports"

report_path.mkdir(parents=True, exist_ok=True)


# STEP 2: Read report files

city_file = report_path / "city_report.csv"
monthly_file = report_path / "monthly_shipment_report.csv"
priority_file = report_path / "priority_analysis_report.csv"
driver_file = report_path / "driver_performance_report.csv"


# STEP 3: Create dashboard

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

fig.suptitle(
    "LogiTrack - Supply Chain & Logistics Dashboard",
    fontsize=16
)


# GRAPH 1: Warehouse Capacity by City

if city_file.exists():

    city = pd.read_csv(city_file)

    if {"city", "total_capacity"}.issubset(city.columns):

        top_cities = city.sort_values(
            "total_capacity",
            ascending=False
        ).head(10)

        axes[0, 0].bar(
            top_cities["city"],
            top_cities["total_capacity"]
        )

        axes[0, 0].set_title("Warehouse Capacity by City")
        axes[0, 0].set_xlabel("City")
        axes[0, 0].set_ylabel("Total Capacity")

        axes[0, 0].tick_params(
            axis="x",
            rotation=45
        )

    else:
        axes[0, 0].text(0.5, 0.5, "Required columns not found",
                        ha="center", va="center")

else:
    axes[0, 0].text(0.5, 0.5, "City report not found",
                    ha="center", va="center")


# GRAPH 2: Monthly Shipments

if monthly_file.exists():

    monthly = pd.read_csv(monthly_file)

    if {"month", "total_shipments"}.issubset(monthly.columns):

        axes[0, 1].plot(
            monthly["month"],
            monthly["total_shipments"],
            marker="o"
        )

        axes[0, 1].set_title("Monthly Shipment Trend")
        axes[0, 1].set_xlabel("Month")
        axes[0, 1].set_ylabel("Total Shipments")

        axes[0, 1].tick_params(
            axis="x",
            rotation=90
        )

    else:
        axes[0, 1].text(0.5, 0.5, "Required columns not found",
                        ha="center", va="center")

else:
    axes[0, 1].text(0.5, 0.5, "Monthly report not found",
                    ha="center", va="center")


# GRAPH 3: Shipment Priority Distribution

if priority_file.exists():

    priority = pd.read_csv(priority_file)

    if {"priority", "total_shipments"}.issubset(priority.columns):

        axes[1, 0].pie(
            priority["total_shipments"],
            labels=priority["priority"],
            autopct="%1.1f%%"
        )

        axes[1, 0].set_title("Shipment Priority Distribution")

    else:
        axes[1, 0].text(0.5, 0.5, "Required columns not found",
                        ha="center", va="center")

else:
    axes[1, 0].text(0.5, 0.5, "Priority report not found",
                    ha="center", va="center")


# GRAPH 4: Top 10 Drivers

if driver_file.exists():

    driver = pd.read_csv(driver_file)

    if {"driver_id", "total_shipments"}.issubset(driver.columns):

        top_drivers = driver.sort_values(
            "total_shipments",
            ascending=False
        ).head(10)

        axes[1, 1].bar(
            top_drivers["driver_id"].astype(str),
            top_drivers["total_shipments"]
        )

        axes[1, 1].set_title("Top 10 Drivers by Shipments")
        axes[1, 1].set_xlabel("Driver ID")
        axes[1, 1].set_ylabel("Total Shipments")

    else:
        axes[1, 1].text(0.5, 0.5, "Required columns not found",
                        ha="center", va="center")

else:
    axes[1, 1].text(0.5, 0.5, "Driver report not found",
                    ha="center", va="center")


# STEP 4: Adjust dashboard layout

plt.tight_layout(rect=[0, 0, 1, 0.96])


# STEP 5: Save dashboard

dashboard_file = report_path / "LogiTrack_Dashboard.png"

plt.savefig(
    dashboard_file,
    dpi=300
)

plt.show()

print("\nLOGITRACK DASHBOARD CREATED!")

print("Dashboard:", dashboard_file)