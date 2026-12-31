
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# STEP 1: PROJECT FOLDER
# ==========================================

PROJECT_PATH = Path(__file__).resolve().parent
CLEAN_PATH = PROJECT_PATH / "data" / "cleaned"


# ==========================================
# STEP 2: PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="LogiTrack Dashboard",
    page_icon="🚚",
    layout="wide"
)


# ==========================================
# STEP 3: LOAD DATASETS
# ==========================================

@st.cache_data
def read_csv_file(file_path):
    return pd.read_csv(file_path)


def load_dataset(file_name):

    file_path = CLEAN_PATH / file_name

    if not file_path.exists():
        st.warning(f"Dataset not found: {file_name}")
        return pd.DataFrame()

    try:

        df = read_csv_file(str(file_path))

        df.columns = [
            str(col).strip().lower().replace(" ", "_")
            for col in df.columns
        ]

        # Remove extra spaces from text values
        for col in df.select_dtypes(include=["object"]).columns:
            df[col] = df[col].apply(
                lambda value: value.strip()
                if isinstance(value, str) else value
            )

        return df

    except Exception as error:

        st.error(f"Error loading {file_name}: {error}")
        return pd.DataFrame()


warehouse = load_dataset("warehouses_cleaned.csv")

shipment = load_dataset(
    "logitrack_shipments_expanded_cleaned.csv"
)

driver = load_dataset("drivers_cleaned.csv")

vehicle = load_dataset("vehicles_cleaned.csv")

route = load_dataset("routes_cleaned.csv")

delivery = load_dataset("deliveries_cleaned.csv")

feedback = load_dataset("feedback_cleaned.csv")


# ==========================================
# STEP 4: STANDARDIZE COLUMNS
# ==========================================

if not warehouse.empty:

    if "warehouse_capacity" in warehouse.columns:

        warehouse = warehouse.rename(
            columns={"warehouse_capacity": "capacity"}
        )


# Convert date columns

def convert_date(df, possible_columns):

    for col in possible_columns:

        if col in df.columns:

            df[col] = pd.to_datetime(
                df[col],
                errors="coerce"
            )

    return df


shipment = convert_date(
    shipment,
    ["shipment_dt", "shipment_date", "created_at"]
)

driver = convert_date(
    driver,
    ["join_date"]
)

delivery = convert_date(
    delivery,
    ["actual_dt"]
)

feedback = convert_date(
    feedback,
    ["feedback_dt"]
)


# ==========================================
# STEP 5: HELPER FUNCTIONS
# ==========================================

def get_column(df, possible_columns):

    for col in possible_columns:

        if col in df.columns:
            return col

    return None


def normalize_key(value):

    if pd.isna(value):
        return None

    try:

        number = float(value)

        if number.is_integer():
            return str(int(number))

    except (ValueError, TypeError):
        pass

    return str(value).strip().casefold()


def filter_by_keys(df, column, values):

    if df.empty or column not in df.columns:
        return df.copy()

    keys = {
        normalize_key(value)
        for value in values
        if pd.notna(value)
    }

    return df[
        df[column].apply(normalize_key).isin(keys)
    ].copy()


def show_chart(fig, chart_key):

    st.plotly_chart(
        fig,
        width="stretch",
        key=chart_key,
        config={
            "displayModeBar": True,
            "scrollZoom": True,
            "displaylogo": False,
            "responsive": True
        }
    )


def show_table(df):

    st.dataframe(
        df,
        hide_index=True,
        width="stretch"
    )


def unique_count(df, column):

    if df.empty or column not in df.columns:
        return 0

    return df[column].nunique()


def get_date_column(df, possible_columns):

    for col in possible_columns:

        if col in df.columns:
            return col

    return None


# ==========================================
# STEP 6: DASHBOARD TITLE
# ==========================================

st.title("🚚 LogiTrack")

st.subheader(
    "Supply Chain & Logistics Performance Analytics"
)

st.caption(
    "Interactive dashboard covering seven datasets."
)

st.divider()


# ==========================================
# STEP 7: FILTER OPTIONS
# ==========================================

