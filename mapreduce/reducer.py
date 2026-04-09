#!/usr/bin/env python3
import sys

current_title = None
total_views = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split("\t")
    if len(parts) != 2:
        continue
    title, views = parts
    try:
        views = int(views)
    except ValueError:
        continue

    if title == current_title:
        total_views += views
    else:
        if current_title is not None:
            print(f"{current_title}\t{total_views}")
        current_title = title
        total_views = views

if current_title is not None:
    print(f"{current_title}\t{total_views}")
    