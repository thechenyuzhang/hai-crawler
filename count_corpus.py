"""Count CSV records with quoted newlines intact. No content leaves the machine."""
import csv
from pathlib import Path

for name in ("enriched_prompts.csv", "filtered_enriched_prompts.csv"):
    with Path(name).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        urls = set()
        count = 0
        for row in rows:
            count += 1
            url = row["source url"]
            if url:
                urls.add(url.strip())
    print(f"{name}  {count:,} rows  {len(urls):,} distinct source URL strings")