cities = (
    sorted(
        warehouse["city"]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
    )
    if "city" in warehouse.columns else []
)

priorities = (
    sorted(
        shipment["priority"]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
    )
    if "priority" in shipment.columns else []
)

statuses = (
    sorted(
        delivery["status"]
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
    )
    if "status" in delivery.columns else []
)

ratings = (
    sorted(
        feedback["rating"].dropna().unique().tolist()
    )
    if "rating" in feedback.columns else []
)


# ==========================================
# STEP 8: SESSION STATE
# ==========================================

DEFAULT_FILTERS = {
    "city": "All",
    "priority": "All",
    "status": "All",
    "rating": "All"
}

if "applied_filters" not in st.session_state:

    st.session_state["applied_filters"] = (
        DEFAULT_FILTERS.copy()
    )


# ==========================================
# STEP 9: SIDEBAR FILTER FORM
# ==========================================

st.sidebar.title("Dashboard Filters")

current_filters = st.session_state["applied_filters"]

city_options = ["All"] + cities
priority_options = ["All"] + priorities
status_options = ["All"] + statuses
rating_options = ["All"] + ratings

with st.sidebar.form("dashboard_filter_form"):

    city_input = st.selectbox(
        "Warehouse City",
        city_options,
        index=(
            city_options.index(current_filters["city"])
            if current_filters["city"] in city_options
            else 0
        )
    )

    priority_input = st.selectbox(
        "Shipment Priority",
        priority_options,
        index=(
            priority_options.index(current_filters["priority"])
            if current_filters["priority"] in priority_options
            else 0
        )
    )

    status_input = st.selectbox(
        "Delivery Status",
        status_options,
        index=(
            status_options.index(current_filters["status"])
            if current_filters["status"] in status_options
            else 0
        )
    )

    rating_input = st.selectbox(
        "Customer Rating",
        rating_options,
        index=(
            rating_options.index(current_filters["rating"])
            if current_filters["rating"] in rating_options
            else 0
        )
    )

    apply_filters = st.form_submit_button(
        "Apply Filters",
        type="primary",
        width="stretch"
    )


if apply_filters:

    st.session_state["applied_filters"] = {
        "city": city_input,
        "priority": priority_input,
        "status": status_input,
        "rating": rating_input
    }

    st.sidebar.success("Filters Applied Successfully!")


# Reset button

if st.sidebar.button("Reset All Filters", width="stretch"):

    st.session_state["applied_filters"] = (
        DEFAULT_FILTERS.copy()
    )

    st.rerun()


selected_city = st.session_state["applied_filters"]["city"]

selected_priority = st.session_state["applied_filters"]["priority"]

selected_status = st.session_state["applied_filters"]["status"]

selected_rating = st.session_state["applied_filters"]["rating"]


# ==========================================
# STEP 10: APPLY CITY FILTER
# ==========================================

filtered_warehouse = warehouse.copy()
filtered_shipment = shipment.copy()
filtered_driver = driver.copy()
filtered_vehicle = vehicle.copy()
filtered_route = route.copy()
filtered_delivery = delivery.copy()
filtered_feedback = feedback.copy()

shipment_city_linked = False
route_city_linked = False
driver_city_linked = False
vehicle_city_linked = False
delivery_city_linked = False
feedback_city_linked = False


# Filter warehouses directly by city

if selected_city != "All":

    if "city" in filtered_warehouse.columns:

        filtered_warehouse = filtered_warehouse[
            filtered_warehouse["city"]
            .astype(str)
            .str.strip()
            .str.casefold()
            == selected_city.strip().casefold()
        ].copy()


# Get warehouse IDs for selected city

selected_warehouse_ids = (
    filtered_warehouse["warehouse_id"]
    if "warehouse_id" in filtered_warehouse.columns
    else pd.Series(dtype="object")
)


# Filter shipments using warehouse_id

