# Midas user research

An independent case study of what Midas users say in Google Play and App Store reviews, Android and iOS side by side, compared with Trading 212 (UK) and Robinhood (US).

**Live page:** https://brutusofficial.github.io/midas-user-research/ (Turkish, with an English version)  
**CV:** [Furkan_Emircan_Oztuna_CV.pdf](cv/Furkan_Emircan_Oztuna_CV.pdf)

## Key findings

- **Android vs iOS.** Over the same period, written iOS reviews average 3.37 stars against 3.68 on Android, and 35% are 1–2 stars against 27%.
- **Reply speed.** Midas replies to Android reviews in a median 0.9 hours, close to Robinhood and far faster than Trading 212, but iOS reviews wait a median 47 hours.
- **Fees.** In 2025–2026, 15% of 1–2 star Midas reviews are about fees, against 3% for Trading 212. A flat USD 1.50 fee is 7.5% of a USD 20 order.
- **A market-wide crisis.** In the week of the Capital Markets Board's fund liquidation decision (17 September 2026), 1-star reviews rose to four times a normal week.
- **Data hygiene.** 554 copy-pasted "personal data" chain posts were removed before the analysis.

## Data

| App | Google Play | App Store |
| --- | ---: | ---: |
| Midas (TR) | 7,888 | 1,640 |
| Trading 212 (GB) | 6,000 | 981 |
| Robinhood (US) | 6,000 | 1,840 |

Raw reviews are not committed. To rebuild:

```
pip install google-play-scraper pandas requests matplotlib
python src/collect_midas.py          # Google Play
python src/collect_appstore.py       # App Store RSS (Trading 212)
python src/collect_appstore_full.py  # App Store with company replies
# move the CSVs into src/data/, then
python src/analyze.py && python src/build_page.py
```

## Limits

Reviewers are not a random sample of users. Trading 212 and Robinhood work in different markets under different rules. Everything comes from public sources; I have no access to internal data. Not affiliated with Midas.

Furkan Emircan Öztuna · [LinkedIn](https://www.linkedin.com/in/emircanoztuna/)
