# STEP 1: Import libraries

import pandas as pd
import matplotlib.pyplot as plt


# STEP 2: Read cleaned warehouse data

df = pd.read_csv("../data/cleaned/warehouses_cleaned.csv")

print("===== WAREHOUSE DATA =====")
print(df)


# STEP 3: Basic information

print("\n===== DATA SHAPE =====")
print(df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== DATA INFORMATION =====")
df.info()


# STEP 4: Total warehouses

total_warehouses = len(df)

print("\nTotal Warehouses:", total_warehouses)


# STEP 5: Total capacity

total_capacity = df["capacity"].sum()

print("Total Capacity:", total_capacity)


# STEP 6: Average capacity

average_capacity = df["capacity"].mean()

print("Average Capacity:", average_capacity)


# STEP 7: Maximum capacity

maximum_capacity = df["capacity"].max()

print("Maximum Capacity:", maximum_capacity)


# STEP 8: Minimum capacity

minimum_capacity = df["capacity"].min()

print("Minimum Capacity:", minimum_capacity)


# STEP 9: Warehouses by city

city_count = df["city"].value_counts()

print("\n===== WAREHOUSES BY CITY =====")
print(city_count)


# STEP 10: Warehouses by state

state_count = df["state"].value_counts()

print("\n===== WAREHOUSES BY STATE =====")
print(state_count)


# STEP 11: Capacity by city

city_capacity = df.groupby("city")["capacity"].sum()

print("\n===== TOTAL CAPACITY BY CITY =====")
print(city_capacity)


# STEP 12: Capacity by state

state_capacity = df.groupby("state")["capacity"].sum()

print("\n===== TOTAL CAPACITY BY STATE =====")
print(state_capacity)


# STEP 13: Top 5 warehouses

top_warehouses = df.sort_values(
    by="capacity",
    ascending=False
).head(5)

print("\n===== TOP 5 WAREHOUSES =====")
print(top_warehouses)


# STEP 14: Capacity level analysis

capacity_count = df["capacity_level"].value_counts()

print("\n===== CAPACITY LEVEL =====")
print(capacity_count)


# STEP 15: Warehouse count visualization

city_count.plot(
    kind="bar",
    title="Number of Warehouses by City"
)

plt.xlabel("City")
plt.ylabel("Number of Warehouses")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# STEP 16: City capacity visualization

city_capacity.plot(
    kind="bar",
    title="Warehouse Capacity by City"
)

plt.xlabel("City")
plt.ylabel("Total Capacity")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# STEP 17: Capacity level visualization

capacity_count.plot(
    kind="bar",
    title="Warehouse Capacity Level"
)

plt.xlabel("Capacity Level")
plt.ylabel("Number of Warehouses")
plt.tight_layout()
plt.show()


# STEP 18: Final message

print("\nWarehouse Analysis Completed Successfully!")