if selected_city != "All":

    if (
        "warehouse_id" in filtered_shipment.columns
        and "warehouse_id" in warehouse.columns
    ):

        filtered_shipment = filter_by_keys(
            filtered_shipment,
            "warehouse_id",
            selected_warehouse_ids
        )

        shipment_city_linked = True

    elif "city" in filtered_shipment.columns:

        filtered_shipment = filtered_shipment[
            filtered_shipment["city"]
            .astype(str)
            .str.strip()
            .str.casefold()
            == selected_city.strip().casefold()
        ].copy()

        shipment_city_linked = True


# ==========================================
# STEP 11: APPLY PRIORITY FILTER
# ==========================================

priority_filter_applied = False

if selected_priority != "All":

    if "priority" in filtered_shipment.columns:

        filtered_shipment = filtered_shipment[
            filtered_shipment["priority"]
            .astype(str)
            .str.strip()
            == str(selected_priority).strip()
        ].copy()

        priority_filter_applied = True


shipment_filter_active = (
    shipment_city_linked or priority_filter_applied
)


# ==========================================
# STEP 12: FILTER RELATED DATASETS
# ==========================================

# Driver filter through driver_id

if (
    shipment_filter_active
    and "driver_id" in filtered_shipment.columns
    and "driver_id" in filtered_driver.columns
):

    filtered_driver = filter_by_keys(
        filtered_driver,
        "driver_id",
        filtered_shipment["driver_id"]
    )

    driver_city_linked = True


# Vehicle filter through vehicle_id

if (
    shipment_filter_active
    and "vehicle_id" in filtered_shipment.columns
    and "vehicle_id" in filtered_vehicle.columns
):

    filtered_vehicle = filter_by_keys(
        filtered_vehicle,
        "vehicle_id",
        filtered_shipment["vehicle_id"]
    )

    vehicle_city_linked = True


# Route filter through origin_city/dest_city

if selected_city != "All":

    if (
        "origin_city" in filtered_route.columns
        and "dest_city" in filtered_route.columns
    ):

        origin_match = (
            filtered_route["origin_city"]
            .astype(str)
            .str.strip()
            .str.casefold()
            == selected_city.strip().casefold()
        )

        destination_match = (
            filtered_route["dest_city"]
            .astype(str)
            .str.strip()
            .str.casefold()
            == selected_city.strip().casefold()
        )

        filtered_route = filtered_route[
            origin_match | destination_match
        ].copy()

        route_city_linked = True


# Route filter through shipment route_id if available

if (
    shipment_filter_active
    and "route_id" in filtered_shipment.columns
    and "route_id" in filtered_route.columns
):

    filtered_route = filter_by_keys(
        filtered_route,
        "route_id",
        filtered_shipment["route_id"]
    )


# Delivery filter through shipment_id

if (
    shipment_filter_active
    and "shipment_id" in filtered_shipment.columns
    and "shipment_id" in filtered_delivery.columns
):

    filtered_delivery = filter_by_keys(
        filtered_delivery,
        "shipment_id",
        filtered_shipment["shipment_id"]
    )

    delivery_city_linked = True


# Apply delivery status filter

if selected_status != "All":

    if "status" in filtered_delivery.columns:

        filtered_delivery = filtered_delivery[
            filtered_delivery["status"]
            .astype(str)
            .str.strip()
            == str(selected_status).strip()
        ].copy()


# Feedback filter through delivery_id

if (
    delivery_city_linked
    and "delivery_id" in filtered_delivery.columns
    and "delivery_id" in filtered_feedback.columns
):

    filtered_feedback = filter_by_keys(
        filtered_feedback,
        "delivery_id",
        filtered_delivery["delivery_id"]
    )

    feedback_city_linked = True


# Apply customer rating filter

if selected_rating != "All":

    if "rating" in filtered_feedback.columns:

        filtered_feedback = filtered_feedback[
            filtered_feedback["rating"] == selected_rating
        ].copy()


# ==========================================
# STEP 13: SHOW FILTER INFORMATION
# ==========================================

