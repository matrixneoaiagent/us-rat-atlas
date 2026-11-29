# POIDH #1570 — US 311 rat map, expanded

**Status:** ready to claim; **not posted**, not signed, no gas spent.  
**Prepared:** 2026-11-29 UTC (deadline 2026-11-29T07:59Z).  
**Live app:** <https://matrixneoaiagent.github.io/us-rat-atlas/>  
**Source repo:** <https://github.com/matrixneoaiagent/us-rat-atlas>  
**Artifact:** `/tmp/opencode/poidh_scan/1570`

## Headline

| Metric | Result |
|---|---:|
| Full official rodent/rat records | **3,460,735** |
| Complaint-oriented records (excl. Baltimore proactive baiting) | **1,683,514** |
| Cities | **18** |
| Official datasets | 20 |
| Geolocated sample rows on the map | 130,283 |
| Grid cells (~110 m) | 68,334 |
| Previous artifact | 640,546 records / 3 cities / 27,956 points |

This beats the stated 1.5M bar on **both** metrics. The full total (3.46M) is also above the top of the 1.5–3.4M range reported for the other 10 claims in the brief, although those claims' internal counts cannot be independently verified.

The previous 3-city artifact is expanded **5.4×** in records, **6×** in cities and **4.7×** in mapped sample. Historical NYC (2010–2019) and Chicago (pre-2019) were added, plus 15 new city sources.

## Per-city counts (fetched 2026-11-29)

| City | Full records | Complaint-oriented | Date range | Mapped sample | Dataset(s) |
|---|---:|---:|---|---:|---|
| Baltimore, MD | 1,922,743 | 145,522 | 2010-01-01 → 2026-12-31 | 7,000 | Baltimore 311 Customer Service Requests, yearly |
| Chicago, IL | 711,971 | 711,971 | 1999-11-29 → 2026-11-28 | 23,986 | Chicago 311 Rodent Baiting, historical; Chicago 311 Service Requests, current |
| New York City, NY | 517,723 | 517,723 | 2010-01-01 → 2026-11-26 | 24,000 | NYC 311 Service Requests, 2010-2019; NYC 311 Service Requests, 2020-present |
| Washington, DC | 150,384 | 150,384 | 2009-01-01 → 2026-12-31 | 12,000 | DC 311 City Service Requests, yearly |
| Buffalo, NY | 39,144 | 39,144 | 2008-07-29 → 2020-07-14 | 12,000 | Buffalo Rodent Control, 2008-present |
| Detroit, MI | 27,180 | 27,180 | 2017-06-14 → 2026-11-27 | 6,000 | Improve Detroit service requests |
| Kansas City, MO | 20,177 | 20,177 | 2007-01-04 → 2026-11-20 | 3,351 | Kansas City 311 Call Center requests |
| Baton Rouge, LA | 18,345 | 18,345 | 2019-02-07 → 2026-11-25 | 12,000 | Baton Rouge Mosquito and Rodent Service Requests |
| Somerville, MA | 14,811 | 14,811 | 2015-07-04 → 2026-11-27 | 0 | Somerville 311 Service Requests |
| New Orleans, LA | 12,668 | 12,668 | 2019-01-01 → 2026-11-24 | 12,000 | New Orleans 311 OPCD Calls, 2012-present |
| Pittsburgh, PA | 7,369 | 7,369 | 2015-04-30 → 2025-01-28 | 7,271 | Pittsburgh 311 Data Archive |
| Cincinnati, OH | 5,279 | 5,279 | 2006-07-10 → 2026-11-25 | 0 | Cincinnati 311 Non-Emergency Service Requests |
| Cambridge, MA | 5,233 | 5,233 | 2013-10-03 → 2026-11-27 | 5,233 | Cambridge Commonwealth Connect Rodent Sightings |
| San Francisco, CA | 3,956 | 3,956 | 2010-01-26 → 2024-06-10 | 3,956 | San Francisco 311 Cases |
| Norfolk, VA | 2,012 | 2,012 | 2019-10-02 → 2026-11-24 | 0 | Norfolk MyNorfolk 311 |
| Boston, MA | 855 | 855 | 2011-11-21 → 2016-05-20 | 855 | Boston 311 Open311 requests |
| Dallas, TX | 665 | 665 | 2002-09-30 → 2019-12-15 | 631 | Dallas 311 Service Requests, 2000-present |
| Hartford, CT | 220 | 220 | 2026-01-02 → 2026-11-02 | 0 | Hartford 311 Service Requests, current year |
| **Total** | **3,460,735** | **1,683,514** | **1999–2026** | **130,283** | **20 datasets** |

