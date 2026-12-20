# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 4
# Question: 4.3

import numpy as np

np.set_printoptions(precision=2, suppress=True, linewidth=100)
rng = np.random.default_rng(42)
STORES = np.array(["Delhi", "Mumbai", "Chennai", "Kolkata"])

data = rng.uniform(100, 1000, size=120).round(2)  # 1D array of 120 values
data[[5, 47, 90]] = -1  # deliberately invalid readings
sales = data.reshape(30, 4)

# Replace invalid values with each store's median of the valid values
masked = np.ma.masked_less(sales, 0)
medians = np.ma.median(masked, axis=0).filled(0)
invalid_count = np.ma.count_masked(masked)
sales = np.where(sales < 0, medians, sales)
weekly = sales.reshape(3, 10, 4)  # 3 blocks of 10 days

print("Shapes:", data.shape, sales.shape, weekly.shape)
print("Invalid values replaced:", invalid_count)

print("\n--- Column-wise (per store) ---")
print("Stores :", STORES)
print("Sum    :", sales.sum(axis=0))
print("Mean   :", sales.mean(axis=0))
print("Std    :", sales.std(axis=0))
print("Best day for each store:", sales.argmax(axis=0) + 1)

print("\n--- Row-wise (per day) ---")
print("Daily sum :", sales.sum(axis=1))
print("Daily mean:", sales.mean(axis=1))
print("Daily std :", sales.std(axis=1))
print("Top store each day:", STORES[sales.argmax(axis=1)])

print("\n--- Slices ---")
print("First 7 days (week 1):\n", sales[:7])
print("Block 2 (days 11-20), Mumbai:", weekly[1, :, 1])
print("Last 5 days, Chennai and Kolkata:\n", sales[-5:, 2:])

limit = np.percentile(sales, 90)
print(f"\n--- Outliers above 90th percentile ({limit:.2f}) ---")
print(sales[sales > limit])
for day, store in np.argwhere(sales > limit):
    print(f"Day {day + 1:>2}, {STORES[store]}: {sales[day, store]:.2f}")

print("\n--- Broadcasting ---")
share = sales / sales.sum(axis=1, keepdims=True) * 100
print("Percentage share (first 5 days):\n", share[:5])
tax = np.array([1.18, 1.18, 1.12, 1.05])  # illustrative multiplier per store
print("After tax (first 5 days):\n", (sales * tax)[:5])
normalised = (sales - sales.min(axis=0)) / np.ptp(sales, axis=0)
print("Min-max normalised (first 5 days):\n", normalised[:5])