if selected_city != "All":

    st.sidebar.success(
        f"Selected City: {selected_city}"
    )

    st.sidebar.write(
        "Matching Warehouses:",
        len(filtered_warehouse)
    )

    if shipment_city_linked:

        st.sidebar.write(
            "Matching Shipments:",
            len(filtered_shipment)
        )

    else:

        st.sidebar.info(
            "City filter cannot reach shipments: "
            "no matching warehouse_id or city column."
        )


# ==========================================
# STEP 14: KPI CALCULATIONS
# ==========================================

total_warehouses = unique_count(
    filtered_warehouse,
    "warehouse_id"
)

total_shipments = unique_count(
    filtered_shipment,
    "shipment_id"
)

total_drivers = unique_count(
    filtered_driver,
    "driver_id"
)

total_vehicles = unique_count(
    filtered_vehicle,
    "vehicle_id"
)

total_deliveries = unique_count(
    filtered_delivery,
    "delivery_id"
)

average_rating = (
    filtered_feedback["rating"].mean()
    if not filtered_feedback.empty
    and "rating" in filtered_feedback.columns
    else 0
)


# ==========================================
# STEP 15: BUSINESS OVERVIEW
# ==========================================

st.header("Business Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Warehouses",
    f"{total_warehouses:,}"
)

col2.metric(
    "Total Shipments",
    f"{total_shipments:,}"
)

col3.metric(
    "Total Drivers",
    f"{total_drivers:,}"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Total Vehicles",
    f"{total_vehicles:,}"
)

col5.metric(
    "Total Deliveries",
    f"{total_deliveries:,}"
)

col6.metric(
    "Average Customer Rating",
    f"{average_rating:.2f} / 5"
)

st.divider()


# ==========================================
# STEP 16: DASHBOARD TABS
# ==========================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Warehouse & Shipment",
    "Fleet & Routes",
    "Delivery",
    "Customer Feedback"
])


# ==========================================
# TAB 1: OVERVIEW
# ==========================================

with tab1:

    st.header("Logistics Overview")

    dataset_summary = pd.DataFrame({

        "Dataset": [
            "Warehouses",
            "Shipments",
            "Drivers",
            "Vehicles",
            "Routes",
            "Deliveries",
            "Feedback"
        ],

        "Total Records": [
            len(filtered_warehouse),
            len(filtered_shipment),
            len(filtered_driver),
            len(filtered_vehicle),
            len(filtered_route),
            len(filtered_delivery),
            len(filtered_feedback)
        ]

    })

    fig = px.bar(
        dataset_summary,
        x="Dataset",
        y="Total Records",
        title="Filtered Records Across Seven Datasets"
    )

    show_chart(fig, "overview_records")

    show_table(dataset_summary)


# ==========================================
# TAB 2: WAREHOUSE & SHIPMENT
# ==========================================

with tab2:

    st.header("Warehouse Analysis")

    if not filtered_warehouse.empty:

        if {"city", "capacity"}.issubset(filtered_warehouse.columns):

            city_report = filtered_warehouse.groupby(
                "city",
                as_index=False
            )["capacity"].sum()

            fig = px.bar(
                city_report,
                x="city",
                y="capacity",
                title="Warehouse Capacity by City"
            )

            show_chart(fig, "warehouse_city_chart")

        st.subheader("Warehouse Details")

        st.write(
            f"Selected City: {selected_city}"
        )

        st.write(
            f"Matching Warehouses: {len(filtered_warehouse)}"
        )

        show_table(filtered_warehouse)

    else:

        st.info("No warehouse records found.")


    st.divider()

    st.header("Shipment Analysis")

    if not filtered_shipment.empty:

        if "priority" in filtered_shipment.columns:

            priority_report = filtered_shipment.groupby(
                "priority"
            ).size().reset_index(name="total_shipments")

            fig = px.pie(
                priority_report,
                names="priority",
                values="total_shipments",
                title="Shipment Priority Distribution"
            )

            show_chart(fig, "shipment_priority_chart")


        shipment_date_column = get_date_column(
            filtered_shipment,
            ["shipment_dt", "shipment_date", "created_at"]
        )

        if shipment_date_column:

            monthly = filtered_shipment.dropna(
                subset=[shipment_date_column]
            ).copy()

            monthly["month"] = (
                monthly[shipment_date_column]
                .dt.to_period("M")
                .astype(str)
            )

            monthly_report = monthly.groupby(
                "month"
            ).size().reset_index(name="total_shipments")

            fig = px.line(
                monthly_report,
                x="month",
                y="total_shipments",
                markers=True,
                title="Monthly Shipment Trend"
            )

            show_chart(fig, "shipment_monthly_chart")


        st.subheader("Shipment Details")

        show_table(
            filtered_shipment.head(200)
        )

    else:

        st.info("No shipment records found for current filters.")


