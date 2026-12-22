# 9. Write a program to read a CSV file and display its content in a formatted way.

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "sample.csv"

with open(csv_path, "r", encoding="utf-8", newline="") as f:
    rows = list(csv.reader(f))

if not rows:
    print("CSV file is empty.")
else:
    col_widths = [max(len(row[i]) for row in rows) for i in range(len(rows[0]))]
    separator = "+-" + "-+-".join("-" * w for w in col_widths) + "-+"

    print(separator)
    for idx, row in enumerate(rows):
        formatted = " | ".join(val.ljust(col_widths[i]) for i, val in enumerate(row))
        print(f"| {formatted} |")
        if idx == 0:
            print(separator)
    print(separator)
