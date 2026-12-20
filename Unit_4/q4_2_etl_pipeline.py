# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 4
# Question: 4.2

import csv
import json
import os
import statistics
import xml.etree.ElementTree as ET
from html import escape

os.chdir(os.path.dirname(os.path.abspath(__file__)))

THRESHOLD = 60
FIELDS = ["ID", "Name", "Branch", "Score", "Status"]
ROWS = [
    (1, "Asha", "CSE", 88), (2, "Ravi", "ECE", 54), (3, "Meena", "ME", 72),
    (4, "John", "CSE", 45), (5, "Kiran", "ECE", 91), (6, "Fatima", "CSE", 67),
    (7, "Arjun", "ME", 38), (8, "Priya", "ECE", 79), (9, "Sahil", "CSE", 59),
    (10, "Neha", "ME", 84), (11, "Vikram", "CSE", 95), (12, "Divya", "ECE", 62),
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(FIELDS)
    for row in ROWS:
        writer.writerow([*row, "Pass" if row[3] >= 40 else "Fail"])

with open("students.csv", newline="") as f:
    records = list(csv.DictReader(f))
for r in records:
    r["ID"], r["Score"] = int(r["ID"]), int(r["Score"])


def summarise(items):
    scores = [r["Score"] for r in items]
    return {"count": len(scores), "mean": round(statistics.mean(scores), 2),
            "min": min(scores), "max": max(scores)}


branches = sorted({r["Branch"] for r in records})
summary = {"overall": summarise(records),
           "by_branch": {b: summarise([r for r in records if r["Branch"] == b]) for b in branches}}
selected = [r for r in records if r["Score"] >= THRESHOLD]

# JSON
with open("output.json", "w") as f:
    json.dump({"threshold": THRESHOLD, "summary": summary, "records": selected}, f, indent=4)

# XML
root = ET.Element("students", threshold=str(THRESHOLD))
for r in selected:
    student = ET.SubElement(root, "student", id=str(r["ID"]))
    for field in FIELDS[1:]:
        ET.SubElement(student, field.lower()).text = str(r[field])
tree = ET.ElementTree(root)
ET.indent(tree)
tree.write("output.xml", encoding="utf-8", xml_declaration=True)

# HTML
header = "".join(f"<th>{f}</th>" for f in FIELDS)
body = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(r[f]))}</td>" for f in FIELDS) + "</tr>"
    for r in selected)
html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; }}
table {{ border-collapse: collapse; }}
th, td {{ border: 1px solid #999; padding: 8px 16px; }}
th {{ background: #1f3a5f; color: white; }}
tr:nth-child(even) {{ background: #eef2f7; }}
</style></head><body>
<h2>Students scoring {THRESHOLD} or above</h2>
<table><tr>{header}</tr>
{body}
</table></body></html>
"""
with open("report.html", "w", encoding="utf-8") as f:
    f.write(html)

print(json.dumps(summary, indent=2))
print(f"{len(selected)} records exported to output.json, output.xml and report.html")
