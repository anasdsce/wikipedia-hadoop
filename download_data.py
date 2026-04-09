import urllib.request
import os

# Wikipedia publishes page view logs at this URL pattern
# Format: projectcode, page_title, view_count, response_bytes
# We'll grab a few hours of data to keep it manageable

base_url = "https://dumps.wikimedia.org/other/pageviews/2024/2024-01/"
files = [
    "pageviews-20240101-010000.gz",
    "pageviews-20240101-020000.gz",
    "pageviews-20240101-030000.gz",
    "pageviews-20240101-040000.gz",
    "pageviews-20240101-050000.gz",
]

for filename in files:
    dest = f"data/raw/{filename}"
    if not os.path.exists(dest):
        print(f"Downloading {filename}...")
        urllib.request.urlretrieve(base_url + filename, dest)
        print(f"  Saved to {dest}")
    else:
        print(f"  {filename} already exists, skipping")

print("Done downloading.")