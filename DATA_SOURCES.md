# Data sources, exact queries and limitations

All figures were fetched and verified on **2026-11-29 UTC** by `check_sources.py` and `fetch_data.py`. Counts change as cities update their feeds. Every endpoint below is the publishing city's own open-data API — no third-party mirrors, no scraping and no API keys.

## Included sources

| City | Dataset | Endpoint / layer | Exact server-side filter | Records | Dates |
|---|---|---|---:|---|
| New York City, NY | [NYC 311 Service Requests 2010–2019](https://data.cityofnewyork.us/d/76ig-c548) (`76ig-c548`) | `https://data.cityofnewyork.us/resource/76ig-c548.json` | `complaint_type like '%Rodent%'` | 271,884 | 2010-01-01 → 2019-12-31 |
| New York City, NY | [NYC 311 Service Requests 2020–present](https://data.cityofnewyork.us/d/erm2-nwe9) (`erm2-nwe9`) | `https://data.cityofnewyork.us/resource/erm2-nwe9.json` | `complaint_type like '%Rodent%'` | 245,839 | 2020-01-01 → 2026-11-26 |
| Chicago, IL | [Chicago 311 Rodent Baiting, historical](https://data.cityofchicago.org/d/97t6-zrhs) (`97t6-zrhs`) | `https://data.cityofchicago.org/resource/97t6-zrhs.json` | `1=1` (dataset is rodent-only) | 319,187 | 1999-11-29 → 2018-12-18 |
| Chicago, IL | [Chicago 311 Service Requests](https://data.cityofchicago.org/d/v6vf-nfxy) (`v6vf-nfxy`) | `https://data.cityofchicago.org/resource/v6vf-nfxy.json` | `sr_type='Rodent Baiting/Rat Complaint'` | 392,784 | 2019-02-25 → 2026-11-28 |
| Baltimore, MD | [Baltimore 311 Customer Service Requests, yearly](https://data.baltimorecity.gov/datasets/baltimore::311-customer-service-requests-2022/about) | `services1.arcgis.com/UWYHeuuJISiGmgXx/.../311_Customer_Service_Requests_Yearly/FeatureServer/0..18` plus 2023, 2024, 2025 and current services | `SRType='HCD-Rodents' OR SRType LIKE 'SW-Rat%'` | 1,922,743 | 2010 → 2026 |
| Washington, DC | [DC 311 City Service Requests, yearly](https://opendata.dc.gov/datasets/DCGIS::311-city-service-requests-in-2025/about) | `maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/ServiceRequests/FeatureServer/{0,1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18,21}` | `SERVICECODEDESCRIPTION LIKE '%Rodent%' OR SERVICECODEDESCRIPTION LIKE 'Rat %'` | 150,384 | 2009 → 2026 |
| Boston, MA | [Boston 311 Open311](https://data.boston.gov/dataset/311-service-requests) | `services.arcgis.com/sFnw0xNflSi8J0uh/.../Open_311/FeatureServer/0` | `TYPE IN ('Rodent Activity','Rat Bite')` | 855 | 2011-11-21 → 2016-05-20 |
| Detroit, MI | [Improve Detroit Issues](https://data.detroitmi.gov/datasets/detroitmi::improve-detroit-issues/about) | `services2.arcgis.com/qvkbeam7Wirps6zC/.../improve_detroit/FeatureServer/0` | `"request_type" = 'Rodent Extermination'` | 27,180 | 2017-06-14 → 2026-11-27 |
| Cincinnati, OH | [Cincinnati 311](https://data.cincinnati-oh.gov/d/gcej-gmiw) (`gcej-gmiw`) | `https://data.cincinnati-oh.gov/resource/gcej-gmiw.json` | `sr_type_desc LIKE 'RATS%' OR sr_type_desc LIKE '%RODENTS%' OR sr_type_desc LIKE 'INSTITUTION, RATS%'` | 5,279 | 2006-07-10 → 2026-11-25 |
| Buffalo, NY | [Buffalo Rodent Control](https://data.buffalony.gov/d/xgmb-fjh5) (`xgmb-fjh5`) | `https://data.buffalony.gov/resource/xgmb-fjh5.json` | `1=1` (dataset is rodent-only) | 39,144 | 2008-07-29 → 2020-07-14 |
| Cambridge, MA | [Cambridge Rodent Sightings](https://data.cambridgema.gov/d/uz4w-baz5) (`uz4w-baz5`) | `https://data.cambridgema.gov/resource/uz4w-baz5.json` | `1=1` (dataset is rodent-only) | 5,233 | 2013-10-03 → 2026-11-27 |
| Somerville, MA | [Somerville 311](https://data.somervillema.gov/d/4pyi-uqq6) (`4pyi-uqq6`) | `https://data.somervillema.gov/resource/4pyi-uqq6.json` | `type LIKE 'Rats%' OR type LIKE 'Rodent%' OR type LIKE 'School Rodent%'` | 14,811 | 2015-07-04 → 2026-11-27 |
| New Orleans, LA | [New Orleans 311 OPCD Calls](https://data.nola.gov/d/2jgv-pqrq) (`2jgv-pqrq`) | `https://data.nola.gov/resource/2jgv-pqrq.json` | `request_type LIKE '%Rodent%'` | 12,668 | 2019-01-01 → 2026-11-24 |
| Norfolk, VA | [Norfolk MyNorfolk 311](https://data.norfolk.gov/d/nbyu-xjez) (`nbyu-xjez`) | `https://data.norfolk.gov/resource/nbyu-xjez.json` | `service_request_type IN ('Rat Observed','Potential Rat Harborage')` | 2,012 | 2019-10-02 → 2026-11-24 |
| Baton Rouge, LA | [Mosquito and Rodent Service Requests](https://data.brla.gov/d/bktv-u9ua) (`bktv-u9ua`) | `https://data.brla.gov/resource/bktv-u9ua.json` | `type='RODENT'` | 18,345 | 2019-02-07 → 2026-11-25 |
| Kansas City, MO | [KC 311 Call Center Reported Issues](https://data.kcmo.org/d/d4px-6rwg) (`d4px-6rwg`) | `https://data.kcmo.org/resource/d4px-6rwg.json` | `issue_sub_type='Rats'` | 3,395 | 2022 → 2026 |
| Kansas City, MO | [KC 311 Call Center Service Requests 2007–Mar 2021](https://data.kcmo.org/d/7at3-sxhp) (`7at3-sxhp`) | `https://data.kcmo.org/resource/7at3-sxhp.json` | `type IN ('Rat Treatment','Rodent','Rat Control and Treatment')` | 16,782 | 2007-01-04 → 2021-03 |
| Dallas, TX | [Dallas 311 Service Requests 2000–present](https://www.dallasopendata.com/d/4n3h-rfqm) (`4n3h-rfqm`) | `https://www.dallasopendata.com/resource/4n3h-rfqm.json` | `service_request_type LIKE '%Rodent%'` | 665 | 2002-09-30 → 2019-12-15 |
| Pittsburgh, PA | [Pittsburgh 311 Data Archive](https://data.wprdc.org/dataset/311-data) | CKAN datastore `29462525-62a6-45bf-9b5e-ad2e1c06348d` | `"request_type_name" = 'Rodent control'` | 7,369 | 2015-04-30 → 2025-01-28 |
| Hartford, CT | [Hartford 311 Service Requests, current year](https://data.hartford.gov/) | `utility.arcgis.com/usrsvcs/servers/2185af186dda46caa1e59323407d1daf/.../Service_Requests_2015_to_Current/FeatureServer/9` | `USER_Record_Type LIKE '%Rodent%'` | 220 | 2026-01-02 → 2026-11-02 |
| San Francisco, CA | [SF 311 Cases](https://data.sf.gov/d/vw6y-z8j6) (`vw6y-z8j6`) | `https://data.sf.gov/resource/vw6y-z8j6.json` | `service_details like '%Rodent%' AND lat IS NOT NULL` | 3,956 | 2010-01-26 → 2024-06-10 |

**Total: 3,460,735 records across 18 cities and 20 datasets.**

`complaint_records` in `data/meta.json` subtracts Baltimore's 1,777,221 `SW-Rat Rubout Proactive` work orders, leaving **1,683,514** complaint-oriented records. All other categories are counted as published.

## Field mapping

| Normalised field | NYC | Chicago | Baltimore | DC | Boston | Detroit | Cincinnati | Buffalo | Cambridge | Somerville | New Orleans | Norfolk | Baton Rouge | Kansas City | Dallas | Pittsburgh | Hartford | San Francisco |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| id | `unique_key` | `sr_number` / `service_request_number` | `ServiceRequestNum` | `SERVICEREQUESTID` | `CASE_ENQUI` | `issue_id` | `sr_number` | `case_reference` | `ticket_id` | `id` | `service_request` | `service_request_number` | `recordno` | `workorder_` / `case_id` | `service_request_number` | `_id` | `USER_Record_Number` | `service_request_id` |
| date | `created_date` | `created_date` / `creation_date` | layer year (`LastActivity` not used) | `ADDDATE` | `OPEN_DT` | `created_at` | `date_created` | `open_date` | `ticket_created_date_time` | `date_created` | `date_created` | `creation_date` | `call_in_date` | `open_date_time` / `creation_date` | `created_date` | `create_date_et` | `USER_Opened_Date` | `requested_datetime` |
| lat / lon | `latitude` / `longitude` | `latitude` / `longitude` | `Latitude` / `Longitude` | `LATITUDE` / `LONGITUDE` | `LATITUDE` / `LONGITUDE` | `latitude` / `longitude` | — (address only) | `latitude` / `longitude` | `lat` / `lng` | — (ward only) | `latitude` / `longitude` | — (location text) | `geolocation` | `latitude` / `longitude` | `lat_long_location` | `latitude` / `longitude` | — (address only) | `lat` / `long` |
| type | `descriptor` | `sr_type` / `type_of_service_request` | `SRType` | `SERVICECODEDESCRIPTION` | `TYPE` | `request_type` | `sr_type_desc` | `type` | `issue_type` | `type` | `request_type` | `service_request_type` | `type` | `issue_sub_type` / `type` | `service_request_type` | `request_type_name` | `USER_Record_Type` | `service_details` |
| status | `status` | `status` | `SRStatus` | `SERVICEORDERSTATUS` | `CASE_STATU` | `status` | `sr_status` | `status` | `ticket_status` | `most_recent_status` | `request_status` | `status` | — | `current_status` / `status` | `status` | `status_name` | `USER_Record_Status` | `status_description` |
| place | `borough` | `ward` | `Neighborhood` | `WARD` | `neighborho` | `neighborhood` | `neighborhood` | `council_district` | `address` | `ward` | `address_councildis` | `location` | `zip_code` | `council_district` | `city_council_district` | `neighborhood` | `IN_Neighborhood` | `analysis_neighborhood` |

## Portals checked and excluded

| City | Portal checked | Result |
|---|---|---|
| Austin, TX | `datahub.austintexas.gov/resource/xwdj-i9he` | No rodent category. `%rodent%` = 0; `%rat%` matched “DSD - Alarm Administration” (3,551), a false positive. |
| Seattle, WA | `data.seattle.gov/resource/5ngg-rpne` | No rodent service type. The 348,084 `%rat%` matches were “FAS-Finance and Administrative Services”, not rats. |
| Minneapolis, MN | `services.arcgis.com/afSMGVsC7QlRK1kZ/.../Public_311_2019` and `Public_311_2020` | No rodent value in `SUBJECTNAME`, `TYPENAME` or `REASONNAME`. |
| Cleveland, OH | `services3.arcgis.com/dty2kHktVXHrqO8i/.../Data_311` and `311_Historic` | No rodent value in `service_name` / `service_category` / `DESCRIPTION`. |
| Charlotte, NC | `gis.charlottenc.gov/.../ServiceRequests311/MapServer/0` | No rodent value in `REQUEST_TYPE`. |
| Nashville, TN | `hubNashville (311) Service Requests (2017–Present)` | No rodent value in `Request_Type` / `Subrequest_Type`. |
| Louisville, KY | `metro_311_2025` | No rodent value in `service_name`. |
| Memphis, TN | `311.memphistn.gov/.../311_Request_Map_PROD/FeatureServer/0` | No rodent value in `REQUEST_TYPE` / `CATEGORY`. |
| Philadelphia, PA | Official Carto `phl.carto.com` `public_cases_fc` (5,989,519 requests) | No rodent-specific `service_name`. The only related bucket is “Infestation Residential” (3,258), which is not rat-specific and was excluded. |
| San Diego, CA | `HHub_SanDiego` ArcGIS layers | Published 311 layers are encampment reports only; no general rodent category found. |
| Houston, TX | `mycity2.houstontx.gov/.../HOUSTON311_RECENT_SR_SNOW` | Layer timed out repeatedly during the build; no verified count, so excluded rather than guess. |
| Milwaukee, WI | `data.milwaukee.gov` | API returned HTTP 403; no verified official layer. |
| Columbus, OH | `opendata.columbus.gov` | HTTP 404; no verified endpoint. |
| Phoenix, AZ | Socrata/ArcGIS catalogs | No official no-key 311 rodent layer found. |
| San Antonio, TX | `data.sanantonio.gov` | API returned HTTP 403; no verified endpoint. |
| Portland, OR | ArcGIS catalog | No official 311 rodent layer found. |
| New Haven, CT | — | City uses SeeClickFix; no official municipal API verified. |

## Why these cities

They publish a current, no-key API with a rodent/rat-specific service category and, for most, coordinates. Several large cities were excluded because their 311 systems do not expose a rodent category at all (Austin, Seattle, Minneapolis, Cleveland, Charlotte, Nashville, Louisville, Memphis, Philadelphia) or because the official endpoint was unreachable/forbidden during the build (Houston, Milwaukee, Columbus, Phoenix, San Antonio, Portland). Excluding them is deliberate: a keyword match on “Administration” or “Registration” would inflate counts with non-rat records.

## Known issues

1. **Reporting bias.** 311 is resident-initiated. A neighbourhood with more calls may have more rats, more engaged residents, or both. Never read the map as a rat-density map.
2. **Proactive baiting.** Baltimore's `SW-Rat Rubout Proactive` work orders are 1,777,221 of its 1,922,743 records. They are included in the headline total but excluded from the complaint-oriented total and can be hidden in the app.
3. **Sampling.** The map draws 130,283 geolocated rows in 68,334 ~110 m cells (newest and oldest passes per source), not every historical row. Full counts and exact yearly counts come from the APIs.
4. **No coordinates.** Cincinnati, Somerville, Norfolk and Hartford publish addresses/wards but no public lat/lon in their 311 feeds; they contribute to counts and the coverage panel only.
5. **Stale feeds.** Buffalo ends 2020-07-14, San Francisco 2024-06-10, Pittsburgh 2025-02-04 and Dallas's rodent category 2019-12-15. They are labelled as historical coverage.
6. **Definitions differ.** NYC “Rodent” includes rat/mouse sightings and conditions attracting rodents; Chicago is “Rodent Baiting/Rat Complaint”; DC is “Rodent Inspection and Treatment”; New Orleans is a combined “Mosquito, Termite & Rodent Control” category; Baltimore includes proactive baiting. These are not identical categories.
7. **Geocoding.** Rows without coordinates are excluded from the map. Coordinates are rounded to 3 decimal places (~110 m) and counts are aggregated per cell.
8. **Unofficial.** This is an independent visualisation, not affiliated with or endorsed by any city. Data remains under each city's open-data terms.

## Reproduce

```bash
python3 check_sources.py    # exact counts + min/max dates -> data/source_check.json
python3 fetch_data.py       # geolocated sample -> data/cells.json + data/meta.json
python3 build_yearly.py     # exact yearly counts -> data/yearly.json
```

The scripts use only the Python standard library, send a documented User-Agent, sleep between paginated requests, and are idempotent.