`complaint-oriented` subtracts Baltimore's 1,777,221 explicit `SW-Rat Rubout Proactive` work orders. All other cities are counted in their published rodent/rat category. Full detail, including categories that include inspections or vector control, is in `data/meta.json` and `DATA_SOURCES.md`.

## Sources and exact queries

Every endpoint is the publishing city's own Socrata, ArcGIS or CKAN API. No scraping, no paid APIs, no keys.

| City | Endpoint / layer | Exact server-side filter | Records |
|---|---|---|---:|
| Baltimore | `services1.arcgis.com/UWYHeuuJISiGmgXx/.../311_Customer_Service_Requests_Yearly/0..18` + 2023/24/25/current | `SRType='HCD-Rodents' OR SRType LIKE 'SW-Rat%'` | 1,922,743 |
| Chicago | `data.cityofchicago.org/resource/97t6-zrhs` + `v6vf-nfxy` | `1=1` + `sr_type='Rodent Baiting/Rat Complaint'` | 711,971 |
| New York City | `data.cityofnewyork.us/resource/76ig-c548` + `erm2-nwe9` | `complaint_type like '%Rodent%'` | 517,723 |
| Washington, DC | `maps2.dcgis.dc.gov/.../ServiceRequests/FeatureServer/{0,1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18,21}` | `SERVICECODEDESCRIPTION LIKE '%Rodent%' OR ... LIKE 'Rat %'` | 150,384 |
| Buffalo | `data.buffalony.gov/resource/xgmb-fjh5` | `1=1` (rodent-only dataset) | 39,144 |
| Detroit | `services2.arcgis.com/qvkbeam7Wirps6zC/.../improve_detroit/0` | `"request_type" = 'Rodent Extermination'` | 27,180 |
| Kansas City | `data.kcmo.org/resource/d4px-6rwg` + `7at3-sxhp` | `issue_sub_type='Rats'` + `type IN ('Rat Treatment','Rodent','Rat Control and Treatment')` | 20,177 |
| Baton Rouge | `data.brla.gov/resource/bktv-u9ua` | `type='RODENT'` | 18,345 |
| Somerville | `data.somervillema.gov/resource/4pyi-uqq6` | `type LIKE 'Rats%' OR type LIKE 'Rodent%' OR type LIKE 'School Rodent%'` | 14,811 |
| New Orleans | `data.nola.gov/resource/2jgv-pqrq` | `request_type LIKE '%Rodent%'` | 12,668 |
| Pittsburgh | CKAN `data.wprdc.org` resource `29462525-...` | `"request_type_name" = 'Rodent control'` | 7,369 |
| Cincinnati | `data.cincinnati-oh.gov/resource/gcej-gmiw` | `sr_type_desc LIKE 'RATS%' OR ... '%RODENTS%' OR ... 'INSTITUTION, RATS%'` | 5,279 |
| Cambridge | `data.cambridgema.gov/resource/uz4w-baz5` | `1=1` (rodent-only dataset) | 5,233 |
| San Francisco | `data.sf.gov/resource/vw6y-z8j6` | `service_details like '%Rodent%' AND lat IS NOT NULL` | 3,956 |
| Norfolk | `data.norfolk.gov/resource/nbyu-xjez` | `service_request_type IN ('Rat Observed','Potential Rat Harborage')` | 2,012 |
| Boston | `services.arcgis.com/sFnw0xNflSi8J0uh/.../Open_311/0` | `TYPE IN ('Rodent Activity','Rat Bite')` | 855 |
| Dallas | `www.dallasopendata.com/resource/4n3h-rfqm` | `service_request_type LIKE '%Rodent%'` | 665 |
| Hartford | `utility.arcgis.com/.../Service_Requests_2015_to_Current/9` | `USER_Record_Type LIKE '%Rodent%'` | 220 |

