# US Rat Complaint Atlas

An open-source, static web map of **3,460,735 official rat and rodent 311 service records** from **18 US cities**, pulled directly from municipal open-data APIs (Socrata, ArcGIS and CKAN). No scraping, no paid APIs, no synthetic data and no estimates.

**Live map:** <https://matrixneoaiagent.github.io/us-rat-atlas/>  
**Built for:** [poidh bounty #1570](https://poidh.xyz/base/bounty/1570)

![screenshot](screenshot.png)

## Coverage

All counts below were fetched and verified on **2026-11-29 UTC**. They are the full server-side counts for each city's published rodent/rat category, not a sample.

| City | Full records | Complaint-oriented | Date range | Mapped sample | Official dataset(s) |
|---|---:|---:|---|---:|---|
| Baltimore, MD | 1,922,743 | 145,522 | 2010-01-01 → 2026-12-31 | 7,000 | [Baltimore 311 Customer Service Requests, yearly](https://data.baltimorecity.gov/datasets/baltimore::311-customer-service-requests-2022/about) |
| Chicago, IL | 711,971 | 711,971 | 1999-11-29 → 2026-11-28 | 23,986 | [Chicago 311 Rodent Baiting, historical](https://data.cityofchicago.org/d/97t6-zrhs)<br>[Chicago 311 Service Requests, current](https://data.cityofchicago.org/d/v6vf-nfxy) |
| New York City, NY | 517,723 | 517,723 | 2010-01-01 → 2026-11-26 | 24,000 | [NYC 311 Service Requests, 2010-2019](https://data.cityofnewyork.us/d/76ig-c548)<br>[NYC 311 Service Requests, 2020-present](https://data.cityofnewyork.us/d/erm2-nwe9) |
| Washington, DC | 150,384 | 150,384 | 2009-01-01 → 2026-12-31 | 12,000 | [DC 311 City Service Requests, yearly](https://opendata.dc.gov/datasets/DCGIS::311-city-service-requests-in-2025/about) |
| Buffalo, NY | 39,144 | 39,144 | 2008-07-29 → 2020-07-14 | 12,000 | [Buffalo Rodent Control, 2008-present](https://data.buffalony.gov/d/xgmb-fjh5) |
| Detroit, MI | 27,180 | 27,180 | 2017-06-14 → 2026-11-27 | 6,000 | [Improve Detroit service requests](https://data.detroitmi.gov/datasets/detroitmi::improve-detroit-issues/about) |
| Kansas City, MO | 20,177 | 20,177 | 2007-01-04 → 2026-11-20 | 3,351 | [Kansas City 311 Call Center requests](https://data.kcmo.org/d/d4px-6rwg) |
| Baton Rouge, LA | 18,345 | 18,345 | 2019-02-07 → 2026-11-25 | 12,000 | [Baton Rouge Mosquito and Rodent Service Requests](https://data.brla.gov/d/bktv-u9ua) |
| Somerville, MA | 14,811 | 14,811 | 2015-07-04 → 2026-11-27 | 0 | [Somerville 311 Service Requests](https://data.somervillema.gov/d/4pyi-uqq6) |
| New Orleans, LA | 12,668 | 12,668 | 2019-01-01 → 2026-11-24 | 12,000 | [New Orleans 311 OPCD Calls, 2012-present](https://data.nola.gov/d/2jgv-pqrq) |
| Pittsburgh, PA | 7,369 | 7,369 | 2015-04-30 → 2025-01-28 | 7,271 | [Pittsburgh 311 Data Archive](https://data.wprdc.org/dataset/311-data) |
| Cincinnati, OH | 5,279 | 5,279 | 2006-07-10 → 2026-11-25 | 0 | [Cincinnati 311 Non-Emergency Service Requests](https://data.cincinnati-oh.gov/d/gcej-gmiw) |
| Cambridge, MA | 5,233 | 5,233 | 2013-10-03 → 2026-11-27 | 5,233 | [Cambridge Commonwealth Connect Rodent Sightings](https://data.cambridgema.gov/d/uz4w-baz5) |
| San Francisco, CA | 3,956 | 3,956 | 2010-01-26 → 2024-06-10 | 3,956 | [San Francisco 311 Cases](https://data.sf.gov/d/vw6y-z8j6) |
| Norfolk, VA | 2,012 | 2,012 | 2019-10-02 → 2026-11-24 | 0 | [Norfolk MyNorfolk 311](https://data.norfolk.gov/d/nbyu-xjez) |
| Boston, MA | 855 | 855 | 2011-11-21 → 2016-05-20 | 855 | [Boston 311 Open311 requests](https://data.boston.gov/dataset/311-service-requests) |
| Dallas, TX | 665 | 665 | 2002-09-30 → 2019-12-15 | 631 | [Dallas 311 Service Requests, 2000-present](https://www.dallasopendata.com/d/4n3h-rfqm) |
| Hartford, CT | 220 | 220 | 2026-01-02 → 2026-11-02 | 0 | [Hartford 311 Service Requests, current year](https://data.hartford.gov/) |
| **Total** | **3,460,735** | **1,683,514** | **1999–2026** | **130,283** | **20 datasets** |

**Complaint-oriented** subtracts Baltimore's 1,777,221 explicitly proactive `SW-Rat Rubout Proactive` work orders. Baltimore's number is therefore 1,922,743 total / 145,522 complaint-oriented. Every other city's published category is counted in full; some categories include inspections or vector-control requests as noted below.

## What it does

- **68,334 grid cells** (~110 m) built from **130,283 geolocated sample records**, so the page stays fast while the full counts remain visible.
- City filter, exact year-range filter and a **full-records-by-year chart** (official counts, not a sample).
- **Heat** and **bubble** layers; click a bubble for city, year and cell count.
- One-click **"Exclude Baltimore proactive baiting"** to see complaint-oriented density.
- CSV export of the filtered grid, including latitude, longitude and counts.
- **Data sources panel** with every official dataset link, exact query notes and date coverage.
- Repeatable Python fetcher (`fetch_data.py`) plus `check_sources.py` and `build_yearly.py`; add a city with one config block in `sources.py`.

## Live site

<https://matrixneoaiagent.github.io/us-rat-atlas/>

## Run locally

```bash
python3 -m http.server 8711
# open http://127.0.0.1:8711/
```

Refresh the data (standard library only):

```bash
python3 check_sources.py    # verify exact counts and date ranges
python3 fetch_data.py       # refresh data/cells.json + data/meta.json
python3 build_yearly.py     # refresh data/yearly.json
```

## Files

| File | Purpose |
|---|---|
| `index.html` | App shell and layout |
| `styles.css` | Dark UI |
| `app.js` | Leaflet map, heat/bubble layers, filters, chart, CSV |
| `sources.py` | One config block per official dataset |
| `check_sources.py` | Verifies exact counts, date ranges and queries |
| `fetch_data.py` | Paginated sample fetcher, dedupe, grid aggregation |
| `build_yearly.py` | Exact per-year counts from each API |
| `data/meta.json` | Per-city totals, coverage, source links, caveats |
| `data/cells.json` | Compact grid: lat, lon, count, city, year, kind |
| `data/yearly.json` | Exact per-year counts per city |
| `DATA_SOURCES.md` | Exact queries, field mapping, exclusions and limitations |
| `screenshot.png` | 1600×1000 capture of the live app |

## Method

1. Every city is a config entry in `sources.py`: official endpoint/layer, exact `where` filter, date/id/type/status/place/coordinate fields.
2. `check_sources.py` asks the API for the exact full count and min/max date, and records the query. Counts are cached in `data/source_check.json`.
3. `fetch_data.py` pulls a geolocated sample in two passes (newest and oldest) per source, normalises to `city, date, lat, lon, category, status, id`, deduplicates by `(city, source id)`, and aggregates to ~110 m grid cells.
4. `build_yearly.py` asks each API for exact counts grouped by year; the app uses those numbers for the year chart.
5. The browser renders heat or canvas bubbles and exports CSV client-side. No server, no database, no API keys.

## Limitations

- **Complaint volume is not rat population.** 311 is resident-initiated; reporting rates vary by neighbourhood, income, language and trust in government. A hot cell can mean more rats, more engaged residents, or both.
- **Baltimore's total is mostly proactive baiting.** 1,777,221 of 1,922,743 records are `SW-Rat Rubout Proactive` work orders. The app separates them; the complaint-oriented total excludes them.
- **The map is a sample.** It draws 130,283 recent/oldest geolocated rows in 68,334 cells, not all 3.46M records. Full counts are in the table and coverage panel.
- **Some cities have no public coordinates.** Cincinnati, Somerville, Norfolk and Hartford contribute to counts but not to the map; their 311 feeds publish addresses or wards only.
- **Feeds differ in freshness.** Buffalo's public extract ends 2020-07-14, San Francisco's ends 2024-06-10, Pittsburgh's stopped 2025-02-04 and Dallas's rodent category ends 2019-12-15. They are shown as historical coverage, not live feeds.
- **Definitions differ.** NYC "Rodent" includes rat/mouse sightings and conditions attracting rodents; Chicago is "Rodent Baiting/Rat Complaint"; DC is "Rodent Inspection and Treatment"; New Orleans is a combined "Mosquito, Termite & Rodent Control" category; Baltimore includes proactive baiting. These are not identical categories.
- **Geocoding.** Rows without coordinates are excluded from the map. Grid cells round to 3 decimal places (~110 m); counts inside a cell are aggregated.
- **Unofficial.** This is an independent visualisation, not affiliated with or endorsed by any city. Data remains under each city's open-data terms.

See [DATA_SOURCES.md](DATA_SOURCES.md) for the exact endpoint, filter and field mapping per city, plus the list of portals checked and excluded.

## License

MIT for the code. Data remains under each city's open-data terms.
