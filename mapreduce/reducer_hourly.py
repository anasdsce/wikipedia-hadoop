#!/usr/bin/env python3
import sys
from collections import defaultdict

# Collect all data, then sort top 10 per hour
hourly = defaultdict(list)

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split("\t")
    if len(parts) != 2:
        continue
    key, views = parts
    try:
        views = int(views)
    except ValueError:
        continue
    if "_" in key:
        hour, title = key.split("_", 1)
        hourly[hour].append((views, title))

for hour in sorted(hourly.keys()):
    top = sorted(hourly[hour], reverse=True)[:10]
    for views, title in top:
        print(f"{hour}\t{title}\t{views}")