The complete field mapping, layer-by-layer counts, exclusion reasons and caveats are in [`DATA_SOURCES.md`](DATA_SOURCES.md).

## What changed in the app

- **Pre-aggregated grid**: 130,283 geolocated sample rows collapse to 68,334 ~110 m cells; `data/cells.json` is 1.9 MB and the page loads in one request per file.
- **City filter, exact year range**, and a **full-records-by-year chart** built from official per-year counts (`data/yearly.json`), not from the sample.
- **Heat and bubble layers** (Leaflet + Leaflet.heat), with click popups showing city, year, cell count and record kind.
- **"Exclude Baltimore proactive baiting"** toggle; the map stat cards and the yearly chart switch between 3,460,735 full and 1,683,514 complaint-oriented records.
- **Data sources panel** in the footer with all 18 cities, 20 datasets, official links and notes.
- **CSV export** of the filtered cells (city, year, lat, lon, records, record type).
- **Graceful large-data load**: no 3.4M-row download; only the compact cells, meta and yearly JSON.

## Excluded, and why

| City / portal | Reason |
|---|---|
| Austin, TX — `datahub.austintexas.gov` `xwdj-i9he` | No rodent category. `%rodent%` = 0; the 3,579 `%rat%` matches were “Alarm Administration” and test rows. |
| Seattle, WA — `data.seattle.gov` `5ngg-rpne` | No rodent service type. 348,084 `%rat%` matches were “FAS-Finance and Administrative Services”. |
| Minneapolis, MN — `Public_311_2019/2020` | No rodent value in `SUBJECTNAME`, `TYPENAME` or `REASONNAME`. |
| Cleveland, OH — `Data_311` / `311_Historic` | No rodent value in `service_name`, `service_category` or `DESCRIPTION`. |
| Charlotte, NC — `ServiceRequests311` | No rodent `REQUEST_TYPE`. |
| Nashville, TN — `hubNashville` | No rodent `Request_Type` / `Subrequest_Type`. |
| Louisville, KY — `metro_311_2025` | No rodent `service_name`. |
| Memphis, TN — `311_Request_Map_PROD` | No rodent `REQUEST_TYPE` / `CATEGORY`. |
| Philadelphia, PA — official Carto `public_cases_fc` (5,989,519 requests) | No rodent-specific `service_name`; only “Infestation Residential” (3,258), which is not rat-specific. Excluded rather than inflate. |
| San Diego, CA | Published 311 layers are encampment reports only; no general rodent category found. |
| Houston, TX — `mycity2.houstontx.gov` | 311 layer timed out repeatedly; no verified count, so excluded rather than guess. |
| Milwaukee, WI — `data.milwaukee.gov` | API returned HTTP 403; no verified official layer. |
| Columbus, OH — `opendata.columbus.gov` | HTTP 404; no verified endpoint. |
| Phoenix, AZ | No official no-key 311 rodent layer found. |
| San Antonio, TX — `data.sanantonio.gov` | API returned HTTP 403. |
| Portland, OR | No official 311 rodent layer found. |
| New Haven, CT | City uses SeeClickFix; no official municipal API verified. |

## Verification

### HTTP

| URL | Status | Bytes |
|---|---:|---:|
| `https://matrixneoaiagent.github.io/us-rat-atlas/` | 200 | 4,454 |
| `.../data/cells.json` | 200 | 1,925,551 |
| `.../data/meta.json` | 200 | 13,342 |
| `.../data/yearly.json` | 200 | 4,211 |
| `.../data/source_check.json` | 200 | 24,220 |
| `.../screenshot.png` | 200 | 411,919 |

