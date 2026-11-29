#!/usr/bin/env python3
"""Exact per-year counts for every source, where the API supports grouping."""
import json
import os
import urllib.parse
import urllib.request
import concurrent.futures as cf

from sources import SOURCES

UA = {"User-Agent": "us-rat-atlas/2.0 (open-data research; matrixneoaiagent@gmail.com)"}
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")


def get(url, timeout=180):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def socrata_years(ep, where, field):
    p = {"$select": f"date_trunc_y({field}) as y,count(*) as n",
         "$where": where, "$group": "y", "$order": "y"}
    u = f"{ep}?{urllib.parse.urlencode(p, safe='$(),')}"
    out = {}
    for r in get(u):
        y = str(r.get("y") or "")[:4]
        if y.isdigit():
            out[int(y)] = out.get(int(y), 0) + int(r["n"])
    return out


def arcgis_years(url, where, field, idfield):
    # ArcGIS hosted layers generally accept EXTRACT(YEAR FROM date) as a group field.
    p = {
        "where": where,
        "groupByFieldsForStatistics": f"EXTRACT(YEAR FROM {field})",
        "outStatistics": json.dumps([{
            "statisticType": "count", "onStatisticField": idfield,
            "outStatisticFieldName": "n",
        }]),
        "returnGeometry": "false", "f": "json",
    }
    d = get(f"{url}/query?{urllib.parse.urlencode(p)}")
    out = {}
    for f in d.get("features", []):
        a = f.get("attributes", {})
        y = None
        for k, v in a.items():
            if k.upper().startswith("EXTRACT") or k.upper().startswith("YEAR"):
                y = str(v)
        if y and y[:4].isdigit():
            out[int(y[:4])] = out.get(int(y[:4]), 0) + int(a.get("n", 0))
    return out


def ckan_years(rid, where, field):
    sql = (f'SELECT EXTRACT(YEAR FROM "{field}") AS y, count(*) AS n FROM "{rid}" '
           f'WHERE {where} GROUP BY 1 ORDER BY 1')
    u = "https://data.wprdc.org/api/3/action/datastore_search_sql?" + urllib.parse.urlencode({"sql": sql})
    out = {}
    for r in get(u)["result"]["records"]:
        try:
            out[int(r["y"])] = int(r["n"])
        except Exception:
            pass
    return out


def years_for(src, checks):
    key = src["key"]
    try:
        if src["kind"] == "socrata":
            return socrata_years(src["endpoint"], src["where"], src["date_field"])
        if src["kind"] == "socrata_multi":
            out = {}
            for part in src["parts"]:
                for y, n in socrata_years(part["endpoint"], part["where"], part["date_field"]).items():
                    out[y] = out.get(y, 0) + n
            return out
        if src["kind"] == "arcgis":
            return arcgis_years(src["layer"], src["where"], src["date_field"], src["id_field"])
        if src["kind"] == "arcgis_multi":
            out = {}
            for p in checks.get(key, {}).get("parts_out", []):
                y = p.get("year")
                if y:
                    out[int(y)] = out.get(int(y), 0) + int(p.get("count") or 0)
            return out
        if src["kind"] == "ckan":
            return ckan_years(src["resource_id"], src["where"], src["date_field"])
    except Exception as e:
        print(f"[{key}] yearly ERR {str(e)[:120]}")
    return {}


def main():
    checks = {x["key"]: x for x in json.load(open(os.path.join(DATA, "source_check.json")))}
    by_key = {s["key"]: s for s in SOURCES}
    included = ["nyc", "nyc2", "chi", "chi2", "bal", "dc", "bos", "det", "cin",
                "buf", "cmb", "som", "nola", "nor", "br", "kc", "dal", "pit",
                "htf", "sfo"]
    alias = {"nyc2": "nyc", "chi2": "chi"}
    # Baltimore's explicitly proactive SW-Rat Rubout Proactive work orders by year.
    proactive_bal = {
        2010: 11324, 2011: 32242, 2012: 21538, 2013: 32940, 2014: 66613,
        2015: 106720, 2016: 109224, 2017: 126358, 2018: 167360,
        2019: 143345, 2020: 117726, 2021: 153815, 2022: 134079,
        2023: 133589, 2024: 148549, 2025: 117735, 2026: 154064,
    }
    out = {}
    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        futs = {ex.submit(years_for, by_key[k], checks): k for k in included}
        for fut in cf.as_completed(futs):
            key = futs[fut]
            y = fut.result()
            ck = alias.get(key, key)
            dst = out.setdefault(ck, {})
            for year, n in y.items():
                dst[year] = dst.get(year, 0) + n
            print(f"[{key}] {len(y)} years {sum(y.values())}")
    out["_bal_proactive"] = {str(k): v for k, v in proactive_bal.items()}
    json.dump(out, open(os.path.join(DATA, "yearly.json"), "w"), indent=1)
    print("wrote data/yearly.json")


if __name__ == "__main__":
    main()
