"""
extract.py to read the raw orders from a CSV file.

"""

import csv

def read_orders(file_path):
    "read the raw orders from a CSV file and return a list of dictionaries"
    rows = []
    with open(file_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(row)
    return rows

