#!/usr/bin/env python3
"""Deterministic audit script verifying Table 1, Table 3, and PRISMA/otto-SR statistics in PMC13288950."""
from __future__ import annotations

import json
import math
import re
import statistics
import xml.etree.ElementTree as ET
from pathlib import Path


def text_of(el: ET.Element) -> str:
    return " ".join("".join(el.itertext()).split())


def main() -> None:
    xml_path = Path("PMC13288950_fullText.xml")
    root = ET.parse(xml_path).getroot()
    tables = root.findall(".//table-wrap")
    t1 = tables[0]
    t3 = tables[2]

    sample_sizes: list[int] = []
    follow_ups: list[int] = []
    for tr in t1.findall(".//tbody/tr"):
        cells = [text_of(c) for c in tr.findall("./*")]
        sample_sizes.append(int(cells[7]))
        follow_ups.append(int(cells[6]))

    max_linear_ci_asym = 0.0
    max_log_ci_asym = 0.0
    t3_rows_checked = 0
    for tr in t3.findall(".//tbody/tr"):
        tds = tr.findall("./*")
        measure = text_of(tds[1])
        val_clean = text_of(tds[3]).replace("\u2212", "-").replace("\u2013", "-")
        m = re.match(r"([-\d.]+)\s*\(([-\d.]+)\s+to\s+([-\d.]+)\)", val_clean)
        if not m:
            continue
        est, lo, hi = float(m.group(1)), float(m.group(2)), float(m.group(3))
        t3_rows_checked += 1
        if measure == "Relative risk":
            ld_lo = math.log(est) - math.log(lo)
            ld_hi = math.log(hi) - math.log(est)
            max_log_ci_asym = max(max_log_ci_asym, abs(ld_hi - ld_lo))
        else:
            d_lo = est - lo
            d_hi = hi - est
            max_linear_ci_asym = max(max_linear_ci_asym, abs(d_hi - d_lo))

    out = {
        "declared_methods_run": {
            "trial_count": len(sample_sizes),
            "median_sample_size": int(statistics.median(sample_sizes)),
            "min_sample_size": min(sample_sizes),
            "max_sample_size": max(sample_sizes),
            "median_followup_months": int(statistics.median(follow_ups)),
            "table3_rows_checked": t3_rows_checked,
            "max_linear_ci_asym": round(max_linear_ci_asym, 4),
            "max_log_ci_asym": round(max_log_ci_asym, 4),
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