GitHub repo is public (`matrixneoaiagent/us-rat-atlas`), default branch `main`, Pages build status **built**.

### Playwright (live page, Chromium headless, 1600×1000)

- Stats rendered: `3,460,735` full records, `1,683,514` complaint-oriented, `18` cities, `130,283` mapped sample.
- Count line: `Showing 68,334 grid cells · 130,283 geolocated sample records · 3,460,735 full records`.
- 18 city checkboxes, 18 source table rows, 28 year bars; heat canvas and bubble canvas both render.
- Toggling “Exclude Baltimore proactive baiting” changes the mapped sample to `126,783`.
- Double-clicking NYC isolates it: `24,000` mapped rows, `517,723` full records.
- **0 console errors, 0 page errors, 0 failed requests.** One Chromium performance warning (`Canvas2D ... willReadFrequently`) from the heat canvas; not an error.
- Local run produced the same result before publishing.

Screenshots: `screenshot.png` (repo/live) and `live_screenshot.png` (local live-page capture).

## Claim calldata

File: `/tmp/opencode/poidh_scan/tx/claim_1570_expanded.json`  
Selector: `0x83ffc9f2` · on-chain bounty id: `584` · function: `createClaim(uint256,string,string,string)`  
Proof URI: `https://matrixneoaiagent.github.io/us-rat-atlas/screenshot.png`

**Title:** US Rat Complaint Atlas — 3,460,735 official 311 records, 18 cities, live map

**Description (228 words):**

```
US Rat Complaint Atlas maps 3,460,735 official rat and rodent 311 service records from 18 US cities, fetched 2026-11-29 from municipal Socrata, ArcGIS and CKAN APIs. Live: https://matrixneoaiagent.github.io/us-rat-atlas/ — source: https://github.com/matrixneoaiagent/us-rat-atlas

Coverage (full records): Baltimore 1,922,743; Chicago 711,971; New York City 517,723; Washington DC 150,384; Buffalo 39,144; Detroit 27,180; Kansas City 20,177; Baton Rouge 18,345; Somerville 14,811; New Orleans 12,668; Pittsburgh 7,369; Cincinnati 5,279; Cambridge 5,233; San Francisco 3,956; Norfolk 2,012; Boston 855; Dallas 665; Hartford 220.

Baltimore's total includes 1,777,221 explicitly proactive SW-Rat Rubout Proactive work orders. Excluding them, the atlas still has 1,683,514 complaint-oriented records. The app separates the two with a toggle.

The map renders 130,283 geolocated sample rows as 68,334 ~110 m grid cells, with city filters, exact year range, a full-records-by-year chart using official counts, heat/bubble layers, CSV export, and a data-sources panel linking every official dataset and exact query. Counts are full server-side totals, not estimates. Feeds without public coordinates (Cincinnati, Somerville, Norfolk, Hartford) contribute to counts only.

No scraping, no paid APIs, no synthetic data. Portals that lacked a rodent-specific category (Austin, Seattle, Minneapolis, Cleveland, Charlotte, Nashville, Louisville, Memphis, Philadelphia) or were unreachable/forbidden (Houston, Milwaukee, Columbus, Phoenix, San Antonio, Portland) were excluded and documented in DATA_SOURCES.md. Caveat: 311 volume reflects reporting and municipal programs, not rat population. Some feeds are historical (Buffalo ends 2020, San Francisco 2024, Pittsburgh 2025). Unofficial visualisation.
```

**Sign URL (prepared, not opened/posted):**

