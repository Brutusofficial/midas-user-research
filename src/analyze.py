"""
Midas user-review analysis: Android vs iOS, and Midas vs Trading 212 (UK) vs Robinhood (US).

Inputs (collected with collect_midas.py, collect_appstore.py, collect_appstore_full.py):
  data/midas_reviews.csv    Google Play reviews (Midas TR, Trading 212 GB, Robinhood US)
  data/appstore_full.csv    App Store reviews with company replies (Midas TR, Robinhood US)
  data/appstore_reviews.csv App Store RSS reviews (used for Trading 212 GB)

Run:  python analyze.py            -> ../charts/tr/*.png, ../charts/en/*.png, results.json
"""
import glob
import json
import os
from pathlib import Path

import matplotlib
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from themes import THEMES, is_chain, tag

matplotlib.use("Agg")
ROOT = Path(__file__).parent
for f in glob.glob(os.path.expanduser("~/.fonts/Inter-*.ttf")):
    fm.fontManager.addfont(f)

# Light theme in the spirit of Midas's own site: white, near-black text, one indigo-blue accent.
BG, INK, INK2, GRID = "#ffffff", "#0a0a0a", "#6b7280", "#eceef3"
C = {"android": "#4959ea", "ios": "#0a0a0a", "midas": "#4959ea", "trading212": "#9ca3af",
     "robinhood": "#e0a33b", "event": "#e5484d"}
plt.rcParams.update({
    "font.family": "Inter", "font.size": 11, "text.color": INK, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.edgecolor": GRID, "figure.facecolor": BG,
    "axes.facecolor": BG, "savefig.facecolor": BG, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.axisbelow": True,
})

T = {
    "tr": {
        "android": "Android", "ios": "iOS", "rating": "Ortalama puan (yazılı yorumlar)",
        "trend_title": "Midas: çeyreklik ortalama puan, Android ve iOS",
        "outage": "Temmuz 2023\nerişim kesintisi", "crisis": "Eylül 2026\nSPK fon tasfiyesi",
        "partial": "2026 4. çeyrek: 5 Aralık'a kadar",
        "reply_title": "Yoruma cevap süresi (medyan, saat)", "hours": "Saat",
        "theme_title": "1–2 yıldızlı yorumlarda en sık konular", "share": "1–2 yıldızlı yorumların yüzdesi",
        "fee_title": "Bir ABD hissesi alımında işlem ücreti, tutarın yüzdesi olarak",
        "order": "Alım tutarı (USD)", "feepct": "Ücret / tutar (%)",
        "midas_fee": "Midas: sabit 1,5 USD", "t212_fee": "Trading 212: komisyon yok, %0,15 döviz ücreti",
        "crisis_title": "Haftalık yorumlar, Ağustos–Kasım 2026 (Android + iOS)", "week": "Hafta",
        "spk": "17 Eylül: SPK kararı", "others": "2–5 yıldızlı yorum", "ones": "1 yıldızlı yorum", "avgline": "Ortalama puan (sağ eksen)", "reviews": "Haftalık yorum", "rating_short": "Ortalama puan",
        "apps": {"midas": "Midas", "trading212": "Trading 212", "robinhood": "Robinhood"},
        "plat": {"Midas Android": "Midas · Android", "Midas iOS": "Midas · iOS",
                 "Robinhood Android": "Robinhood · Android", "Robinhood iOS": "Robinhood · iOS",
                 "Trading 212 Android": "Trading 212 · Android"},
        "replied": "cevaplanan",
    },
    "en": {
        "android": "Android", "ios": "iOS", "rating": "Average rating (written reviews)",
        "trend_title": "Midas: average rating by quarter, Android and iOS",
        "outage": "July 2023\noutage", "crisis": "Sept 2026\nfund liquidations",
        "partial": "Q4 2026: up to 5 December",
        "reply_title": "Time to reply to a review (median, hours)", "hours": "Hours",
        "theme_title": "Most common topics in 1–2 star reviews", "share": "Share of 1–2 star reviews (%)",
        "fee_title": "Fee on a US stock purchase, as a share of the order",
        "order": "Order size (USD)", "feepct": "Fee / order (%)",
        "midas_fee": "Midas: flat USD 1.50", "t212_fee": "Trading 212: no commission, 0.15% FX fee",
        "crisis_title": "Weekly reviews, August–November 2026 (Android + iOS)", "week": "Week",
        "spk": "17 Sept: CMB decision", "others": "2–5 star reviews", "ones": "1-star reviews", "avgline": "Average rating (right axis)", "reviews": "Reviews per week", "rating_short": "Average rating",
        "apps": {"midas": "Midas", "trading212": "Trading 212", "robinhood": "Robinhood"},
        "plat": {"Midas Android": "Midas · Android", "Midas iOS": "Midas · iOS",
                 "Robinhood Android": "Robinhood · Android", "Robinhood iOS": "Robinhood · iOS",
                 "Trading 212 Android": "Trading 212 · Android"},
        "replied": "replied",
    },
}
THEME_ORDER = ["bugs", "onboarding", "fees", "money_movement", "redesign", "support", "charts_data", "order_types"]


