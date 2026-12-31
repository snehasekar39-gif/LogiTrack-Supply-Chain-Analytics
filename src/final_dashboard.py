import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: Find project folders

project_path = Path(__file__).resolve().parent.parent

report_path = project_path / "data" / "reports"

# STEP 2: Create dashboard layout

fig, axes = plt.subplots(4, 2, figsize=(16, 20))

fig.suptitle(
    "LOGITRACK - SUPPLY CHAIN & LOGISTICS DASHBOARD",
    fontsize=18
)

# Function to read report safely

def read_report(file_name):

    file_path = report_path / file_name

    if file_path.exists():
        return pd.read_csv(file_path)

    return None


# GRAPH 1: Warehouse Analysis

city = read_report("city_report.csv")

if city is not None and {"city", "total_capacity"}.issubset(city.columns):

    top_cities = city.sort_values(
        "total_capacity",
        ascending=False
    ).head(10)

    axes[0, 0].bar(
        top_cities["city"],
        top_cities["total_capacity"]
    )

    axes[0, 0].set_title("Warehouse Capacity by City")
    axes[0, 0].tick_params(axis="x", rotation=45)

else:
    axes[0, 0].text(0.5, 0.5, "Warehouse Report Not Found",
                    ha="center", va="center")


# GRAPH 2: Shipment Analysis

monthly = read_report("monthly_shipment_report.csv")

if monthly is not None and {"month", "total_shipments"}.issubset(monthly.columns):

    axes[0, 1].plot(
        monthly["month"],
        monthly["total_shipments"],
        marker="o"
    )

    axes[0, 1].set_title("Monthly Shipment Trend")
    axes[0, 1].tick_params(axis="x", rotation=90)

else:
    axes[0, 1].text(0.5, 0.5, "Shipment Report Not Found",
                    ha="center", va="center")


# GRAPH 3: Driver Analysis

driver = read_report("driver_experience_report.csv")

if driver is not None and {"experience", "driver_count"}.issubset(driver.columns):

    axes[1, 0].bar(
        driver["experience"],
        driver["driver_count"]
    )

    axes[1, 0].set_title("Drivers by Experience")
    axes[1, 0].set_xlabel("Experience (Years)")
    axes[1, 0].set_ylabel("Number of Drivers")

else:
    axes[1, 0].text(0.5, 0.5, "Driver Report Not Found",
                    ha="center", va="center")


# GRAPH 4: Vehicle Analysis

vehicle = read_report("vehicle_type_report.csv")

if vehicle is not None and {"vehicle_type", "total_vehicles"}.issubset(vehicle.columns):

    axes[1, 1].bar(
        vehicle["vehicle_type"],
        vehicle["total_vehicles"]
    )

    axes[1, 1].set_title("Vehicles by Type")
    axes[1, 1].set_ylabel("Number of Vehicles")

else:
    axes[1, 1].text(0.5, 0.5, "Vehicle Report Not Found",
                    ha="center", va="center")


# GRAPH 5: Route Analysis

route = read_report("route_type_report.csv")

if route is not None and {"route_type", "total_routes"}.issubset(route.columns):

    axes[2, 0].bar(
        route["route_type"],
        route["total_routes"]
    )

    axes[2, 0].set_title("Routes by Type")
    axes[2, 0].set_ylabel("Number of Routes")

else:
    axes[2, 0].text(0.5, 0.5, "Route Report Not Found",
                    ha="center", va="center")


# GRAPH 6: Delivery Analysis

delivery = read_report("delivery_status_report.csv")

if delivery is not None and {"status", "total_deliveries"}.issubset(delivery.columns):

    axes[2, 1].pie(
        delivery["total_deliveries"],
        labels=delivery["status"],
        autopct="%1.1f%%"
    )

    axes[2, 1].set_title("Delivery Status Distribution")

else:
    axes[2, 1].text(0.5, 0.5, "Delivery Report Not Found",
                    ha="center", va="center")


# GRAPH 7: Feedback Analysis

feedback = read_report("feedback_rating_report.csv")

if feedback is not None and {"rating", "total_feedback"}.issubset(feedback.columns):

    axes[3, 0].bar(
        feedback["rating"].astype(str),
        feedback["total_feedback"]
    )

    axes[3, 0].set_title("Customer Rating Distribution")
    axes[3, 0].set_xlabel("Customer Rating")
    axes[3, 0].set_ylabel("Number of Feedback")

else:
    axes[3, 0].text(0.5, 0.5, "Feedback Report Not Found",
                    ha="center", va="center")


# Hide unused graph area

axes[3, 1].axis("off")

# STEP 3: Adjust dashboard

plt.tight_layout(rect=[0, 0, 1, 0.97])

# STEP 4: Save dashboard

dashboard_file = report_path / "LogiTrack_Final_Dashboard.png"

plt.savefig(
    dashboard_file,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nFINAL LOGITRACK DASHBOARD CREATED!")

print("Dashboard Location:", dashboard_file)