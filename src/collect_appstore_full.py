"""
Collect ALL written App Store (iOS) reviews of Midas, Trading 212 and Robinhood,
including the company's replies, from the JSON endpoint the apps.apple.com
"Ratings & Reviews" page itself uses. Saves appstore_full.csv.

Run (inside the same .venv):
    python collect_appstore_full.py
"""
import time

import pandas as pd
import requests

APPS = {  # name: (App Store id, country, language, max reviews)
    "midas": ("1554268946", "tr", "tr", 5000),
    "trading212": ("566325832", "gb", "en-GB", 3000),
    "robinhood": ("938003185", "us", "en-US", 3000),
}
BASE = "https://apps.apple.com/api/apps"
EXTRA = "&limit=20&platform=web&additionalPlatforms=appletv,ipad,iphone,mac&sort=recent"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
    "Accept": "application/json",
}


def fetch(name: str, app_id: str, country: str, lang: str, cap: int) -> list[dict]:
    rows = []
    nxt = f"/v1/catalog/{country}/apps/{app_id}/reviews?l={lang}&offset=0"
    while nxt and len(rows) < cap:
        r = requests.get(BASE + nxt + EXTRA, headers=HEADERS, timeout=30)
        if r.status_code != 200:
            print(f"{name}: HTTP {r.status_code}, stopping")
            break
        j = r.json()
        for d in j.get("data", []):
            a = d["attributes"]
            resp = a.get("developerResponse") or {}
            rows.append({
                "app": name, "store": "app_store", "country": country,
                "review_id": d["id"], "date": a["date"], "rating": a["rating"],
                "title": a.get("title"), "text": a.get("review"),
                "reply": resp.get("body"), "replied_at": resp.get("modified"),
            })
        nxt = j.get("next")
        if len(rows) % 200 == 0:
            print(f"{name}: {len(rows)} reviews")
        time.sleep(0.25)
    print(f"{name}: done, {len(rows)} reviews")
    return rows


def main() -> None:
    rows = []
    for name, args in APPS.items():
        try:
            rows += fetch(name, *args)
        except Exception as exc:  # keep going if one app fails
            print(f"{name} failed:", exc)
    df = pd.DataFrame(rows)
    for col in ("date", "replied_at"):
        df[col] = pd.to_datetime(df[col], utc=True).dt.tz_localize(None)
    df = df.drop_duplicates(subset=["app", "review_id"])
    df.to_csv("appstore_full.csv", index=False)
    print(f"\nSaved {len(df)} App Store reviews to appstore_full.csv")
    print(df.groupby("app")["rating"].agg(["count", "mean"]).round(2))


if __name__ == "__main__":
    main()