def load():
    p = pd.read_csv(ROOT / "data/midas_reviews.csv", parse_dates=["date", "replied_at"])
    a = pd.read_csv(ROOT / "data/appstore_full.csv", engine="python")
    a = a[a.app.isin(["midas", "robinhood"])].copy()
    for col in ("date", "replied_at"):
        a[col] = pd.to_datetime(a[col], errors="coerce")
    a["rating"] = pd.to_numeric(a["rating"])
    rss = pd.read_csv(ROOT / "data/appstore_reviews.csv", parse_dates=["date"])
    a["text"] = a["title"].fillna("") + ". " + a["text"].fillna("")
    rss["text"] = rss["title"].fillna("") + ". " + rss["text"].fillna("")
    play = p[p.store == "google_play"].assign(platform="Android")
    ios = pd.concat([a.assign(platform="iOS"),
                     rss[rss.app == "trading212"].assign(platform="iOS")], ignore_index=True)
    df = pd.concat([play, ios], ignore_index=True)
    df["lang"] = np.where(df.app == "midas", "tr", "en")
    df["chain"] = df.apply(lambda r: r.app == "midas" and is_chain(r.text), axis=1)
    n_chain = int(df.chain.sum())
    df = df[~df.chain].copy()
    df["tags"] = [tag(t, l) for t, l in zip(df.text, df.lang)]
    df["reply_h"] = (df.replied_at - df.date).dt.total_seconds() / 3600
    return df, n_chain


def save(fig, lang, name):
    out = ROOT.parent / "charts" / lang
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / name, dpi=200, bbox_inches="tight")
    plt.close(fig)


def chart_trend(df, lang):
    t = T[lang]
    m = df[df.app == "midas"].copy()
    m["q"] = m.date.dt.to_period("Q")
    m = m[m.q >= pd.Period("2022Q3")]
    g = m.groupby(["q", "platform"]).rating.mean().unstack()
    x = np.arange(len(g))
    fig, ax = plt.subplots(figsize=(10, 4.6))
    for plat, col in (("Android", C["android"]), ("iOS", C["ios"])):
        ax.plot(x, g[plat], color=col, lw=2.2, marker="o", ms=4.5, label=t[plat.lower()])
        ax.annotate(f"{g[plat].iloc[-1]:.1f}".replace(".", "," if lang == "tr" else "."),
                    (x[-1], g[plat].iloc[-1]), xytext=(8, 0), textcoords="offset points",
                    color=col, va="center", fontweight="bold")
    for q, key in (("2023Q3", "outage"), ("2026Q3", "crisis")):
        i = list(g.index.astype(str)).index(q)
        ax.axvline(i, color=C["event"], lw=1, ls=(0, (3, 3)), alpha=.8)
        ax.text(i - .15, 4.62, t[key], color=C["event"], fontsize=9, ha="right", va="top")
    labels = [f"{q.year}-Ç{q.quarter}" if lang == "tr" else f"Q{q.quarter} {q.year}" for q in g.index]
    ax.set_xticks(x[::2], labels[::2], fontsize=9)
    ax.set_ylim(1.8, 4.7)
    ax.set_ylabel(t["rating"])
    ax.legend(frameon=False, loc="lower left", ncol=2)
    ax.text(1, -0.16, t["partial"], transform=ax.transAxes, ha="right", fontsize=8.5, color=INK2)
    ax.set_title(t["trend_title"], loc="left", fontsize=13, fontweight="bold", pad=12)
    save(fig, lang, "rating_trend.png")
    return g


