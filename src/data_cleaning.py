import pandas as pd

# 1. Read CSV file
df = pd.read_csv("../data/raw/logitrack_warehouses_expanded.csv")

# 2. Understand the dataset
print("===== ORIGINAL DATA =====")
print(df)

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== LAST 5 ROWS =====")
print(df.tail())

print("\n===== ROWS AND COLUMNS =====")
print(df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== DATA INFORMATION =====")
df.info()

# 3. Rename capacity column
df = df.rename(columns={"Warehouse_capacity": "capacity"})

# 4. Check missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# 5. Check duplicate rows
print("\n===== DUPLICATES =====")
print(df.duplicated().sum())

# 6. Remove duplicate rows
df = df.drop_duplicates()

# 7. Remove rows without warehouse ID
df = df.dropna(subset=["warehouse_id"])

# 8. Fill missing text values
df["name"] = df["name"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")
df["state"] = df["state"].fillna("Unknown")
df["status"] = df["status"].fillna("Unknown")

# 9. Convert capacity to numbers
df["capacity"] = pd.to_numeric(df["capacity"], errors="coerce")

# 10. Remove missing and negative capacity
df = df.dropna(subset=["capacity"])
df = df[df["capacity"] >= 0].copy()

# 11. Check cleaned data
print("\n===== CLEANED DATA SHAPE =====")
print(df.shape)

print("\n===== MISSING VALUES AFTER CLEANING =====")
print(df.isnull().sum())

print("\n===== DUPLICATES AFTER CLEANING =====")
print(df.duplicated().sum())

# 12. Statistical analysis
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

print("\nAverage capacity:", df["capacity"].mean())
print("Minimum capacity:", df["capacity"].min())
print("Maximum capacity:", df["capacity"].max())
print("Median capacity:", df["capacity"].median())
print("Total capacity:", df["capacity"].sum())

# 13. Count warehouses by city
print("\n===== CITY WISE COUNT =====")
print(df["city"].value_counts())

# 14. Sort by capacity
print("\n===== SORT BY CAPACITY =====")
print(df.sort_values(by="capacity", ascending=False))

# 15. Filter high capacity warehouses
print("\n===== CAPACITY ABOVE 10000 =====")
print(df[df["capacity"] > 10000])

# 16. Filter Maharashtra warehouses
print("\n===== MAHARASHTRA HIGH CAPACITY =====")
print(df[
    (df["state"] == "Maharashtra") &
    (df["capacity"] > 10000)
])

# 17. Filter Delhi and Mumbai
print("\n===== DELHI AND MUMBAI =====")
print(df[
    (df["city"] == "Delhi") |
    (df["city"] == "Mumbai")
])

# 18. Create new capacity category
df["capacity_level"] = "High"

df.loc[df["capacity"] <= 10000, "capacity_level"] = "Low"

print("\n===== CAPACITY LEVEL COUNT =====")
print(df["capacity_level"].value_counts())

# 19. Final cleaned data
print("\n===== FINAL DATA =====")
print(df.to_string(index=False))

# 20. Save cleaned CSV
df.to_csv("../data/cleaned/warehouses_cleaned.csv", index=False)

print("\nWarehouse cleaning completed successfully!")