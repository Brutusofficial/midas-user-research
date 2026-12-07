"""Build the Midas case-study page in Turkish (index.html) and English (en.html)."""
import json
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT.parent
R = json.loads((ROOT / "results.json").read_text())
plat = R["midas_platform"]
th = R["themes_neg_2025_26"]
GH = "https://github.com/Brutusofficial/midas-user-research"


def pct(v, lang, d=0):
    s = f"{v:.{d}f}"
    return f"%{s.replace('.', ',')}" if lang == "tr" else f"{s}%"


def num(v, lang, d=1):
    s = f"{v:.{d}f}"
    return s.replace(".", ",") if lang == "tr" else s


def strings(L):
    tr = L == "tr"
    n_midas = sum(c["n"] for c in R["counts"] if c["app"] == "midas")
    n_all = sum(c["n"] for c in R["counts"])
    fmt = (lambda v: f"{v:,}".replace(",", ".")) if tr else (lambda v: f"{v:,}")
    a, i = plat["Android"], plat["iOS"]
    m = th["midas"]
    return {
        "lang": L,
        "title": "Midas Kullanıcı Araştırması" if tr else "Midas User Research",
        "desc": ("Midas'ın Google Play ve App Store yorumlarının Trading 212 ve Robinhood ile karşılaştırmalı analizi."
                 if tr else "An analysis of Midas reviews on Google Play and the App Store, compared with Trading 212 and Robinhood."),
        "nav_cs": "Vaka analizi" if tr else "Case study",
        "nav1": "Android ve iOS" if tr else "Android vs iOS",
        "nav2": "Rakipler" if tr else "Competitors",
        "nav3": "Öneriler" if tr else "Recommendations",
        "tr_on": ' class="on" aria-current="page"' if tr else "",
        "en_on": "" if tr else ' class="on" aria-current="page"',
        "eyebrow": ("Bağımsız vaka analizi · Midas ile bağlantılı değildir" if tr
                    else "Independent case study · Not affiliated with Midas"),
        "h1a": "Kullanıcılar Midas'ı neden seviyor,",
        "h1b": "neden kızıyor?",
        "h1a_en": "Why users love Midas,",
        "h1b_en": "and why they get angry.",
        "hero_p": (f"{fmt(n_midas)} Midas yorumu, Android ve iOS ayrı ayrı. Trading 212 (İngiltere) ve Robinhood (ABD) ile yan yana. Toplam {fmt(n_all)} yorum."
                   if tr else f"{fmt(n_midas)} Midas reviews, Android and iOS side by side, compared with Trading 212 (UK) and Robinhood (US). {fmt(n_all)} reviews in total."),
        "scroll": "Aşağı kaydır" if tr else "Scroll",
        # big statements
        "s1_big": f"{num(i['reply_median_h'], L, 0)} {'saat' if tr else 'hours'}",
        "s1_p": ("iOS'taki bir yoruma Midas'ın cevap vermesi için geçen medyan süre." if tr
                 else "Median time for Midas to reply to an iOS review."),
        "s1_s": (f"Android'de aynı süre {num(a['reply_median_h'], L)} saat. Android tarafı rakiplerin hepsinden hızlı; iOS tarafı geride kalıyor."
                 if tr else f"On Android it is {num(a['reply_median_h'], L)} hours, faster than both competitors. iOS is where Midas falls behind."),
        "s2_big": pct(m["fees"], L),
        "s2_p": ("2025–2026'daki 1–2 yıldızlı Midas yorumlarında komisyon ve ücret konusunun payı." if tr
                 else "Share of 1–2 star Midas reviews in 2025–2026 that are about fees."),
        "s2_s": (f"Trading 212'de bu oran {pct(th['trading212']['fees'], L)}. ABD hisselerindeki sabit 1,5 dolarlık ücret, küçük alımlarda tutarın büyük bir parçası oluyor."
                 if tr else f"For Trading 212 it is {pct(th['trading212']['fees'], L)}. The flat USD 1.50 fee on US stocks is a big share of a small order."),
        "s3_big": "×4",
        "s3_p": ("17 Eylül haftasında 1 yıldızlı yorum sayısı, normal bir haftanın dört katına çıktı." if tr
                 else "In the week of 17 September, 1-star reviews jumped to four times a normal week."),
        "s3_s": ("Sebep uygulamanın kendisi değildi: SPK'nın fon tasfiyesi kararı bütün piyasayı etkiledi. Ama kullanıcılar öfkesini kullandığı uygulamaya yöneltti."
                 if tr else "The cause was not the app: the Capital Markets Board's fund liquidation decision hit the whole market. But users blamed the app they were using."),
        # sec 1
        "k1": "01 · Android ve iOS" if tr else "01 · Android vs iOS",
        "h_1": "Aynı uygulama, iki farklı deneyim." if tr else "Same app, two different experiences.",
        "l_1": (f"{R['midas_window_start'][:4]}'den bu yana aynı dönemde karşılaştırdığımda iOS kullanıcıları belirgin şekilde daha mutsuz. Fark son iki çeyrekte açıldı: Android'de ortalama {num(R['quarterly']['2026Q4']['Android'], L)}, iOS'ta {num(R['quarterly']['2026Q4']['iOS'], L)}."
                if tr else f"Comparing the same period since {R['midas_window_start'][:4]}, iOS users are clearly less happy. The gap opened in the last two quarters: an average of {num(R['quarterly']['2026Q4']['Android'], L)} on Android against {num(R['quarterly']['2026Q4']['iOS'], L)} on iOS."),
        "c_1": ("Yalnızca yazılı yorumlar; mağazadaki genel puan (yalnızca yıldız verenler dahil) daha yüksek." if tr
                else "Written reviews only; the overall store rating, which includes star-only ratings, is higher."),
        "t_avg": "Ortalama puan" if tr else "Average rating",
        "t_neg": "1–2 yıldızlı yorum payı" if tr else "Share of 1–2 star reviews",
        "t_rate": "Cevaplanan yorum" if tr else "Reviews answered",
        "t_time": "Medyan cevap süresi" if tr else "Median time to reply",
        "a_avg": num(a["avg"], L, 2), "i_avg": num(i["avg"], L, 2),
        "a_neg": pct(a["neg_share"] * 100, L), "i_neg": pct(i["neg_share"] * 100, L),
        "a_rate": pct(a["reply_rate"] * 100, L), "i_rate": pct(i["reply_rate"] * 100, L),
        "a_time": f"{num(a['reply_median_h'], L)} {'sa' if tr else 'h'}", "i_time": f"{num(i['reply_median_h'], L, 0)} {'sa' if tr else 'h'}",
        "h_1b": "Cevap hızında Android birinci, iOS geride." if tr else "Fastest on Android, behind on iOS.",
        "l_1b": ("Midas Android'deki yorumlara bir saat içinde cevap veriyor; bu, Robinhood'a yakın ve Trading 212'den çok daha hızlı. iOS'ta ise bir yorumun cevabı iki gün sürüyor. Çözümü ürün değil süreç: aynı ekip, aynı hedef süre."
                 if tr else "Midas answers Android reviews within an hour, close to Robinhood and far faster than Trading 212. On iOS an answer takes two days. The fix is a process, not a feature: same team, same target time."),
        # sec 2
        "k2": "02 · Rakiplerle karşılaştırma" if tr else "02 · Against the competition",
        "h_2": "Midas'ın zayıf noktası ücretler. Güçlü noktası parayı taşımak." if tr else "Midas's weak spot is fees. Its strength is moving money.",
        "l_2": (f"1–2 yıldızlı yorumları aynı konu listesiyle etiketledim. Para yatırma ve çekme şikâyetleri Midas'ta {pct(m['money_movement'], L)}, Trading 212 ve Robinhood'da {pct(th['trading212']['money_movement'], L)}–{pct(th['robinhood']['money_movement'], L)}. Müşteri desteği ve güncelleme şikâyetleri de rakiplerden düşük. Tek açık fark ücretler."
                if tr else f"I tagged 1–2 star reviews with the same topic list. Deposit and withdrawal complaints are {pct(m['money_movement'], L)} for Midas against {pct(th['trading212']['money_movement'], L)}–{pct(th['robinhood']['money_movement'], L)} for Trading 212 and Robinhood. Support and redesign complaints are also lower. The one clear gap is fees."),
        "c_2": ("Midas yorumları Türkçe, diğerleri İngilizce; iki dil için aynı konuların karşılığı olan ifade listeleri kullandım ve örnekleri okuyarak kontrol ettim."
                if tr else "Midas reviews are Turkish, the others English; I used matching phrase lists for both languages and checked samples by reading them."),
        # sec 3 fees + prototype
        "k3": "03 · Ücretler" if tr else "03 · Fees",
        "h_3": "1,5 dolar az görünüyor. 20 dolarlık bir alımda %7,5 ediyor." if tr else "USD 1.50 looks small. On a USD 20 order it is 7.5%.",
        "l_3": ("Midas'ın kendi sitesine göre ABD hisselerinde işlem ücreti sabit 1,5 dolar, piyasa genelinde ise 15 dolar. Büyük alımlar için bu çok iyi bir fiyat. Ama parça hisseyle 10–50 dolarlık alım yapan yeni yatırımcı için ücret, tutarın %3–15'i ediyor ve bunu çoğu zaman işlemden sonra fark ediyor."
                if tr else "According to Midas's own pricing page, the US trading fee is a flat USD 1.50, against USD 15 at the market. For large orders that is a great price. But for a new investor buying USD 10–50 of fractional shares, the fee is 3–15% of the order, and they often notice it only after the trade."),
        "h_proto": "Konsept: ücreti alımdan önce yüzde olarak göstermek" if tr else "Concept: show the fee as a share of the order before buying",
        "p_proto": ("Tutarı değiştir: ücretin tutara oranı anında değişiyor. Oran yüksekse ekran kullanıcıyı uyarıyor ve aynı ücretle daha verimli bir tutar öneriyor. Bu bir konsept prototiptir, gerçek Midas arayüzü değildir."
                    if tr else "Change the amount: the fee's share of the order updates instantly. When it is high, the screen warns the user and suggests a more efficient amount for the same fee. This is a concept prototype, not the real Midas interface."),
        "ph_buy": "Alım" if tr else "Buy",
        "ph_stock": "Örnek ABD hissesi" if tr else "Example US stock",
        "ph_amount": "Tutar" if tr else "Amount",
        "ph_fee": "İşlem ücreti" if tr else "Trading fee",
        "ph_share": "Ücretin tutara oranı" if tr else "Fee as share of order",
        "ph_total": "Toplam" if tr else "Total",
        "ph_btn": "Alımı onayla" if tr else "Confirm purchase",
        "ph_note": "Konsept · gerçek uygulama değildir" if tr else "Concept · not the real app",
        "m_test": ("Nasıl test edilir: A/B test. Ölçülecekler: alım ekranından çıkma oranı, küçük alımların ortalama tutarı, ücret şikâyeti oranı ve 30 günlük aktif kalma."
                   if tr else "How to test: an A/B test. Measure purchase-screen exit rate, average size of small orders, the share of fee complaints and 30-day retention."),
        # sec 4 crisis
        "k4": "04 · Kriz anı" if tr else "04 · A crisis week",
        "h_4": "Sorun piyasadaydı, puanı uygulama kaybetti." if tr else "The problem was in the market. The app lost the rating.",
        "l_4": ("SPK 17 Eylül 2026'da yedi portföy yönetim şirketinin 131 fonunu tasfiyeye aldı ve bu fonlar TEFAS'ta işleme kapandı. O hafta Midas 66 yorum aldı, 48'i 1 yıldızdı ve ortalama 1,9'a düştü. Yorumların çoğu “emrimi iletmediniz, iptal ettiniz” diyor. Kullanıcı neyin, kimin kararıyla olduğunu uygulamanın içinde göremediğinde suçu uygulamaya yazıyor. Puan sonrasında da kriz öncesine dönmedi."
                if tr else "On 17 September 2026 the Capital Markets Board (SPK) put 131 funds of seven asset managers into liquidation and closed them to trading on TEFAS. That week Midas got 66 reviews, 48 of them 1-star, and the average fell to 1.9. Most say “you didn't send my order, you cancelled it”. When users cannot see inside the app what happened and whose decision it was, they blame the app. The rating has not returned to its pre-crisis level."),
        "c_4": "Haftalık, Android ve iOS birlikte." if tr else "Weekly, Android and iOS together.",
        # sec 5 ads + data hygiene + my view
        "k5": "05 · Diğer bulgular" if tr else "05 · Other findings",
        "h_5": "Üç küçük ama net sinyal." if tr else "Three small but clear signals.",
        "f1_h": "Reklamlar, kullanmayanları kızdırıyor." if tr else "Ads are angering people who don't use the app.",
        "f1_p": (f"Reklamdan şikâyet eden yorumlar 2025'in 3. çeyreğinde {pct(R['ads_share']['2025Q3'], L, 1)} iken bu çeyrekte {pct(R['ads_share']['2026Q4'], L, 1)}. Bu yorumların ortalaması {num(R['ads_avg_rating_2026'], L)}, diğerlerininki {num(R['non_ads_avg_rating_2026'], L)}. Çoğu, oyunlarda ve videolarda geçilemeyen reklamları gören ve uygulamayı hiç kullanmamış kişilerden."
                 if tr else f"Reviews complaining about ads went from {pct(R['ads_share']['2025Q3'], L, 1)} in Q3 2025 to {pct(R['ads_share']['2026Q4'], L, 1)} this quarter. They average {num(R['ads_avg_rating_2026'], L)} stars against {num(R['non_ads_avg_rating_2026'], L)} for the rest. Most come from people who saw unskippable ads in games and videos and never used the app."),
        "f2_h": "Haberler geç geliyor." if tr else "News arrives late.",
        "f2_p": ("Aktif bir kullanıcı olarak en çok bunu hissediyorum: bir hisse haberi Midas'a düşmeden çok önce internette bulunabiliyor. Yorumlarda da aynı şikâyet var (“beş gün önceki haber yeniymiş gibi veriliyor”, “önemli bildirimler saatler sonra geliyor”). Az sayıda ama ABD hissesi alan kullanıcılar için kritik."
                 if tr else "As an active user, this is what I feel most: news about a stock is often online long before it reaches Midas. Reviews say the same (“five-day-old news shown as new”, “important updates arrive hours later”). It is a small theme, but it matters to users who trade US stocks."),
        "f3_h": f"{R['n_chain_removed']} yorum analizden çıkarıldı." if tr else f"{R['n_chain_removed']} reviews removed before the analysis.",
        "f3_p": ("2025'te zincir mesaj gibi yayılan, kelimesi kelimesine aynı bir “kişisel verilerimin kullanılmasına rıza göstermiyorum” metni yüzlerce kez yorum olarak yazılmış, çoğu 5 yıldızla. Ürünle ilgili olmadığı için bunları ayırdım; yoksa 2025'teki puan artışı olduğundan büyük görünecekti."
                 if tr else "In 2025 a word-for-word “I do not consent to the use of my personal data” text spread like a chain message and was posted hundreds of times as a review, mostly with 5 stars. It says nothing about the product, so I removed it; otherwise the 2025 rating rise would look bigger than it was."),
        "me_h": "Kendi gözümden" if tr else "My own view",
        "me_p": ("Midas'ı aktif olarak, çoğunlukla ABD hisseleri için kullanıyorum. En sevdiğim şey sade arayüzü; yorumlarda da en çok övülen şey bu. Eksik bulduğum şey analiz ve haberler: daha geniş kaynaklardan, daha hızlı haber akışı ABD hissesi alan biri için büyük fark yaratır."
                 if tr else "I use Midas actively, mostly for US stocks. What I like most is the clean interface, which is also what reviews praise most. What I miss is analysis and news: a faster feed from a wider range of sources would make a big difference for someone buying US stocks."),
        # recs
        "k6": "06 · Öneriler" if tr else "06 · Recommendations",
        "h_6": "Neyi, hangi metrikle test ederdim?" if tr else "What I would test, and how I'd measure it.",
        "recs": [
            (("iOS'ta da bir saatte cevap.", "iOS yorumlarına Android'deki hedef süreyle cevap vermek. Ölçüt: iOS medyan cevap süresi 2 saatin altında, iOS ile Android arasındaki puan farkı."),
             ("Reply on iOS within an hour too.", "Answer iOS reviews to the same target time as Android. Metric: iOS median reply time under 2 hours, and the rating gap between iOS and Android.")),
            (("Ücreti alımdan önce yüzde olarak göstermek.", "Yukarıdaki konsepti A/B test etmek. Ölçüt: ücret şikâyeti payı, alım ekranından çıkış, küçük alımların ortalama tutarı."),
             ("Show the fee as a percentage before buying.", "A/B test the concept above. Metrics: share of fee complaints, purchase-screen exits, average size of small orders.")),
            (("Küçük ve düzenli alımlar için ücret modeli denemek.", "Yorumlarda hisseler için düzenli alım isteniyor ve küçük tutarlarda 1,5 doların bunu anlamsız kılacağı söyleniyor. Örneğin ayda tek ücretli bir plan denenebilir. Ölçüt: plana katılım, 90 günlük aktif kalma, kullanıcı başına gelir."),
             ("Try a fee model for small, recurring orders.", "Reviews ask for recurring buys of stocks and point out that USD 1.50 makes small recurring orders pointless. A plan with one monthly fee could be tested. Metrics: plan adoption, 90-day retention, revenue per user.")),
            (("Kriz anında uygulama içinde durum ekranı.", "Piyasa çapında bir olayda ana sayfada açıklama ve her emir için “iletildi → karşı tarafa ulaştı → sonuç ve neden” zaman çizelgesi. Ölçüt: olay haftasındaki 1 yıldız payı ve destek talebi sayısı."),
             ("An in-app status screen for crisis moments.", "During a market-wide event, an explanation on the home screen and, for every order, a timeline of “sent → received → result and reason”. Metrics: share of 1-star reviews and support tickets in the event week.")),
            (("Reklam sıklığını sınırlamak.", "Oyun içi ve video reklamlarda kişi başına gösterim sınırı. Ölçüt: reklamdan şikâyet eden yorumların payı ve mağaza puanı."),
             ("Cap ad frequency.", "A per-person cap on in-game and video ad impressions. Metrics: share of reviews complaining about ads, and the store rating.")),
            (("Haberleri hızlandırmak.", "Haberin kaynakta yayınlanması ile uygulamaya düşmesi arasındaki süreyi ölçüp kaynak sayısını artırmak. Ölçüt: medyan haber gecikmesi, haber ekranının kullanımı."),
             ("Speed up the news feed.", "Measure the time between a story's publication and its arrival in the app, and add sources. Metrics: median news delay, and use of the news screen.")),
        ],
        # method
        "k7": "Yöntem" if tr else "Method",
        "mh1": "Nasıl yaptım" if tr else "How I did it",
        "mp1": ("Google Play yorumlarını google-play-scraper ile, App Store yorumlarını Apple'ın herkese açık yorum akışlarından Python ile topladım; şirketlerin cevaplarını ve cevap zamanlarını da aldım. Yorumları Türkçe ve İngilizce ifade listeleriyle konularına göre etiketledim ve rastgele örnekleri okuyarak kontrol ettim. Ücret karşılaştırması Midas'ın ve Trading 212'nin kendi yayımladığı fiyatlara dayanıyor."
                if tr else "I collected Google Play reviews with google-play-scraper and App Store reviews from Apple's public review feeds in Python, including the companies' replies and reply times. I tagged reviews by topic with Turkish and English phrase lists and checked random samples by reading them. The fee comparison uses the prices Midas and Trading 212 publish themselves."),
        "mh2": "Sınırlar" if tr else "Limits",
        "mp2": ("Yorum yazanlar kullanıcıların rastgele bir örneği değil ve olumsuz deneyim yaşayanlar daha çok yazıyor. Trading 212 ve Robinhood farklı pazarlarda, farklı kurallarla çalışıyor. Midas'ın döviz makası ücret karşılaştırmasına dahil değil. Şirket içi verilere erişimim yok; buradaki her şey herkese açık verilerden geliyor."
                if tr else "Reviewers are not a random sample of users, and people with bad experiences write more. Trading 212 and Robinhood work in different markets under different rules. Midas's currency spread is not included in the fee comparison. I have no access to internal data; everything here comes from public sources."),
        "foot_p": ("Veri Bilimi (FinTech) Yüksek Lisans, University of Greenwich · Endüstri Mühendisi · İstanbul"
                   if tr else "MSc Data Science (FinTech), University of Greenwich · Industrial Engineer · Istanbul"),
        "b_code": "GitHub'da kod" if tr else "Code on GitHub",
        "b_cv": "CV'mi aç (PDF)" if tr else "Open my CV (PDF)",
        "b_more": "Diğer çalışmalarım" if tr else "More of my work",
    }


TPL = (ROOT / "page_template.html").read_text()


def render(L):
    s = strings(L)
    h1 = (f'{s["h1a"]} <span class="grad">{s["h1b"]}</span>' if L == "tr"
          else f'{s["h1a_en"]} <span class="grad">{s["h1b_en"]}</span>')
    recs = "\n".join(
        f'    <li class="reveal"><div><h3>{(r[0] if L == "tr" else r[1])[0]}</h3><p>{(r[0] if L == "tr" else r[1])[1]}</p></div></li>'
        for r in s["recs"])
    out = TPL.replace("{{H1}}", h1).replace("{{RECS}}", recs).replace("{{GH}}", GH)
    for k, v in s.items():
        if isinstance(v, str):
            out = out.replace("{{" + k + "}}", v)
    assert "{{" not in out, out[out.index("{{"):out.index("{{") + 40]
    return out


def main():
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(render("tr"))
    (SITE / "en.html").write_text(render("en"))
    print("ok")


if __name__ == "__main__":
    main()
