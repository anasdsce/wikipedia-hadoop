import os
import re

input_dir = "data/raw"
output_dir = "data/cleaned"
os.makedirs(output_dir, exist_ok=True)

# We only want English articles, skip special pages like "Special:" or "Talk:"
skip_prefixes = ["Special:", "Talk:", "User:", "Wikipedia:", "File:", "Template:", "Help:", "Category:"]

def is_valid(parts):
    if len(parts) != 4:
        return False
    lang, title, views, _ = parts
    if lang != "en":
        return False
    if any(title.startswith(p) for p in skip_prefixes):
        return False
    try:
        int(views)
    except ValueError:
        return False
    return True

for filename in os.listdir(input_dir):
    if not filename.startswith("pageviews"):
        continue
    src = os.path.join(input_dir, filename)
    dst = os.path.join(output_dir, filename.replace("pageviews-", "clean-"))
    count = 0
    with open(src, "r", encoding="utf-8", errors="ignore") as fin, \
         open(dst, "w", encoding="utf-8") as fout:
        for line in fin:
            parts = line.strip().split(" ")
            if is_valid(parts):
                lang, title, views, _ = parts
                # Extract hour from filename: pageviews-20240101-010000
                hour = filename.split("-")[2][:2]
                date = filename.split("-")[1]
                fout.write(f"{date}\t{hour}\t{title}\t{views}\n")
                count += 1
    print(f"Processed {filename}: {count} valid English records")

print("Cleaning done.")