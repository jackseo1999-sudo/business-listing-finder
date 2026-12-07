
from ddgs import DDGS
import csv
import time

# Yahan apna niche aur country change kar sakte ho
NICHE = "Roofing"
COUNTRY = "Australia"

SEARCH_QUERIES = [
    f"free business listing sites {COUNTRY}",
    f"{NICHE} business directory {COUNTRY}",
    f"submit your business free {COUNTRY}",
    f"free company directory {COUNTRY}",
    f"add business listing {COUNTRY}"
]

results = {}

with DDGS() as ddgs:
    for query in SEARCH_QUERIES:
        print("Searching:", query)

        try:
            search_results = ddgs.text(query, max_results=10)

            for item in search_results:
                url = item.get("href", "").strip()

                if not url or url in results:
                    continue

                results[url] = {
                    "title": item.get("title", ""),
                    "url": url,
                    "niche": NICHE,
                    "country": COUNTRY,
                    "listing_type": "Needs manual verification"
                }

            time.sleep(2)

        except Exception as error:
            print("Search error:", error)

with open("business_listings.csv", "w", newline="", encoding="utf-8") as file:
    fields = ["title", "url", "niche", "country", "listing_type"]
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results.values())

print(f"Done! Found {len(results)} unique search results.")
