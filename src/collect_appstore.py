"""
Collect App Store (iOS) reviews of Midas, Trading 212 and Robinhood from Apple's
public customer-reviews RSS feed and save them to appstore_reviews.csv.

Apple serves at most 10 pages x 50 reviews per sort order, so the script reads both
"most recent" and "most helpful" and removes duplicates (up to ~1,000 reviews per app).

Run (inside the same .venv):
    python collect_appstore.py
"""
import time

import pandas as pd
import requests

APPS = {  # name: (App Store id, country)
    "midas": ("1554268946", "tr"),
    "trading212": ("566325832", "gb"),
    "robinhood": ("938003185", "us"),
}


def fetch(name: str, app_id: str, country: str) -> list[dict]:
    rows = []
    for sort in ("mostrecent", "mosthelpful"):
        for page in range(1, 11):
            url = (f"https://itunes.apple.com/{country}/rss/customerreviews/"
                   f"page={page}/id={app_id}/sortby={sort}/json")
            r = requests.get(url, timeout=30)
            if r.status_code != 200:
                break
            entries = r.json().get("feed", {}).get("entry", [])
            if isinstance(entries, dict):
                entries = [entries]
            entries = [e for e in entries if "im:rating" in e]
            if not entries:
                break
            for e in entries:
                rows.append({
                    "app": name,
                    "store": "app_store",
                    "country": country,
                    "review_id": e["id"]["label"],
                    "sort": sort,
                    "date": e["updated"]["label"],
                    "rating": int(e["im:rating"]["label"]),
                    "title": e["title"]["label"],
                    "text": e["content"]["label"],
                    "app_version": e["im:version"]["label"],
                    "thumbs_up": int(e.get("im:voteSum", {}).get("label", 0)),
                    "votes": int(e.get("im:voteCount", {}).get("label", 0)),
                })
            print(f"{name} ({sort}): page {page}, total {len(rows)}")
            time.sleep(0.4)
    return rows


def main() -> None:
    rows = []
    for name, (app_id, country) in APPS.items():
        try:
            rows += fetch(name, app_id, country)
        except Exception as exc:  # keep going if one app fails
            print(f"{name} failed:", exc)
    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.tz_localize(None)
    df = df.drop_duplicates(subset=["app", "review_id"])
    df.to_csv("appstore_reviews.csv", index=False)
    print(f"\nSaved {len(df)} App Store reviews to appstore_reviews.csv")
    print(df.groupby("app")["rating"].agg(["count", "mean"]).round(2))


if __name__ == "__main__":
    main()
