"""
Collect public user reviews of Midas, with Trading 212 (UK) and Robinhood (US) as international benchmarks,
from Google Play and the App Store, and save them to midas_reviews.csv.

Run (inside the same .venv as before):
    python collect_midas.py

Sources
- Google Play: google-play-scraper (newest first, each app in its home store and language), incl. the company's replies.
- App Store: Apple's public customer-reviews RSS feed (up to 500 most recent reviews per app).
"""
import time

import pandas as pd
import requests
from google_play_scraper import Sort, app, reviews

# name: (Play id, language, country, how many reviews)
PLAY_APPS = {
    "midas": ("com.getmidas.app", "tr", "tr", 15000),
    "trading212": ("com.avuscapital.trading212", "en", "gb", 6000),
    "robinhood": ("com.robinhood.android", "en", "us", 6000),
}
# name: (App Store id, country)
APPSTORE_APPS = {"midas": ("1554268946", "tr"), "trading212": ("566325832", "gb")}


def fetch_google_play(name: str, play_id: str, lang: str, country: str, target: int) -> pd.DataFrame:
    info = app(play_id, lang=lang, country=country)
    print(f"{name}: {info['title']} | {info['installs']} installs | score {info['score']:.2f} | {info['ratings']} ratings")
    rows, token = [], None
    while len(rows) < target:
        batch, token = reviews(play_id, lang=lang, country=country, sort=Sort.NEWEST,
                               count=min(200, target - len(rows)), continuation_token=token)
        if not batch:
            break
        rows += batch
        print(f"  Google Play {name}: {len(rows)} reviews")
        if token is None:
            break
        time.sleep(0.5)
    df = pd.DataFrame(rows)
    return pd.DataFrame({
        "app": name,
        "store": "google_play",
        "country": country,
        "date": pd.to_datetime(df["at"]),
        "rating": df["score"],
        "title": None,
        "text": df["content"],
        "app_version": df["reviewCreatedVersion"],
        "thumbs_up": df["thumbsUpCount"],
        "reply": df["replyContent"],
        "replied_at": pd.to_datetime(df["repliedAt"]),
    })


def fetch_app_store(name: str, appstore_id: str, country: str) -> pd.DataFrame:
    rows = []
    for page in range(1, 11):  # Apple serves at most 10 pages of 50
        url = (f"https://itunes.apple.com/{country}/rss/customerreviews/"
               f"page={page}/id={appstore_id}/sortby=mostrecent/json")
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
                "date": pd.to_datetime(e["updated"]["label"]),
                "rating": int(e["im:rating"]["label"]),
                "title": e["title"]["label"],
                "text": e["content"]["label"],
                "app_version": e["im:version"]["label"],
                "thumbs_up": int(e.get("im:voteCount", {}).get("label", 0)),
            })
        print(f"  App Store {name}: page {page}, total {len(rows)}")
        time.sleep(0.5)
    return pd.DataFrame(rows)


def main() -> None:
    frames = []
    for name, (play_id, lang, country, target) in PLAY_APPS.items():
        try:
            frames.append(fetch_google_play(name, play_id, lang, country, target))
        except Exception as exc:  # keep going if one app fails
            print(f"Google Play {name} failed:", exc)
    for name, (appstore_id, country) in APPSTORE_APPS.items():
        try:
            frames.append(fetch_app_store(name, appstore_id, country))
        except Exception as exc:
            print(f"App Store {name} failed:", exc)
    df = pd.concat(frames, ignore_index=True)
    for col in ("date", "replied_at"):
        df[col] = pd.to_datetime(df[col], utc=True).dt.tz_localize(None)
    df = df.dropna(subset=["text"]).drop_duplicates(subset=["app", "store", "text", "date"])
    df.to_csv("midas_reviews.csv", index=False)
    print(f"\nSaved {len(df)} reviews to midas_reviews.csv")
    print(df.groupby(["app", "store"])["rating"].agg(["count", "mean"]).round(2))


if __name__ == "__main__":
    main()