def chart_reply(df, lang):
    t = T[lang]
    rows = []
    for app, plat in (("midas", "Android"), ("midas", "iOS"), ("robinhood", "Android"),
                      ("robinhood", "iOS"), ("trading212", "Android")):
        s = df[(df.app == app) & (df.platform == plat)]
        if app == "midas":
            s = s[s.date >= df[(df.app == "midas") & (df.platform == "iOS")].date.min()]
        rows.append({"name": f"{t['apps'][app]} {plat}", "app": app, "plat": plat,
                     "median_h": float(s.reply_h.median()), "rate": float(s.reply.notna().mean())})
    r = pd.DataFrame(rows)
    fig, ax = plt.subplots(figsize=(10, 3.6))
    y = np.arange(len(r))[::-1]
    cols = [C["midas"] if a == "midas" else C[a] for a in r.app]
    alphas = [1 if a == "midas" else .85 for a in r.app]
    for yi, v, c, al in zip(y, r.median_h, cols, alphas):
        ax.barh(yi, v, color=c, alpha=al, height=.62)
    for yi, v, rate in zip(y, r.median_h, r.rate):
        h = (f"{v:.1f}" if v < 10 else f"{v:.0f}")
        if lang == "tr":
            h = h.replace(".", ",")
        ax.text(v + 1, yi, f"{h} {'sa' if lang == 'tr' else 'h'}  ·  %{rate*100:.0f} {t['replied']}" if lang == "tr"
                else f"{h} h  ·  {rate*100:.0f}% {t['replied']}", va="center", fontsize=10, color=INK)
    ax.set_yticks(y, [t["plat"][n] for n in r.name])
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, r.median_h.max() * 1.45)
    ax.set_xlabel(t["hours"])
    ax.grid(axis="y", visible=False)
    ax.set_title(t["reply_title"], loc="left", fontsize=13, fontweight="bold", pad=12)
    save(fig, lang, "reply_speed.png")
    return r


def chart_themes(df, lang):
    t = T[lang]
    neg = df[df.rating <= 2]
    rec = neg[neg.date >= "2025-01-01"]
    tab = {app: {k: rec[rec.app == app].tags.apply(lambda x: k in x).mean() * 100 for k in THEME_ORDER}
           for app in ("midas", "trading212", "robinhood")}
    tab = pd.DataFrame(tab).loc[THEME_ORDER]
    fig, ax = plt.subplots(figsize=(10, 5.4))
    y = np.arange(len(tab))[::-1] * 1.0
    h = .26
    for j, app in enumerate(("midas", "trading212", "robinhood")):
        ax.barh(y + (1 - j) * h, tab[app], height=h * .92, color=C[app], label=t["apps"][app],
                alpha=1)
    for yi, v in zip(y, tab["midas"]):
        ax.text(v + .4, yi + h, f"%{v:.0f}" if lang == "tr" else f"{v:.0f}%", va="center",
                fontsize=9.5, color=INK, fontweight="bold")
    lab = [THEMES[k]["label_tr" if lang == "tr" else "label_en"] for k in THEME_ORDER]
    ax.set_yticks(y, lab)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel(t["share"])
    ax.legend(frameon=False, loc="lower right")
    ax.set_title(t["theme_title"], loc="left", fontsize=13, fontweight="bold", pad=12)
    note = ("2025–2026, Android + iOS. Midas yorumları Türkçe, diğerleri İngilizce." if lang == "tr"
            else "2025–2026, Android + iOS. Midas reviews in Turkish, the others in English.")
    ax.text(1, -0.19, note, transform=ax.transAxes, ha="right", fontsize=8.5, color=INK2)
    save(fig, lang, "themes.png")
    return tab, rec.groupby("app").size().to_dict()


def chart_fees(lang):
    t = T[lang]
    x = np.linspace(5, 1000, 400)
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(x, 1.5 / x * 100, color=C["midas"], lw=2.4, label=t["midas_fee"])
    ax.plot(x, np.full_like(x, 0.15), color=C["trading212"], lw=2.4, label=t["t212_fee"])
    for v in (20, 50, 100, 500):
        p = 1.5 / v * 100
        ax.scatter([v], [p], color=C["midas"], s=28, zorder=3)
        s = f"{v} $ → %{p:.1f}".replace(".", ",") if lang == "tr" else f"${v} → {p:.1f}%"
        ax.annotate(s, (v, p), xytext=(8, 6), textcoords="offset points", fontsize=9.5, color=INK)
    ax.set_xscale("log")
    ax.set_xticks([5, 10, 20, 50, 100, 200, 500, 1000], ["5", "10", "20", "50", "100", "200", "500", "1000"])
    ax.set_ylim(0, 16)
    ax.set_xlabel(t["order"])
    ax.set_ylabel(t["feepct"])
    ax.legend(frameon=False, loc="upper right")
    ax.set_title(t["fee_title"], loc="left", fontsize=13, fontweight="bold", pad=12)
    note = ("Tek yönlü işlem ücreti. Midas'ta TL→USD çevirme makası dahil değil."
            if lang == "tr" else "One-way trading fee. Midas TRY→USD conversion spread not included.")
    ax.text(1, -0.27, note, transform=ax.transAxes, ha="right", fontsize=8.5, color=INK2)
    save(fig, lang, "fees.png")


