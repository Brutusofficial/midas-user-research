"""Theme dictionary shared by the Midas / Trading 212 / Robinhood review analysis.

Each theme has Turkish patterns (Midas reviews are Turkish) and English patterns
(Trading 212 and Robinhood reviews are English). Patterns are lower-case regexes.
"""
import re

THEMES = {
    "bugs": {
        "label_tr": "Hata, çökme, giriş sorunu",
        "label_en": "Bugs, crashes, can't log in",
        "tr": r"hata ver|hatası var|hata alıyorum|çök|donuyor|dondu|uygulama açılmıyor|açılmıyor|giriş yapamı|giremiyorum|girilmiyor|giriş yapamad|erişemiyorum|bağlantı sorun|sistem (çalışmı|çöktü|hata)|kasıyor|bug|yüklenmiyor|takılıyor|bakım|seans (saatinde|içinde|esnasında)|borsa saatinde|teknik (sorun|problem|arıza)",
        "en": r"\bbug|crash|freez|glitch|won'?t (open|load)|doesn'?t (open|load)|can'?t log ?in|cannot log ?in|unable to log ?in|log ?in (issue|problem)|keeps (logging|crashing)|outage|\bdown\b|not loading|stuck on",
    },
    "onboarding": {
        "label_tr": "Hesap açma ve kimlik doğrulama",
        "label_en": "Sign-up and ID verification",
        "tr": r"kayıt ol|üye ol|üyelik|hesap aç|hesabımı aç|kimlik|görüntülü görüşme|doğrulama|onaylanmadı|onay bekl|telefon numar",
        "en": r"verif|sign ?up|signing up|open (an |my )?account|account (opening|approval)|approved|kyc|\bid\b|identity|document",
    },
    "fees": {
        "label_tr": "Komisyon ve ücretler",
        "label_en": "Fees and commissions",
        "tr": r"komisyon|ücret|masraf|kesinti|1[.,]5 ?(\$|dolar)|pahalı",
        "en": r"\bfees?\b|commission|charg|expensive|spread",
    },
    "fx": {
        "label_tr": "Döviz çevirme ve kur farkı",
        "label_en": "Currency conversion",
        "tr": r"makas|kur fark|dolar(a| ?ı)? çevir|döviz|kur(u|dan)? ",
        "en": r"fx fee|currency conversion|exchange rate|conversion fee|convert",
    },
    "money_movement": {
        "label_tr": "Para yatırma ve çekme",
        "label_en": "Deposits and withdrawals",
        "tr": r"para çek|parayı çek|paramı çek|para yatır|parayı yatır|bakiye(m|ye)? (gel|geçme|aktar)|havale|eft|fast ile|hesabıma (gel|geç)|aktarılma",
        "en": r"withdraw|deposit|transfer|bank account|payout|funds (not|never)|my money",
    },
    "order_types": {
        "label_tr": "Eksik emir tipleri (stop, zincir emir)",
        "label_en": "Missing order types",
        "tr": r"stop|zincir emir|kar al|kâr al|emir tip|emir çeşi|şartlı emir|iz süren",
        "en": r"stop[- ]?loss|limit order|order type|trailing|take profit",
    },
    "charts_data": {
        "label_tr": "Grafik, veri ve analiz araçları",
        "label_en": "Charts, data and research tools",
        "tr": r"grafik|mum|indikatör|teknik analiz|derinlik|bilanço|karşılaştırma|veri(ler)? gecik|anlık değil|gecikmeli",
        "en": r"chart|indicator|candle|technical analysis|research|data (is |are )?(delayed|wrong)|real[- ]time",
    },
    "execution": {
        "label_tr": "Emir gerçekleşmedi, fiyat sorunu",
        "label_en": "Order execution and pricing",
        "tr": r"emir\w* (gerçekleşme|iletilme|gitme|geçme|reddet|iptal)|(alım|satış|alış)\w* (gerçekleşme|yapamı|yapılmadı)|satamad|satamıyorum|satış yapamı|hisse alamı|limit (alım|satış|emir)\w* (rezalet|sorun|sıkıntı)|kafasına göre (bir )?fiyat|geç (iletil|gerçekleş)",
        "en": r"order (didn'?t|did not|wasn'?t|never) (go|fill|execute)|not (filled|executed)|couldn'?t (sell|buy)|can'?t (sell|buy)|slippage|halted",
    },
    "redesign": {
        "label_tr": "Güncelleme ve arayüz değişikliği",
        "label_en": "Updates and redesigns",
        "tr": r"güncelleme|eski hal|yeni tasarım|arayüz|menü|kaldırıldı|kaldırmışsınız|geri gelsin|geri getir",
        "en": r"update|redesign|new (ui|design|layout)|bring back|old version|removed",
    },
    "support": {
        "label_tr": "Müşteri desteği",
        "label_en": "Customer support",
        "tr": r"destek|müşteri hizmet|müşteri temsilci|temsilci|cevap ala|cevap verilm|cevap vermiyor|dönüş yok|dönüş yapılma|geri dönüş|mail at|e-?posta",
        "en": r"support|customer service|no response|never (replied|responded)|chat",
    },
    "ipo": {
        "label_tr": "Halka arz talebi",
        "label_en": "IPO access",
        "tr": r"halka ?arz",
        "en": r"\bipo",
    },
    "account_close": {
        "label_tr": "Hesap kapatma / silme",
        "label_en": "Closing an account",
        "tr": r"hesab\w* (kapat|sil|iptal)|üyeliğ\w* (iptal|sil)|hesap kapatma|hesap silme",
        "en": r"close (my )?account|closing (my )?account|delete (my )?account",
    },
    "praise_easy": {
        "label_tr": "Kolay ve kullanışlı",
        "label_en": "Easy to use",
        "tr": r"kolay|kullanışlı|sade|anlaşılır|pratik|kullanıcı dostu|basit",
        "en": r"easy|simple|user[- ]friendly|intuitive|clean|straightforward",
    },
    "praise_access": {
        "label_tr": "ABD borsasına erişim, parça hisse",
        "label_en": "Market access, fractional shares",
        "tr": r"abd|amerika|yurt ?dışı|parça hisse|kesirli",
        "en": r"fractional|global market|us stocks|uk stocks|isa\b|interest on cash",
    },
}


def tag(text: str, lang: str) -> list[str]:
    t = (text or "").lower()
    return [k for k, v in THEMES.items() if re.search(v[lang], t)]


# Copy-paste "personal data disclaimer" posts that spread as a chain message in 2025.
# They are not product feedback, so they are removed before any analysis.
CHAIN_RE = re.compile(r"kişisel bilgilerimi.*(yasa ?dışı|rıza|adıma)", re.S)


def is_chain(text: str) -> bool:
    return bool(CHAIN_RE.search((text or "").lower()))
