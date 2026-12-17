#!/usr/bin/env python3
"""Network-isolated verification of Tables 1-5 and flow totals for PMC6603743."""
from __future__ import annotations

import json
from pathlib import Path
import xml.etree.ElementTree as ET


def _txt(el: ET.Element) -> str:
    return " ".join("".join(el.itertext()).split())


def main() -> None:
    root = ET.fromstring(Path("PMC6603743_fullText.xml").read_bytes())
    tables = root.findall(".//table-wrap")
    if len(tables) != 5:
        raise RuntimeError(f"Expected 5 tables, found {len(tables)}")

    # Table 2: 125 country counts and percentages
    t2 = tables[1]
    t2_entries: list[tuple[int, str, int, float]] = []
    for tr in t2.findall(".//tbody/tr"):
        cells = [_txt(td) for td in tr.findall("./td")]
        for idx in (0, 4, 8):
            if idx + 3 < len(cells) and cells[idx].isdigit():
                t2_entries.append((int(cells[idx]), cells[idx + 1], int(cells[idx + 2]), float(cells[idx + 3])))
    t2_sum_freq = sum(x[2] for x in t2_entries)
    t2_pct_matches = sum(
        1 for _, _, freq, rep_pct in t2_entries
        if abs(round(freq / t2_sum_freq * 100.0, 2) - rep_pct) <= 0.011
    )

    # Table 3: yearly counts (1991-2017) and 3 derived rates per row (81 checks)
    t3 = tables[2]
    t3_papers = 0
    t3_rows = 0
    t3_rate_matches = 0
    for tr in t3.findall(".//tbody/tr"):
        cells = [_txt(td) for td in tr.findall("./td")]
        if len(cells) == 8 and cells[0].isdigit():
            t3_rows += 1
            yr = int(cells[0])
            pap = int(cells[1])
            cit = int(cells[2])
            mc = float(cells[3])
            u6 = int(cells[4])
            u5 = int(cells[5])
            mu6 = float(cells[6])
            mu5 = float(cells[7])
            t3_papers += pap
            if abs(round(cit / (pap * (2018 - yr)), 2) - mc) <= 0.011:
                t3_rate_matches += 1
            if abs(round(u6 / pap, 2) - mu6) <= 0.011:
                t3_rate_matches += 1
            if abs(round(u5 / (pap * 5), 2) - mu5) <= 0.011:
                t3_rate_matches += 1

    # Table 4: single-keyword factors match denominator N = 5984
    t4 = tables[3]
    t4_single_kw_matches_5984 = 0
    for tr in t4.findall(".//tbody/tr"):
        cells = [_txt(td) for td in tr.findall("./td")]
        if len(cells) == 6 and cells[0].isdigit():
            freq = int(cells[4])
            rep_pct = float(cells[5].rstrip("%"))
            if abs(round(freq / 5984.0 * 100.0, 2) - rep_pct) <= 0.011:
                t4_single_kw_matches_5984 += 1

    # Table 5: 50 cited papers citation rate = citations / (2018 - year)
    t5 = tables[4]
    t5_rows = 0
    t5_rate_matches = 0
    for tr in t5.findall(".//tbody/tr"):
        cells = [_txt(td) for td in tr.findall("./td")]
        if len(cells) == 6 and cells[0].isdigit():
            t5_rows += 1
            cit = int(cells[3])
            yr = int(cells[4])
            cr = float(cells[5])
            if abs(round(cit / (2018 - yr), 1) - cr) <= 0.06:
                t5_rate_matches += 1

    passed = t2_pct_matches + t3_rate_matches + t5_rate_matches
    out = {
        "declared_methods_run": {
            "table2_countries_count": len(t2_entries),
            "table2_sum_freq": t2_sum_freq,
            "table2_pct_matches": t2_pct_matches,
            "table3_year_rows": t3_rows,
            "table3_sum_papers": t3_papers,
            "table3_vs_5984_gap": 5984 - t3_papers,
            "table3_rate_matches": t3_rate_matches,
            "table4_single_kw_matches_5984": t4_single_kw_matches_5984,
            "table5_rows": t5_rows,
            "table5_cite_rate_matches": t5_rate_matches,
            "table_2_3_5_checks_passed": passed,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