def chart_crisis(df, lang):
    t = T[lang]
    m = df[(df.app == "midas") & (df.date >= "2026-08-03") & (df.date < "2026-11-30")]
    w = m.set_index("date").resample("W-SUN").agg(n=("rating", "size"), avg=("rating", "mean"),
                                                   ones=("rating", lambda s: int((s == 1).sum())))
    fig, ax = plt.subplots(figsize=(10, 3.8))
    x = w.index - pd.Timedelta(days=3)
    ax.bar(x, w["ones"], width=5, color=C["event"], label=t["ones"])
    ax.bar(x, w["n"] - w["ones"], bottom=w["ones"], width=5, color="#c9cef8", label=t["others"])
    ax.set_ylabel(t["reviews"])
    ev = pd.Timestamp("2026-09-17")
    ax.axvline(ev, color=C["event"], lw=1, ls=(0, (3, 3)))
    ax.text(ev + pd.Timedelta(days=4), 64, t["spk"], color=C["event"], fontsize=9.5, va="top")
    ax.set_ylim(0, 72)
    ax.legend(frameon=False, loc="upper right", fontsize=9.5)
    ax.grid(axis="x", visible=False)
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%d.%m"))
    ax.set_title(t["crisis_title"], loc="left", fontsize=13, fontweight="bold", pad=12)
    save(fig, lang, "crisis.png")
    return w


def main():
    df, n_chain = load()
    res = {"n_chain_removed": n_chain}
    res["counts"] = df.groupby(["app", "platform"]).size().rename("n").reset_index().to_dict("records")
    m = df[df.app == "midas"]
    lo = m[m.platform == "iOS"].date.min()
    same = m[m.date >= lo]
    res["midas_platform"] = {
        p: {"n": int(len(s)), "avg": round(float(s.rating.mean()), 2), "neg_share": round(float((s.rating <= 2).mean()), 3),
            "reply_rate": round(float(s.reply.notna().mean()), 3), "reply_median_h": round(float(s.reply_h.median()), 1)}
        for p, s in same.groupby("platform")}
    res["midas_window_start"] = str(lo.date())
    # ads backlash
    play = m[m.platform == "Android"].copy()
    play["ads"] = play.text.str.lower().str.contains("reklam")
    q = play.groupby(play.date.dt.to_period("Q")).ads.mean()
    res["ads_share"] = {str(k): round(float(v) * 100, 1) for k, v in q.items() if k >= pd.Period("2025Q1")}
    r26 = play[play.date >= "2026-01-01"]
    res["ads_avg_rating_2026"] = round(float(r26[r26.ads].rating.mean()), 2)
    res["non_ads_avg_rating_2026"] = round(float(r26[~r26.ads].rating.mean()), 2)
    # negative share by half-year
    play["half"] = np.where(play.date < "2025-10-01", "a", np.where(play.date < "2026-06-01", "b", "c"))
    res["neg_share_periods"] = {
        "2025-04..09": round(float((play[(play.date >= "2025-04-01") & (play.date < "2025-10-01")].rating <= 2).mean()) * 100, 1),
        "2026-06..12": round(float((play[play.date >= "2026-06-01"].rating <= 2).mean()) * 100, 1)}
    for lang in ("tr", "en"):
        g = chart_trend(df, lang)
        rep = chart_reply(df, lang)
        tab, nneg = chart_themes(df, lang)
        chart_fees(lang)
        w = chart_crisis(df, lang)
    res["quarterly"] = {str(k): {c: (None if pd.isna(v) else round(float(v), 2)) for c, v in row.items()} for k, row in g.iterrows()}
    res["reply"] = rep.to_dict("records")
    res["themes_neg_2025_26"] = tab.round(1).to_dict()
    res["neg_counts_2025_26"] = {k: int(v) for k, v in nneg.items()}
    res["crisis_weekly"] = {str(k.date()): {c: (None if pd.isna(v) else round(float(v), 2)) for c, v in row.items()} for k, row in w.iterrows()}
    (ROOT / "results.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False, indent=1)[:4000])


if __name__ == "__main__":
    main()
