# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 5
# Question: 5.1

import numpy as np
import pandas as pd

n = np.nan
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
rows = [
    [101, "2026-01-05", "North", "Electronics", "Mouse", 10, 500],
    [102, "2026-01-08", "South", "Furniture", "Chair", 4, 2500],
    [103, "2026-01-12", "East", "Stationery", "Pen", 100, 10],
    [104, "2026-01-15", "West", "Electronics", "Keyboard", n, 900],
    [105, "2026-02-02", "North", "Furniture", "Table", 2, 4500],
    [106, "2026-02-09", "South", "Electronics", "Monitor", 3, n],
    [107, "2026-02-14", None, "Stationery", "Notebook", 50, 60],
    [108, "2026-02-20", "West", "Furniture", "Chair", 6, 2500],
    [109, "2026-03-03", "East", None, "Mouse", 12, 500],
    [110, "2026-03-07", "North", "Stationery", "Pen", 80, 10],
    [111, "2026-03-11", "South", "Electronics", "Keyboard", 7, 900],
    [112, "2026-03-18", "East", "Furniture", "Table", n, 4500],
    [113, "2026-04-01", "West", "Electronics", "Monitor", 5, 11000],
    [114, "2026-04-06", "North", "Electronics", "Mouse", 15, 500],
    [115, "2026-04-10", "South", "Stationery", "Notebook", 40, 60],
]
rows += [rows[1], rows[4]]  # 2 duplicate rows
df = pd.DataFrame(rows, columns=columns)

print("Raw shape:", df.shape)
print("Missing values:\n", df.isna().sum(), sep="")
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
df["Date"] = pd.to_datetime(df["Date"])
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# Data alignment: values are matched on index label, not position
bonus = pd.Series({0: 100, 2: 200})
df["Adjusted_Sales"] = df["Total_Sales"].add(bonus, fill_value=0)

print("\nCleaned data:\n", df.to_string(index=False), sep="")
print("\nloc: North region sales above 5000")
print(df.loc[(df["Region"] == "North") & (df["Total_Sales"] > 5000),
             ["Order_ID", "Product", "Total_Sales"]])
print("\niloc: first 5 rows, first 4 columns")
print(df.iloc[:5, :4])

for key in ["Region", "Category"]:
    print(f"\nSummary by {key}:")
    print(df.groupby(key)["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

print("\ndescribe():\n", df.describe().round(2), sep="")
df.to_csv(__file__.replace("q5_1_sales_cleaning.py", "cleaned_sales.csv"), index=False)
