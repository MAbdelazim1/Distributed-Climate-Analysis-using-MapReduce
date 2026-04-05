#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    parts = line.split(",")

    if parts[0].replace('"', '') == "STATION":
        continue

    station = parts[0].replace('"', '')
    date = parts[1].replace('"', '')
    temp = parts[6].replace('"', '')

    if temp == "" or temp == "9999.9":
        continue

    year = date[:4]

    print(f"{station},{year}\t{temp},1")