#!/usr/bin/env python3
"""Read the Trifecta Consumer Health Statistics feed and print the
headline statistics.

The feed collects 43 statistics on the U.S. household — debt,
delinquency, income, saving, jobs, sentiment and credit conditions —
each as published by its source agency. The feed is free to read and
display with attribution — see the repository README for terms.

Feed: https://trifectasignals.com/consumer-health-data.json
Page: https://trifectasignals.com/consumer-health

Standard library only. Run:  python3 consumer_health_data.py
"""

import http.client
import json
import urllib.request

FEED_URL = "https://trifectasignals.com/consumer-health-data.json"

HEADLINE_KEYS = [
    "total-debt",
    "overall-delinquency",
    "debt-service-ratio",
    "saving-rate",
    "unemployment",
    "sentiment",
    "mortgage-rate",
]


def fetch_feed(url: str, attempts: int = 3) -> dict:
    """Fetch and parse the feed JSON, retrying truncated transfers."""
    last_error = None
    for _ in range(attempts):
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "consumer-health-data-example", "Accept-Encoding": "identity"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (http.client.IncompleteRead, json.JSONDecodeError) as e:
            last_error = e
    raise RuntimeError(f"Could not read the feed after {attempts} attempts") from last_error


def main() -> None:
    feed = fetch_feed(FEED_URL)
    stats = {s["key"]: s for s in feed["statistics"]}

    print(f"{feed['feed']} — generated {feed['generatedAt']}")
    print(f"{len(stats)} statistics. Headlines:")
    for key in HEADLINE_KEYS:
        s = stats.get(key)
        if s is None:
            continue
        print(f"  {s['name']}: {s['valueFormatted']} ({s['asOfLabel']}, {s['source']})")


if __name__ == "__main__":
    main()