# ==========================================
# TAB 3: FLEET & ROUTES
# ==========================================

with tab3:

    st.header("Driver Analysis")

    if not filtered_driver.empty:

        if "rating" in filtered_driver.columns:

            fig = px.histogram(
                filtered_driver,
                x="rating",
                title="Driver Rating Distribution"
            )

            show_chart(fig, "driver_rating_chart")


        if "experience" in filtered_driver.columns:

            experience_report = filtered_driver.groupby(
                "experience"
            ).size().reset_index(name="driver_count")

            fig = px.bar(
                experience_report,
                x="experience",
                y="driver_count",
                title="Drivers by Experience"
            )

            show_chart(fig, "driver_experience_chart")


        st.subheader("Driver Details")

        show_table(filtered_driver)

    else:

        st.info("No matching driver records.")


    st.divider()

    st.header("Vehicle Analysis")

    if not filtered_vehicle.empty:

        if "vehicle_type" in filtered_vehicle.columns:

            vehicle_report = filtered_vehicle.groupby(
                "vehicle_type"
            ).size().reset_index(name="total_vehicles")

            fig = px.bar(
                vehicle_report,
                x="vehicle_type",
                y="total_vehicles",
                title="Vehicles by Type"
            )

            show_chart(fig, "vehicle_type_chart")


        if "status" in filtered_vehicle.columns:

            status_report = filtered_vehicle.groupby(
                "status"
            ).size().reset_index(name="total_vehicles")

            fig = px.pie(
                status_report,
                names="status",
                values="total_vehicles",
                title="Vehicle Status Distribution"
            )

            show_chart(fig, "vehicle_status_chart")


        if "fuel_type" in filtered_vehicle.columns:

            fuel_report = filtered_vehicle.groupby(
                "fuel_type"
            ).size().reset_index(name="total_vehicles")

            fig = px.bar(
                fuel_report,
                x="fuel_type",
                y="total_vehicles",
                title="Vehicles by Fuel Type"
            )

            show_chart(fig, "vehicle_fuel_chart")


        st.subheader("Vehicle Details")

        show_table(filtered_vehicle)

    else:

        st.info("No matching vehicle records.")


    st.divider()

    st.header("Route Analysis")

    if not filtered_route.empty:

        if "route_type" in filtered_route.columns:

            route_report = filtered_route.groupby(
                "route_type"
            ).size().reset_index(name="total_routes")

            fig = px.bar(
                route_report,
                x="route_type",
                y="total_routes",
                title="Routes by Type"
            )

            show_chart(fig, "route_type_chart")


        if "distance_km" in filtered_route.columns:

            fig = px.histogram(
                filtered_route,
                x="distance_km",
                title="Route Distance Distribution"
            )

            show_chart(fig, "route_distance_chart")


        st.subheader("Route Details")

        show_table(filtered_route)

    else:

        st.info("No matching route records.")


# ==========================================
# TAB 4: DELIVERY
# ==========================================

