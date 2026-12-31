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


# STEP 2: Read feedback dataset

files = list(raw_path.glob("*feedback*.csv"))

if not files:

    print("Feedback dataset not found!")

else:

    df = pd.read_csv(files[0])

    # STEP 3: Clean column names

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
    )

    # STEP 4: Convert data types

    df["rating"] = pd.to_numeric(
        df["rating"],
        errors="coerce"
    )

    df["feedback_dt"] = pd.to_datetime(
        df["feedback_dt"],
        errors="coerce"
    )

    df["comment"] = df["comment"].astype("string").str.strip()

    # STEP 5: Check data quality

    print("===== FEEDBACK DATA CLEANING =====")

    print("Total Records:", df.shape[0])

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:", df.duplicated().sum())

    # STEP 6: Remove duplicates and invalid records

    df = df.drop_duplicates()

    df = df.dropna(
        subset=[
            "feedback_id",
            "delivery_id",
            "rating",
            "comment",
            "feedback_dt"
        ]
    )

    # STEP 7: Save cleaned dataset

    df.to_csv(
        clean_path / "feedback_cleaned.csv",
        index=False
    )

    # STEP 8: Feedback summary

    print("\n===== FEEDBACK SUMMARY =====")

    feedback_summary = pd.DataFrame({

        "Metric": [
            "Total Feedback",
            "Unique Deliveries",
            "Average Rating",
            "Maximum Rating",
            "Minimum Rating"
        ],

        "Value": [
            df["feedback_id"].nunique(),
            df["delivery_id"].nunique(),
            df["rating"].mean(),
            df["rating"].max(),
            df["rating"].min()
        ]

    })

    print(feedback_summary)

    feedback_summary.to_csv(
        report_path / "feedback_master_summary.csv",
        index=False
    )

    # STEP 9: Rating analysis

    print("\n===== RATING ANALYSIS =====")

    rating_report = df.groupby("rating").agg(
        total_feedback=("feedback_id", "count")
    ).reset_index()

    rating_report["percentage"] = (
        rating_report["total_feedback"] / len(df) * 100
    )

    print(rating_report)

    rating_report.to_csv(
        report_path / "feedback_rating_report.csv",
        index=False
    )

    # STEP 10: Comment analysis

    print("\n===== COMMENT ANALYSIS =====")

    comment_report = df.groupby("comment").agg(
        total_feedback=("feedback_id", "count"),
        average_rating=("rating", "mean")
    ).reset_index()

    comment_report = comment_report.sort_values(
        by="total_feedback",
        ascending=False
    )

    print(comment_report.head(10))

    comment_report.to_csv(
        report_path / "feedback_comment_report.csv",
        index=False
    )

    # STEP 11: Monthly feedback analysis

    print("\n===== MONTHLY FEEDBACK ANALYSIS =====")

    df["month"] = df["feedback_dt"].dt.to_period("M").astype(str)

    monthly_report = df.groupby("month").agg(
        total_feedback=("feedback_id", "count"),
        average_rating=("rating", "mean")
    ).reset_index()

    print(monthly_report)

    monthly_report.to_csv(
        report_path / "monthly_feedback_report.csv",
        index=False
    )

    # STEP 12: Rating distribution graph

    plt.figure(figsize=(8, 5))

    plt.bar(
        rating_report["rating"].astype(str),
        rating_report["total_feedback"]
    )

    plt.title("Customer Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Number of Feedback")

    plt.tight_layout()

    plt.savefig(
        report_path / "feedback_rating_distribution.png"
    )

    plt.show()

    # STEP 13: Monthly rating graph

    plt.figure(figsize=(10, 5))

    plt.plot(
        monthly_report["month"],
        monthly_report["average_rating"],
        marker="o"
    )

    plt.title("Monthly Average Customer Rating")
    plt.xlabel("Month")
    plt.ylabel("Average Rating")

    plt.xticks(rotation=90)

    plt.tight_layout()

    plt.savefig(
        report_path / "monthly_feedback_rating_graph.png"
    )

    plt.show()

    # STEP 14: Top comments graph

    top_comments = comment_report.head(10)

    plt.figure(figsize=(10, 6))

    plt.barh(
        top_comments["comment"],
        top_comments["total_feedback"]
    )

    plt.title("Top 10 Customer Feedback Comments")
    plt.xlabel("Number of Feedback")
    plt.ylabel("Comment")

    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig(
        report_path / "top_feedback_comments_graph.png"
    )

    plt.show()

    # STEP 15: Final message

    print("\nFEEDBACK MASTER ANALYSIS COMPLETED!")