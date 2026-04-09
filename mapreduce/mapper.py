#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split("\t")
    if len(parts) != 4:
        continue
    date, hour, title, views = parts
    try:
        views = int(views)
    except ValueError:
        continue
    # Emit: article_title \t view_count
    print(f"{title}\t{views}")
    