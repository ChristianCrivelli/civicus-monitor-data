"""Quick tour of the CIVICUS Monitor JSON files.

Run with:  pip install requests && python quickstart.py
"""

from collections import Counter

import requests

BASE = "https://raw.githubusercontent.com/ChristianCrivelli/civicus-monitor-data/main/data/v1"


def get(path):
    """Fetch one JSON file from the dataset."""
    response = requests.get(f"{BASE}/{path}", timeout=30)
    response.raise_for_status()
    return response.json()


meta = get("meta.json")
print(f"Last refresh: {meta['last_successful_run']} ({meta['country_count']} countries)")

# How many countries fall into each civic-space category?
ratings = get("global.json")
order = ["Open", "Narrowed", "Obstructed", "Repressed", "Closed"]
counts = Counter(record["rating"] for record in ratings)
for rating in order:
    print(f"{rating:<11} {counts.get(rating, 0):>3}")

# One country, and its rating history.
country = get("countries/PRT.json")
print(f"\n{country['country_name']}: {country['rating']} (score {country['score']})")

history = requests.get(f"{BASE}/history/PRT.json", timeout=30)
if history.ok:
    for entry in history.json():
        print(f"  {entry['changed_at'][:10]}  {entry['previous_rating']} -> {entry['rating']}")
else:
    print("  No recorded changes yet.")