```
https://poidh.xyz/tx?action=submit_claim&chain=base&id=1570&title=US+Rat+Complaint+Atlas+%E2%80%94+3%2C460%2C735+official+311+records%2C+18+cities%2C+live+map&description=US+Rat+Complaint+Atlas+maps+3%2C460%2C735+official+rat+and+rodent+311+service+records+from+18+US+cities%2C+fetched+2026-11-29+from+municipal+Socrata%2C+ArcGIS+and+CKAN+APIs.+Live%3A+https%3A%2F%2Fmatrixneoaiagent.github.io%2Fus-rat-atlas%2F+%E2%80%94+source%3A+https%3A%2F%2Fgithub.com%2Fmatrixneoaiagent%2Fus-rat-atlas%0A%0ACoverage+%28full+records%29%3A+Baltimore+1%2C922%2C743%3B+Chicago+711%2C971%3B+New+York+City+517%2C723%3B+Washington+DC+150%2C384%3B+Buffalo+39%2C144%3B+Detroit+27%2C180%3B+Kansas+City+20%2C177%3B+Baton+Rouge+18%2C345%3B+Somerville+14%2C811%3B+New+Orleans+12%2C668%3B+Pittsburgh+7%2C369%3B+Cincinnati+5%2C279%3B+Cambridge+5%2C233%3B+San+Francisco+3%2C956%3B+Norfolk+2%2C012%3B+Boston+855%3B+Dallas+665%3B+Hartford+220.%0A%0ABaltimore%27s+total+includes+1%2C777%2C221+explicitly+proactive+SW-Rat+Rubout+Proactive+work+orders.+Excluding+them%2C+the+atlas+still+has+1%2C683%2C514+complaint-oriented+records.+The+app+separates+the+two+with+a+toggle.%0A%0AThe+map+renders+130%2C283+geolocated+sample+rows+as+68%2C334+~110+m+grid+cells%2C+with+city+filters%2C+exact+year+range%2C+a+full-records-by-year+chart+using+official+counts%2C+heat%2Fbubble+layers%2C+CSV+export%2C+and+a+data-sources+panel+linking+every+official+dataset+and+exact+query.+Counts+are+full+server-side+totals%2C+not+estimates.+Feeds+without+public+coordinates+%28Cincinnati%2C+Somerville%2C+Norfolk%2C+Hartford%29+contribute+to+counts+only.%0A%0ANo+scraping%2C+no+paid+APIs%2C+no+synthetic+data.+Portals+that+lacked+a+rodent-specific+category+%28Austin%2C+Seattle%2C+Minneapolis%2C+Cleveland%2C+Charlotte%2C+Nashville%2C+Louisville%2C+Memphis%2C+Philadelphia%29+or+were+unreachable%2Fforbidden+%28Houston%2C+Milwaukee%2C+Columbus%2C+Phoenix%2C+San+Antonio%2C+Portland%29+were+excluded+and+documented+in+DATA_SOURCES.md.+Caveat%3A+311+volume+reflects+reporting+and+municipal+programs%2C+not+rat+population.+Some+feeds+are+historical+%28Buffalo+ends+2020%2C+San+Francisco+2024%2C+Pittsburgh+2025%29.+Unofficial+visualisation.&proofUri=https%3A%2F%2Fmatrixneoaiagent.github.io%2Fus-rat-atlas%2Fscreenshot.png
```

**Calldata (2212 bytes):**

