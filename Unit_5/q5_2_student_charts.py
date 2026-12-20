# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 5
# Question: 5.2

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Python"]
rng = np.random.default_rng(7)
ability = rng.normal(66, 14, size=(24, 1))
marks = np.clip(ability + rng.normal(0, 8, size=(24, 5)), 0, 100).round()
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / len(SUBJECTS)
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 50, 65, 80, 101],
                     labels=["F", "D", "C", "B", "A"], right=False)
averages = df[SUBJECTS].mean()
df.to_csv("student_marks.csv", index=False)
print(df.to_string(index=False))
print("\nSubject averages:\n", averages.round(2), sep="")

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = plt.cm.tab10.colors
for i, subject in enumerate(SUBJECTS):
    bar = ax.bar(subject, averages[subject], color=colors[i], label=subject)
    ax.bar_label(bar, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.set_axisbelow(True)
ax.legend(ncol=5, fontsize=8, loc="upper center")
fig.tight_layout()
fig.savefig("bar_chart.png", dpi=300)

# (b) Pie chart, highest grade exploded
counts = df["Grade"].value_counts()
counts = counts[counts > 0].reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.1 if i == 0 else 0 for i in range(len(counts))]
fig, ax = plt.subplots(figsize=(7, 6))
wedges, *_ = ax.pie(counts, labels=counts.index, explode=explode,
                    autopct="%.1f%%", startangle=90)
ax.legend(wedges, [f"Grade {g}" for g in counts.index], loc="lower right")
ax.set_title("Grade Distribution")
fig.tight_layout()
fig.savefig("pie_chart.png", dpi=300)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=range(0, 101, 10), color="steelblue",
        edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label="Class mean")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of students")
ax.grid(axis="y", alpha=0.4)
ax.set_axisbelow(True)
ax.legend()
fig.tight_layout()
fig.savefig("histogram.png", dpi=300)

print("\nSaved bar_chart.png, pie_chart.png, histogram.png")
plt.show()
