# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 4
# Question: 4.1

import os
import string
from collections import Counter
from datetime import datetime, timedelta

os.chdir(os.path.dirname(os.path.abspath(__file__)))

MESSAGES = [
    ("INFO", "Server started successfully"),
    ("INFO", "User login successful"),
    ("WARNING", "Disk usage above 80 percent"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Database connection restored"),
    ("WARNING", "Memory usage high"),
    ("ERROR", "Request timeout from client"),
]

# 'w' mode: create the sample log
start = datetime(2026, 12, 1, 9, 0, 0)
with open("server.log", "w") as log:
    for i in range(25):
        level, message = MESSAGES[i % len(MESSAGES)]
        stamp = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"{stamp} {level} {message}\n")

# 'r' mode: analyse it
lines = words = characters = 0
levels = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
frequency = Counter()
with open("server.log", "r") as log:
    for line in log:
        lines += 1
        characters += len(line)
        parts = line.split()
        words += len(parts)
        levels[parts[2]] += 1
        # word frequency uses only the message, not date/time/level
        frequency.update(w.lower().strip(string.punctuation) for w in parts[3:])

report = [
    "SERVER LOG REPORT",
    "=" * 30,
    f"Total lines      : {lines}",
    f"Total words      : {words}",
    f"Total characters : {characters}",
    "",
    "Severity levels",
    *(f"  {level:<8}: {count}" for level, count in levels.items()),
    "",
    "Top 5 words in messages",
    *(f"  {word:<12}: {count}" for word, count in frequency.most_common(5)),
]

with open("report.txt", "w") as out:
    out.write("\n".join(report) + "\n")

# 'a' mode: keep a history of every run
with open("audit.txt", "a") as audit:
    audit.write(f"Report generated on {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("\nSaved report.txt and updated audit.txt")
