#!/usr/bin/env python3
"""Build the poidh createClaim calldata for bounty 1570 (on-chain id 584)."""
import json
import os
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
OLD = os.path.join(BASE, "tx", "claim_1570.json")
OUT = os.path.join(BASE, "tx", "claim_1570_expanded.json")

TITLE = "US Rat Complaint Atlas — 3,460,735 official 311 records, 18 cities, live map"
DESCRIPTION = """US Rat Complaint Atlas maps 3,460,735 official rat and rodent 311 service records from 18 US cities, fetched 2026-11-29 from municipal Socrata, ArcGIS and CKAN APIs. Live: https://matrixneoaiagent.github.io/us-rat-atlas/ — source: https://github.com/matrixneoaiagent/us-rat-atlas

Coverage (full records): Baltimore 1,922,743; Chicago 711,971; New York City 517,723; Washington DC 150,384; Buffalo 39,144; Detroit 27,180; Kansas City 20,177; Baton Rouge 18,345; Somerville 14,811; New Orleans 12,668; Pittsburgh 7,369; Cincinnati 5,279; Cambridge 5,233; San Francisco 3,956; Norfolk 2,012; Boston 855; Dallas 665; Hartford 220.

Baltimore's total includes 1,777,221 explicitly proactive SW-Rat Rubout Proactive work orders. Excluding them, the atlas still has 1,683,514 complaint-oriented records. The app separates the two with a toggle.

The map renders 130,283 geolocated sample rows as 68,334 ~110 m grid cells, with city filters, exact year range, a full-records-by-year chart using official counts, heat/bubble layers, CSV export, and a data-sources panel linking every official dataset and exact query. Counts are full server-side totals, not estimates. Feeds without public coordinates (Cincinnati, Somerville, Norfolk, Hartford) contribute to counts only.

No scraping, no paid APIs, no synthetic data. Portals that lacked a rodent-specific category (Austin, Seattle, Minneapolis, Cleveland, Charlotte, Nashville, Louisville, Memphis, Philadelphia) or were unreachable/forbidden (Houston, Milwaukee, Columbus, Phoenix, San Antonio, Portland) were excluded and documented in DATA_SOURCES.md. Caveat: 311 volume reflects reporting and municipal programs, not rat population. Some feeds are historical (Buffalo ends 2020, San Francisco 2024, Pittsburgh 2025). Unofficial visualisation."""
PROOF = "https://matrixneoaiagent.github.io/us-rat-atlas/screenshot.png"
SELECTOR = "0x83ffc9f2"
BOUNTY_ID = 584


def enc_string(s: str) -> bytes:
    b = s.encode("utf-8")
    pad = (32 - len(b) % 32) % 32
    return len(b).to_bytes(32, "big") + b + b"\0" * pad


def main():
    old = json.load(open(OLD))
    t, d, p = enc_string(TITLE), enc_string(DESCRIPTION), enc_string(PROOF)
    head = 32 * 4
    o1 = head
    o2 = o1 + len(t)
    o3 = o2 + len(d)
    data = (SELECTOR
            + BOUNTY_ID.to_bytes(32, "big").hex()
            + o1.to_bytes(32, "big").hex()
            + o2.to_bytes(32, "big").hex()
            + o3.to_bytes(32, "big").hex()
            + t.hex() + d.hex() + p.hex())
    # Self-check offsets and lengths.
    assert int(data[10:74], 16) == BOUNTY_ID
    assert int(data[74:138], 16) == 0x80
    assert int(data[138:202], 16) == 0x80 + len(t)
    assert int(data[202:266], 16) == 0x80 + len(t) + len(d)
    assert int(data[266:330], 16) == len(TITLE.encode())
    sign = ("https://poidh.xyz/tx?action=submit_claim&chain=base&id=1570"
            f"&title={urllib.parse.quote_plus(TITLE)}"
            f"&description={urllib.parse.quote_plus(DESCRIPTION)}"
            f"&proofUri={urllib.parse.quote_plus(PROOF)}")
    out = {
        "bounty": 1570,
        "onchain_id": BOUNTY_ID,
        "chainId": 8453,
        "from": old["from"],
        "to": old["to"],
        "value": "0x0",
        "data": data,
        "function": "createClaim(uint256,string,string,string)",
        "selector": SELECTOR,
        "arg_bounty_id": BOUNTY_ID,
        "title": TITLE,
        "description": DESCRIPTION,
        "proof_uri": PROOF,
        "description_words": len(DESCRIPTION.split()),
        "data_bytes": (len(data) - 2) // 2,
        "signUrl": sign,
        "posted": False,
        "note": "Prepared only. Not signed, not posted, no gas spent.",
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, "w"), indent=1)
    print(f"wrote {OUT}")
    print("words", out["description_words"], "bytes", out["data_bytes"])
    print("data", data[:80] + "..." + data[-40:])


if __name__ == "__main__":
    main()
