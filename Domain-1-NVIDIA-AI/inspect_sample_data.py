"""
NVIDIA / Domain 1 — Basic data-literacy exercise using Python's csv module.
Run: python inspect_sample_data.py
"""

import csv
from pathlib import Path

csv_path = Path(__file__).with_name("sample_data.csv")

with csv_path.open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

print("Rows loaded:", len(rows))
print("Column names:", list(rows[0].keys()) if rows else [])
print("\nRecords:")
for row in rows:
    print(row)

scores = [int(row["score"]) for row in rows]
print("\nScore summary")
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Mean:", round(sum(scores) / len(scores), 2))

# Reflection prompts:
# 1. Which department has the highest-scoring student?
# 2. Is the mean a complete description of every student's score?
# 3. What checks would you add for missing or invalid scores?