with tab4:

    st.header("Delivery Performance")

    if not filtered_delivery.empty:

        if "status" in filtered_delivery.columns:

            status_report = filtered_delivery.groupby(
                "status"
            ).size().reset_index(name="total_deliveries")

            fig = px.pie(
                status_report,
                names="status",
                values="total_deliveries",
                title="Delivery Status Distribution"
            )

            show_chart(fig, "delivery_status_chart")


        if "delay_hours" in filtered_delivery.columns:

            st.metric(
                "Average Delay Hours",
                f"{filtered_delivery['delay_hours'].mean():.2f}"
            )


        if {"actual_dt", "delay_hours"}.issubset(filtered_delivery.columns):

            monthly = filtered_delivery.dropna(
                subset=["actual_dt"]
            ).copy()

            monthly["month"] = (
                monthly["actual_dt"]
                .dt.to_period("M")
                .astype(str)
            )

            delay_report = monthly.groupby(
                "month",
                as_index=False
            )["delay_hours"].mean()

            fig = px.line(
                delay_report,
                x="month",
                y="delay_hours",
                markers=True,
                title="Monthly Average Delivery Delay"
            )

            show_chart(fig, "monthly_delivery_delay_chart")


        st.subheader("Delivery Details")

        show_table(
            filtered_delivery.head(200)
        )

    else:

        st.info("No matching delivery records.")


    st.info(
        "On-time delivery percentage cannot be calculated "
        "because expected delivery dates are unavailable."
    )


# ==========================================
# TAB 5: CUSTOMER FEEDBACK
# ==========================================

with tab5:

    st.header("Customer Feedback Analysis")

    if not filtered_feedback.empty:

        if "rating" in filtered_feedback.columns:

            rating_report = filtered_feedback.groupby(
                "rating"
            ).size().reset_index(name="total_feedback")

            fig = px.bar(
                rating_report,
                x="rating",
                y="total_feedback",
                title="Customer Rating Distribution"
            )

            show_chart(fig, "feedback_rating_chart")


        if {"feedback_dt", "rating"}.issubset(filtered_feedback.columns):

            monthly = filtered_feedback.dropna(
                subset=["feedback_dt"]
            ).copy()

            monthly["month"] = (
                monthly["feedback_dt"]
                .dt.to_period("M")
                .astype(str)
            )

            monthly_report = monthly.groupby(
                "month",
                as_index=False
            )["rating"].mean()

            fig = px.line(
                monthly_report,
                x="month",
                y="rating",
                markers=True,
                title="Monthly Average Customer Rating"
            )

            show_chart(fig, "monthly_feedback_chart")


        if "comment" in filtered_feedback.columns:

            st.subheader("Customer Comments")

            columns_to_show = [
                col for col in [
                    "rating",
                    "comment",
                    "feedback_dt"
                ]
                if col in filtered_feedback.columns
            ]

            show_table(
                filtered_feedback[columns_to_show].head(200)
            )

    else:

        st.info("No matching feedback records.")


# ==========================================
# STEP 17: DATASET INFORMATION
# ==========================================

with st.expander("View Dataset Column Information"):

    datasets = {
        "Warehouse": warehouse,
        "Shipment": shipment,
        "Driver": driver,
        "Vehicle": vehicle,
        "Route": route,
        "Delivery": delivery,
        "Feedback": feedback
    }

    for name, data in datasets.items():

        st.subheader(name)

        st.write("Total Records:", len(data))

        st.write("Columns:", data.columns.tolist())


# ==========================================
# STEP 18: FILTER RELATIONSHIP STATUS
# ==========================================

with st.expander("View Filter Relationship Status"):

    relationship_report = pd.DataFrame({
        "Dataset": [
            "Warehouse",
            "Shipment",
            "Driver",
            "Vehicle",
            "Route",
            "Delivery",
            "Feedback"
        ],

        "City Filter Applied": [
            selected_city != "All",
            shipment_city_linked,
            driver_city_linked,
            vehicle_city_linked,
            route_city_linked,
            delivery_city_linked,
            feedback_city_linked
        ]
    })

    show_table(relationship_report)

    if selected_city != "All" and not shipment_city_linked:

        st.warning(
            "Shipment dataset is not connected to the selected "
            "warehouse city. Check the actual common ID columns."
        )


# ==========================================
# STEP 19: FOOTER
# ==========================================

st.divider()

st.caption(
    "LogiTrack | Supply Chain & Logistics Performance Analytics"
)

st.caption(
    "Built with Python, Pandas, Streamlit and Plotly."
)
