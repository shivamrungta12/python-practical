# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 5
# Question: 5.3

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

os.chdir(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(10)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
ad_spend = rng.uniform(20, 80, 12).round(1)  # Rs. thousand
revenue = (300 + 4 * ad_spend + rng.normal(0, 25, 12)).round(1)
expenses = (200 + 1.5 * ad_spend + rng.normal(0, 20, 12)).round(1)
df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
                   "Profit": (revenue - expenses).round(1), "Ad_Spend": ad_spend})
# Split the year's revenue across categories so the totals agree
shares = np.array([0.38, 0.24, 0.18, 0.12, 0.08])
categories = pd.Series(df["Revenue"].sum() * shares,
                       index=["Electronics", "Clothing", "Grocery", "Furniture", "Books"])
order_values = rng.gamma(shape=3, scale=600, size=500)

thousands = FuncFormatter(lambda x, _: f"{x:,.0f}k")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
line, scatter, bar, hist = axes.ravel()

line.plot(df["Month"], df["Revenue"], marker="o", label="Revenue")
line.plot(df["Month"], df["Expenses"], marker="s", linestyle="--", label="Expenses")
line.set(title="Monthly Revenue vs Expenses", ylabel="Rs.")
line.yaxis.set_major_formatter(thousands)
line.legend()

scatter.scatter(df["Ad_Spend"], df["Profit"], s=80, color="seagreen", label="Month")
slope, intercept = np.polyfit(df["Ad_Spend"], df["Profit"], 1)
x = np.sort(df["Ad_Spend"])
scatter.plot(x, slope * x + intercept, color="gray", linestyle=":", label="Trend")
scatter.set(title="Ad Spend vs Profit", xlabel="Ad spend (Rs.)", ylabel="Profit (Rs.)")
scatter.xaxis.set_major_formatter(thousands)
scatter.yaxis.set_major_formatter(thousands)
scatter.legend()

bars = bar.bar(categories.index, categories.values, color="darkorange", label="Sales")
bar.bar_label(bars, fmt="{:,.0f}k")
bar.set(title="Category-wise Sales", ylabel="Rs.")
bar.yaxis.set_major_formatter(thousands)
bar.margins(y=0.12)
bar.legend()

hist.hist(order_values, bins=25, color="mediumpurple", edgecolor="white", label="Orders")
hist.axvline(np.median(order_values), color="black", linestyle="--", label="Median")
hist.set(title="Order Value Distribution", xlabel="Order value (Rs.)", ylabel="Number of orders")
hist.legend()

for ax in axes.ravel():
    ax.grid(alpha=0.3)
    ax.set_axisbelow(True)
fig.suptitle("Executive Business Analytics Dashboard (simulated data)",
             fontsize=18, fontweight="bold")
fig.tight_layout()
fig.savefig("dashboard.png", dpi=200)
df.to_csv("monthly_data.csv", index=False)
print(df.to_string(index=False))
print("\nSaved dashboard.png")
plt.show()
