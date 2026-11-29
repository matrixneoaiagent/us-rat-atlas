#!/usr/bin/env python3
"""Verify every configured source: exact count, date range, and query used."""
import json
import os
import sys
import time
import urllib.parse
import urllib.request
import concurrent.futures as cf

from sources import SOURCES

UA = {"User-Agent": "us-rat-atlas/2.0 (open-data research; matrixneoaiagent@gmail.com)"}
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "data", "source_check.json")


def get(url, timeout=150):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def socrata_count(ep, where):
    q = urllib.parse.urlencode({"$select": "count(*)", "$where": where})
    rows = get(f"{ep}?{q}")
    return int(rows[0]["count"]) if rows else 0


def socrata_bound(ep, where, field, desc=False):
    q = urllib.parse.urlencode({
        "$select": field, "$where": where,
        "$order": f"{field} {'DESC' if desc else 'ASC'}", "$limit": 1,
    })
    rows = get(f"{ep}?{q}")
    return (rows[0].get(field) or "")[:10] if rows else ""


def arcgis_count(url, where):
    q = urllib.parse.urlencode({"where": where, "returnCountOnly": "true", "f": "json"})
    d = get(f"{url}/query?{q}")
    if "count" not in d:
        raise RuntimeError(str(d)[:160])
    return int(d["count"])


def arcgis_bound(url, where, field, desc=False):
    q = urllib.parse.urlencode({
        "where": where, "outFields": field,
        "orderByFields": f"{field} {'DESC' if desc else 'ASC'}",
        "resultRecordCount": 1, "returnGeometry": "false", "f": "json",
    })
    d = get(f"{url}/query?{q}")
    feats = d.get("features", [])
    if not feats:
        return ""
    return str(feats[0].get("attributes", {}).get(field) or "")[:10]


def ckan_count(rid, where):
    q = f'SELECT count(*) AS n FROM "{rid}" WHERE {where}'
    u = "https://data.wprdc.org/api/3/action/datastore_search_sql?" + urllib.parse.urlencode({"sql": q})
    d = get(u)
    return int(d["result"]["records"][0]["n"])


def ckan_bound(rid, where, field, desc=False):
    q = f'SELECT "{field}" AS v FROM "{rid}" WHERE {where} ORDER BY "{field}" {"DESC" if desc else "ASC"} LIMIT 1'
    u = "https://data.wprdc.org/api/3/action/datastore_search_sql?" + urllib.parse.urlencode({"sql": q})
    d = get(u)
    recs = d["result"]["records"]
    return str(recs[0]["v"] or "")[:10] if recs else ""


def check(src):
    out = dict(src)
    out.pop("layers", None); out.pop("parts", None)
    out["parts_out"] = []
    total = 0
    dmin, dmax = "9999-99-99", "0000-00-00"
    try:
        if src["kind"] == "socrata":
            n = socrata_count(src["endpoint"], src["where"])
            total += n
            if src.get("date_field"):
                a = socrata_bound(src["endpoint"], src["where"], src["date_field"])
                b = socrata_bound(src["endpoint"], src["where"], src["date_field"], True)
                dmin, dmax = (a or dmin), (b or dmax)
            out["parts_out"].append({"count": n})
        elif src["kind"] == "socrata_multi":
            for part in src["parts"]:
                n = socrata_count(part["endpoint"], part["where"])
                total += n
                if part.get("date_field"):
                    a = socrata_bound(part["endpoint"], part["where"], part["date_field"])
                    b = socrata_bound(part["endpoint"], part["where"], part["date_field"], True)
                    dmin, dmax = min(dmin, a or dmin), max(dmax, b or dmax)
                out["parts_out"].append({"endpoint": part["endpoint"], "where": part["where"], "count": n})
        elif src["kind"] == "arcgis":
            n = arcgis_count(src["layer"], src["where"])
            total += n
            if src.get("date_field"):
                a = arcgis_bound(src["layer"], src["where"], src["date_field"])
                b = arcgis_bound(src["layer"], src["where"], src["date_field"], True)
                dmin, dmax = (a or dmin), (b or dmax)
            out["parts_out"].append({"layer": src["layer"], "count": n})
        elif src["kind"] == "arcgis_multi":
            for year, url in src["layers"]:
                n = arcgis_count(url, src["where"])
                total += n
                out["parts_out"].append({"year": year, "layer": url, "count": n})
            years = [y for y, _ in src["layers"] if any(p["year"] == y for p in out["parts_out"])]
            dmin, dmax = f"{min(years)}-01-01", f"{max(years)}-12-31"
        elif src["kind"] == "ckan":
            n = ckan_count(src["resource_id"], src["where"])
            total += n
            if src.get("date_field"):
                a = ckan_bound(src["resource_id"], src["where"], src["date_field"])
                b = ckan_bound(src["resource_id"], src["where"], src["date_field"], True)
                dmin, dmax = (a or dmin), (b or dmax)
            out["parts_out"].append({"count": n})
        out["total_records"] = total
        out["date_min"] = "" if dmin.startswith("9999") else dmin
        out["date_max"] = "" if dmax.startswith("0000") else dmax
        out["ok"] = True
    except Exception as e:
        out["ok"] = False
        out["error"] = str(e)[:300]
        out["total_records"] = total
    return out


def main():
    only = sys.argv[1:]
    items = [s for s in SOURCES if not only or s["key"] in only]
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(check, items))
    for r in results:
        print(f"{r['key']:6} {r['total_records']:>9}  {r.get('date_min','')}..{r.get('date_max','')}  "
              f"{'OK' if r['ok'] else 'ERR ' + r.get('error','')[:90]}")
    # merge into existing cache so partial runs do not drop sources
    cache = {}
    if os.path.exists(OUT):
        try:
            cache = {x["key"]: x for x in json.load(open(OUT))}
        except Exception:
            cache = {}
    for r in results:
        cache[r["key"]] = r
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(list(cache.values()), open(OUT, "w"), indent=1)
    print(f"\nwrote {len(cache)} -> {OUT}")


if __name__ == "__main__":
    main()