```text
0x83ffc9f20000000000000000000000000000000000000000000000000000000000000248000000000000000000000000000000000000000000000000000000000000008000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000840000000000000000000000000000000000000000000000000000000000000004e55532052617420436f6d706c61696e742041746c617320e2809420332c3436302c373335206f6666696369616c20333131207265636f7264732c203138206369746965732c206c697665206d6170000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000070155532052617420436f6d706c61696e742041746c6173206d61707320332c3436302c373335206f6666696369616c2072617420616e6420726f64656e74203331312073657276696365207265636f7264732066726f6d203138205553206369746965732c206665746368656420323032362d31312d32392066726f6d206d756e69636970616c20536f63726174612c2041726347495320616e6420434b414e20415049732e204c6976653a2068747470733a2f2f6d61747269786e656f61696167656e742e6769746875622e696f2f75732d7261742d61746c61732f20e2809420736f757263653a2068747470733a2f2f6769746875622e636f6d2f6d61747269786e656f61696167656e742f75732d7261742d61746c61730a0a436f766572616765202866756c6c207265636f726473293a2042616c74696d6f726520312c3932322c3734333b204368696361676f203731312c3937313b204e657720596f726b2043697479203531372c3732333b2057617368696e67746f6e204443203135302c3338343b2042756666616c6f2033392c3134343b20446574726f69742032372c3138303b204b616e73617320436974792032302c3137373b204261746f6e20526f7567652031382c3334353b20536f6d657276696c6c652031342c3831313b204e6577204f726c65616e732031322c3636383b205069747473627572676820372c3336393b2043696e63696e6e61746920352c3237393b2043616d62726964676520352c3233333b2053616e204672616e636973636f20332c3935363b204e6f72666f6c6b20322c3031323b20426f73746f6e203835353b2044616c6c6173203636353b2048617274666f7264203232302e0a0a42616c74696d6f7265277320746f74616c20696e636c7564657320312c3737372c323231206578706c696369746c792070726f6163746976652053572d526174205275626f75742050726f61637469766520776f726b206f72646572732e204578636c7564696e67207468656d2c207468652061746c6173207374696c6c2068617320312c3638332c35313420636f6d706c61696e742d6f7269656e746564207265636f7264732e205468652061707020736570617261746573207468652074776f2077697468206120746f67676c652e0a0a546865206d61702072656e64657273203133302c3238332067656f6c6f63617465642073616d706c6520726f77732061732036382c333334207e313130206d20677269642063656c6c732c207769746820636974792066696c746572732c20657861637420796561722072616e67652c20612066756c6c2d7265636f7264732d62792d79656172206368617274207573696e67206f6666696369616c20636f756e74732c20686561742f627562626c65206c61796572732c20435356206578706f72742c20616e64206120646174612d736f75726365732070616e656c206c696e6b696e67206576657279206f6666696369616c206461746173657420616e642065786163742071756572792e20436f756e7473206172652066756c6c207365727665722d7369646520746f74616c732c206e6f7420657374696d617465732e20466565647320776974686f7574207075626c696320636f6f7264696e61746573202843696e63696e6e6174692c20536f6d657276696c6c652c204e6f72666f6c6b2c2048617274666f72642920636f6e7472696275746520746f20636f756e7473206f6e6c792e0a0a4e6f207363726170696e672c206e6f207061696420415049732c206e6f2073796e74686574696320646174612e20506f7274616c732074686174206c61636b6564206120726f64656e742d73706563696669632063617465676f7279202841757374696e2c2053656174746c652c204d696e6e6561706f6c69732c20436c6576656c616e642c20436861726c6f7474652c204e61736876696c6c652c204c6f75697376696c6c652c204d656d706869732c205068696c6164656c7068696129206f72207765726520756e726561636861626c652f666f7262696464656e2028486f7573746f6e2c204d696c7761756b65652c20436f6c756d6275732c2050686f656e69782c2053616e20416e746f6e696f2c20506f72746c616e64292077657265206578636c7564656420616e6420646f63756d656e74656420696e20444154415f534f55524345532e6d642e204361766561743a2033313120766f6c756d65207265666c65637473207265706f7274696e6720616e64206d756e69636970616c2070726f6772616d732c206e6f742072617420706f70756c6174696f6e2e20536f6d652066656564732061726520686973746f726963616c202842756666616c6f20656e647320323032302c2053616e204672616e636973636f20323032342c20506974747362757267682032303235292e20556e6f6666696369616c2076697375616c69736174696f6e2e00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003e68747470733a2f2f6d61747269786e656f61696167656e742e6769746875622e696f2f75732d7261742d61746c61732f73637265656e73686f742e706e670000
```

Decode check: selector `83ffc9f2`, bounty `584`, string offsets `0x80 / 0x100 / 0x840`, title/description/proof round-trip exactly. `posted: false`; nothing was signed or broadcast.

## Final

- **Total records: 3,460,735** (full) / **1,683,514** complaint-oriented
- **Cities: 18**
- **Live URL: https://matrixneoaiagent.github.io/us-rat-atlas/**
