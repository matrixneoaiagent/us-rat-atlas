#!/usr/bin/env python3
"""Build the US Rat Complaint Atlas dataset.

Reads verified counts from data/source_check.json, pulls a recent geolocated
sample from each official API, dedupes by (city, source id), and writes:

  data/cells.json  compact grid cells [lat, lon, count, city, year, kind]
  data/meta.json   per-city exact totals, date ranges, sources, caveats

Only official municipal open-data APIs are used. No scraping, no keys.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone

from sources import SOURCES

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
CACHE = os.path.join(DATA, "sample_cache.json")
UA = "us-rat-atlas/2.0 (open-data research; contact: matrixneoaiagent@gmail.com)"
SAMPLE = 12000
GRID = 3  # decimal places, ~110 m cells
INCLUDED = ["nyc", "nyc2", "chi", "chi2", "bal", "dc", "bos", "det", "cin",
            "buf", "cmb", "som", "nola", "nor", "br", "kc", "dal", "pit",
            "htf", "sfo"]
BALTIMORE_PROACTIVE = 1777221
CITY_ALIAS = {"nyc2": "nyc", "chi2": "chi"}
CITY_ORDER = list(dict.fromkeys(CITY_ALIAS.get(k, k) for k in INCLUDED))
CITY_INDEX = {c: i for i, c in enumerate(CITY_ORDER)}
SKIP_MAP = {"cin", "som", "nor", "htf"}  # counts only, no public coordinates
DATE_OVERRIDES = {
    "bos": ("2011-11-21", "2016-05-20"),
    "det": ("2017-06-14", "2026-11-27"),
}


def get_json(url: str, tries: int = 4, timeout: int = 150):
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"GET failed: {url[:180]} :: {last}")


def parse_date(v) -> str:
    if v is None:
        return ""
    s = str(v).strip()
    if re.match(r"^\d{4}-\d{2}-\d{2}", s):
        return s[:10]
    m = re.match(r"^(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        mm, dd, yy = m.groups()
        return f"{yy}-{int(mm):02d}-{int(dd):02d}"
    if re.match(r"^\d{10,13}$", s):
        n = int(s)
        if n > 10**12:
            n //= 1000
        return datetime.fromtimestamp(n, tz=timezone.utc).strftime("%Y-%m-%d")
    return ""


def year_of(date: str, fixed=None) -> int:
    if date[:4].isdigit():
        return int(date[:4])
    return int(fixed or 0)


def num(v):
    try:
        f = float(v)
        if -90 <= f <= 90:
            return f
    except (TypeError, ValueError):
        pass
    return None


def lon_num(v):
    try:
        f = float(v)
        if -180 <= f <= 180:
            return f
    except (TypeError, ValueError):
        pass
    return None


def point_latlon(v):
    if isinstance(v, dict):
        c = v.get("coordinates")
        if isinstance(c, list) and len(c) >= 2:
            lon, lat = c[0], c[1]
            if num(lat) is not None and lon_num(lon) is not None:
                return float(lat), float(lon)
    return None, None


def parse_latlon_text(v):
    if not v:
        return None, None
    m = re.search(r"(-?\d{1,2}\.\d+)\s*,\s*(-?\d{1,3}\.\d+)", str(v))
    if m:
        return num(m.group(1)), lon_num(m.group(2))
    return None, None


def add_record(bucket, city_key, rid, date, lat, lon, typ, status, place, kind, fixed_year=None):
    if lat is None or lon is None:
        return False
    lat = float(lat); lon = float(lon)
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        return False
    rid = str(rid or "").strip()
    if not rid:
        rid = f"{date}|{lat:.5f}|{lon:.5f}|{typ}"
    dkey = (city_key, rid)
    if dkey in bucket["seen"]:
        return False
    bucket["seen"].add(dkey)
    bucket["rows"].append((lat, lon, year_of(date, fixed_year), kind, CITY_INDEX[city_key]))
    return True


def geo_where(src):
    if src.get("lat_field") and src.get("lon_field"):
        return f"{src['lat_field']} IS NOT NULL AND {src['lon_field']} IS NOT NULL"
    if src.get("point_field"):
        return f"{src['point_field']} IS NOT NULL"
    if src.get("latlon_text_field"):
        return f"{src['latlon_text_field']} IS NOT NULL"
    return "1=1"


def fetch_socrata(src, limit, city_key, bucket, kind=0):
    fields = [src.get("id_field"), src.get("date_field"), src.get("type_field"),
              src.get("status_field"), src.get("place_field"), src.get("lat_field"),
              src.get("lon_field"), src.get("point_field"), src.get("latlon_text_field")]
    fields = [f for f in dict.fromkeys(fields) if f]
    where = f"({src['where']}) AND ({geo_where(src)})"
    n = 0
    half = max(1, limit // 2)
    passes = [("DESC", half), ("ASC", half)] if limit > 4000 else [("DESC", limit)]
    for direction, take in passes:
        params = {"$select": ",".join(fields), "$where": where, "$limit": take}
        if src.get("date_field"):
            params["$order"] = f"{src['date_field']} {direction}"
        rows = get_json(f"{src['endpoint']}?{urllib.parse.urlencode(params, safe='$,*()')}")
        for r in rows:
            lat = num(r.get(src.get("lat_field") or "")) if src.get("lat_field") else None
            lon = lon_num(r.get(src.get("lon_field") or "")) if src.get("lon_field") else None
            if src.get("point_field"):
                lat, lon = point_latlon(r.get(src["point_field"]))
            if src.get("latlon_text_field"):
                lat, lon = parse_latlon_text(r.get(src["latlon_text_field"]))
            if add_record(bucket, city_key, r.get(src.get("id_field") or ""),
                          parse_date(r.get(src.get("date_field") or "")),
                          lat, lon, r.get(src.get("type_field") or ""),
                          r.get(src.get("status_field") or "") if src.get("status_field") else "",
                          r.get(src.get("place_field") or "") if src.get("place_field") else "",
                          kind):
                n += 1
        time.sleep(0.4)
    return n


def strata(total: int, limit: int):
    """Return (offset, take) triples covering newest, middle and oldest rows."""
    if total <= limit:
        return [(0, max(1, min(total, limit)))]
    per = max(1, limit // 3)
    offsets = [0, max(0, (total - per) // 2), max(0, total - per)]
    out, seen = [], set()
    for o in offsets:
        if o in seen:
            continue
        seen.add(o)
        out.append((o, per))
    return out


def fetch_arcgis(src, layer, limit, city_key, bucket, extra="", kind=0, fixed_year=None):
    fields = [src.get("id_field"), src.get("date_field"), src.get("type_field"),
              src.get("status_field"), src.get("place_field"), src.get("lat_field"),
              src.get("lon_field")]
    fields = [f for f in dict.fromkeys(fields) if f]
    where = (f"({src['where']}) AND ({src.get('lat_field')} IS NOT NULL) "
             f"AND ({src.get('lon_field')} IS NOT NULL)")
    if extra:
        where += f" AND ({extra})"
    n = 0
    half = max(1, limit // 2)
    passes = [("DESC", half), ("ASC", half)] if limit > 2000 else [("DESC", limit)]
    for direction, take in passes:
        offset = 0
        got = 0
        while got < take:
            params = {
                "where": where, "outFields": ",".join(fields),
                "returnGeometry": "false", "f": "json",
                "resultOffset": offset, "resultRecordCount": min(1000, take - got),
            }
            if src.get("date_field"):
                params["orderByFields"] = f"{src['date_field']} {direction}"
            d = get_json(f"{layer}/query?{urllib.parse.urlencode(params)}")
            feats = d.get("features", [])
            if not feats:
                break
            for f in feats:
                a = f.get("attributes", {})
                lat = num(a.get(src["lat_field"])); lon = lon_num(a.get(src["lon_field"]))
                if add_record(bucket, city_key, a.get(src.get("id_field") or ""),
                              parse_date(a.get(src.get("date_field") or "")),
                              lat, lon, a.get(src.get("type_field") or ""),
                              a.get(src.get("status_field") or "") if src.get("status_field") else "",
                              a.get(src.get("place_field") or "") if src.get("place_field") else "",
                              kind, fixed_year):
                    n += 1
            offset += len(feats)
            got += len(feats)
            if len(feats) < params["resultRecordCount"]:
                break
            time.sleep(0.3)
    return n


def fetch_ckan(src, limit, city_key, bucket, kind=0):
    fields = [src.get("id_field"), src.get("date_field"), src.get("type_field"),
              src.get("status_field"), src.get("place_field"), src.get("lat_field"),
              src.get("lon_field")]
    cols = ", ".join(f'"{f}"' for f in dict.fromkeys(fields) if f)
    base = (f'FROM "{src["resource_id"]}" '
            f'WHERE ({src["where"]}) AND "{src["lat_field"]}" IS NOT NULL '
            f'AND "{src["lon_field"]}" IS NOT NULL')
    try:
        cq = "https://data.wprdc.org/api/3/action/datastore_search_sql?" + urllib.parse.urlencode(
            {"sql": f'SELECT count(*) AS n {base}'})
        _ = int(get_json(cq)["result"]["records"][0]["n"])
    except Exception:
        pass
    n = 0
    half = max(1, limit // 2)
    passes = [("DESC", half), ("ASC", half)] if limit > 4000 else [("DESC", limit)]
    for direction, take in passes:
        sql = (f'SELECT {cols} {base} ORDER BY "{src["date_field"]}" {direction} '
               f'LIMIT {take}')
        u = "https://data.wprdc.org/api/3/action/datastore_search_sql?" + urllib.parse.urlencode({"sql": sql})
        d = get_json(u)
        for r in d["result"]["records"]:
            if add_record(bucket, city_key, r.get(src["id_field"]),
                          parse_date(r.get(src["date_field"])),
                          num(r.get(src["lat_field"])), lon_num(r.get(src["lon_field"])),
                          r.get(src["type_field"]), r.get(src.get("status_field") or ""),
                          r.get(src.get("place_field") or ""), kind):
                n += 1
        time.sleep(0.3)
    return n


def fetch_source(src, bucket):
    key = src["key"]; city_key = CITY_ALIAS.get(key, key)
    if key in SKIP_MAP:
        return 0
    fixed_year = None
    layer = src.get("layer")
    if src["kind"] == "arcgis_multi":
        fixed_year, layer = src["layers"][-1]
    if key == "bal":
        a = fetch_arcgis(src, layer, 7000, city_key, bucket,
                         extra="SRType<>'SW-Rat Rubout Proactive'", kind=0, fixed_year=fixed_year)
        b = fetch_arcgis(src, layer, 7000, city_key, bucket,
                         extra="SRType='SW-Rat Rubout Proactive'", kind=1, fixed_year=fixed_year)
        return a + b
    if src["kind"] == "socrata":
        return fetch_socrata(src, SAMPLE, city_key, bucket)
    if src["kind"] == "socrata_multi":
        part = src["parts"][0]
        sub = dict(src); sub.update(part)
        return fetch_socrata(sub, SAMPLE, city_key, bucket)
    if src["kind"] == "arcgis":
        return fetch_arcgis(src, layer, SAMPLE, city_key, bucket)
    if src["kind"] == "arcgis_multi":
        return fetch_arcgis(src, layer, SAMPLE, city_key, bucket, fixed_year=fixed_year)
    if src["kind"] == "ckan":
        return fetch_ckan(src, SAMPLE, city_key, bucket)
    return 0


def main() -> int:
    os.makedirs(DATA, exist_ok=True)
    check_path = os.path.join(DATA, "source_check.json")
    checks = {x["key"]: x for x in json.load(open(check_path))}
    by_key = {s["key"]: s for s in SOURCES}
    cache = {}
    if os.path.exists(CACHE):
        try:
            cache = json.load(open(CACHE))
            first = next(iter(cache.values()), [])
            if first and len(first[0]) != 5:
                print("old cache format; refetching", flush=True)
                cache = {}
        except Exception:
            cache = {}

    bucket = {"seen": set(), "rows": []}
    meta_sources = []
    for key in INCLUDED:
        src = by_key[key]
        chk = checks.get(key, {})
        if key in cache:
            for row in cache[key]:
                bucket["rows"].append(tuple(row))
            print(f"[{key}] {len(cache[key])} rows (cache)", flush=True)
        else:
            before = len(bucket["rows"])
            print(f"[{key}] sample ...", flush=True)
            try:
                fetch_source(src, bucket)
            except Exception as exc:  # noqa: BLE001
                print(f"[{key}] SAMPLE ERROR: {str(exc)[:180]}", flush=True)
            cache[key] = [list(r) for r in bucket["rows"][before:]]
            print(f"[{key}] {len(cache[key])} rows", flush=True)
        meta_sources.append((key, src, chk))
        time.sleep(0.4)
    json.dump(cache, open(CACHE, "w"))

    cells = defaultdict(int)
    mapped_by_city = defaultdict(int)
    for lat, lon, year, kind, ci in bucket["rows"]:
        cells[(round(lat, GRID), round(lon, GRID), ci, year, kind)] += 1
        mapped_by_city[ci] += 1

    groups = {}
    order = []
    for key, src, chk in meta_sources:
        ck = CITY_ALIAS.get(key, key)
        if ck not in groups:
            groups[ck] = {
                "key": ck, "name": src["name"], "short": src["short"],
                "population": src.get("population"), "color": src["color"],
                "total_records": 0, "complaint_records": 0,
                "date_min": "9999-99-99", "date_max": "0000-00-00",
                "mapped_sample": 0, "datasets": [], "notes": [],
            }
            order.append(ck)
        g = groups[ck]
        n = int(chk.get("total_records") or 0)
        g["total_records"] += n
        g["complaint_records"] += n
        if chk.get("date_min") and re.match(r"^\d{4}-\d{2}-\d{2}$", chk["date_min"]):
            g["date_min"] = min(g["date_min"], chk["date_min"])
        if chk.get("date_max") and re.match(r"^\d{4}-\d{2}-\d{2}$", chk["date_max"]):
            g["date_max"] = max(g["date_max"], chk["date_max"])
        g["datasets"].append({
            "name": src["dataset"], "url": src["dataset_url"],
            "portal": src["portal"], "note": src["note"], "count": n,
        })
        if src["note"] not in g["notes"]:
            g["notes"].append(src["note"])

    if "bal" in groups:
        groups["bal"]["complaint_records"] = groups["bal"]["total_records"] - BALTIMORE_PROACTIVE
        groups["bal"]["proactive_records"] = BALTIMORE_PROACTIVE

    for ck in order:
        groups[ck]["index"] = CITY_INDEX[ck]
        groups[ck]["mapped_sample"] = mapped_by_city.get(CITY_INDEX[ck], 0)
        if ck in DATE_OVERRIDES:
            groups[ck]["date_min"], groups[ck]["date_max"] = DATE_OVERRIDES[ck]
        if groups[ck]["date_min"].startswith("9999"):
            groups[ck]["date_min"] = ""
        if groups[ck]["date_max"].startswith("0000"):
            groups[ck]["date_max"] = ""

    cities = [groups[k] for k in order]
    total = sum(c["total_records"] for c in cities)
    complaints = sum(c["complaint_records"] for c in cities)
    mapped = sum(c["mapped_sample"] for c in cities)
    cell_rows = [[k[0], k[1], v, k[2], k[3], k[4]] for k, v in cells.items()]
    cell_rows.sort(key=lambda r: (r[3], r[4], r[5], -r[2]))

    meta = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "counts_checked_at": datetime.fromtimestamp(os.path.getmtime(check_path), tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_records": total,
        "complaint_records": complaints,
        "proactive_records": BALTIMORE_PROACTIVE,
        "city_count": len(cities),
        "mapped_sample": mapped,
        "cell_count": len(cell_rows),
        "grid_decimals": GRID,
        "cities": cities,
        "method": ("Official municipal 311/open-data APIs (Socrata, ArcGIS, CKAN), "
                   "queried server-side for exact counts and a recent geolocated sample; "
                   "normalised to city/date/lat/lon/category/status and deduplicated by source id."),
        "caveat": ("311 volume reflects reporting and municipal service programs, not rat population. "
                   "Baltimore's total includes proactive rat-baiting work orders; the complaint-oriented "
                   "total excludes them. The map is a recent geolocated sample, not every historical row."),
    }
    with open(os.path.join(DATA, "cells.json"), "w", encoding="utf-8") as f:
        json.dump(cell_rows, f, separators=(",", ":"))
    with open(os.path.join(DATA, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1)
    print(f"\nwrote {len(cell_rows)} cells, {mapped} sample rows, {total} records, {len(cities)} cities")
    return 0


if __name__ == "__main__":
    sys.exit(main())
