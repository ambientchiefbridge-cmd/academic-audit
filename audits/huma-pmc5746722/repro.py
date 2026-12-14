#!/usr/bin/env python3
"""Offline deterministic verification script for huma-pmc5746722."""
from __future__ import annotations

import json
from pathlib import Path
import re
from lxml import etree

FILES = [
    "PMC5746722_fullText.xml",
    "PMC4912032_fullText.xml",
    "PMC5245734_fullText.xml",
    "PMC8634694_fullText.xml",
    "PMC4415939_fullText.xml",
]

def norm_text(node: etree._Element) -> str:
    return " ".join(" ".join(node.itertext()).split())

def shingles(text: str, k: int = 8) -> set[str]:
    toks = re.findall(r"[a-z0-9]+", text.lower())
    return {" ".join(toks[i : i + k]) for i in range(max(0, len(toks) - k + 1))}

def main() -> None:
    target_root = etree.fromstring(Path("PMC5746722_fullText.xml").read_bytes())
    refs = target_root.xpath(".//ref-list/ref")
    dois = [
        "".join(p.itertext()).strip()
        for r in refs
        for p in r.xpath(".//pub-id[@pub-id-type='doi']")
    ]
    pmids = [
        "".join(p.itertext()).strip()
        for r in refs
        for p in r.xpath(".//pub-id[@pub-id-type='pmid']")
    ]
    secs = target_root.xpath(".//body/sec")
    figs = target_root.xpath(".//fig")
    tables = target_root.xpath(".//table-wrap")

    body_text = norm_text(target_root.find(".//body"))
    t_sh8 = shingles(body_text, 8)
    overlaps = {}
    for fn in FILES[1:]:
        proot = etree.fromstring(Path(fn).read_bytes())
        ptxt = norm_text(proot)
        overlaps[fn] = len(t_sh8 & shingles(ptxt, 8))

    checks_ok = (
        len(secs) == 5
        and len(figs) == 1
        and len(tables) == 0
        and len(refs) == 61
        and len(dois) == 45
        and len(pmids) == 43
        and all(v == 0 for v in overlaps.values())
    )
    out = {
        "declared_methods_run": {
            "section_count": len(secs),
            "figure_count": len(figs),
            "table_count": len(tables),
            "reference_count": len(refs),
            "doi_count": len(dois),
            "pmid_count": len(pmids),
            "eight_gram_overlaps": overlaps,
            "verified_clean_indicator": 1.0 if checks_ok else 0.0,
        }
    }
    print(json.dumps(out, sort_keys=True))

if __name__ == "__main__":
    main()
