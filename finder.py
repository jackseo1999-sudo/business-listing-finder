
import csv
import json
import os
import time
from ddgs import DDGS

# Read campaign settings
with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

COUNTRY = config["country"]
NICHE = config["niche"]
WEBSITE_TYPE = config["website_type"]
DAILY_LIMIT = int(config["daily_results"])

SEARCH_QUERIES = config["search_queries"]

results = {}
os.makedirs("results", exist_ok=True)

print("Starting SEO Website Finder...")
print("Country:", COUNTRY)
print("Niche:", NICHE)
print("Type:", WEBSITE_TYPE)

with DDGS() as ddgs:
    for query in SEARCH_QUERIES:

        if len(results) >= DAILY_LIMIT:
            break

        search_query = f"{query} {COUNTRY}"

        print("Searching:", search_query)

        try:
            search_results = ddgs.text(
                search_query,
                max_results=30
            )

            for item in search_results:

                url = item.get("href", "").strip()

                if not url or url in results:
                    continue

                results[url] = {
                    "title": item.get("title", ""),
                    "website_url": url,
                    "description": item.get("body", ""),
                    "country": COUNTRY,
                    "niche": NICHE,
                    "website_type": WEBSITE_TYPE,
                    "link_preference": config["link_preference"],
                    "free_status": "Needs manual verification",
                    "submission_url": "",
                    "contact_email": ""
                }

                if len(results) >= DAILY_LIMIT:
                    break

            time.sleep(2)

        except Exception as error:
            print("Search error:", error)

filename = "results/travel_india_results.csv"

fields = [
    "title",
    "website_url",
    "description",
    "country",
    "niche",
    "website_type",
    "link_preference",
    "free_status",
    "submission_url",
    "contact_email"
]

with open(filename, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results.values())

print("Search completed!")
print("Total unique websites:", len(results))
print("CSV saved at:", filename)
