#!/usr/bin/env python3
"""Deterministic reproduction check for ClipKIT (PMC7735675) dataset and strategy arithmetic."""
from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET


def main() -> None:
    tree = ET.parse("PMC7735675_fullText.xml")
    root = tree.getroot()

    # 1. Verify Table 1 strategy rows
    t1 = root.find(".//table-wrap[@id='pbio.3001007.t001']")
    if t1 is None:
        raise RuntimeError("Missing Table 1 in PMC7735675_fullText.xml")
    rows = t1.findall(".//tbody/tr")
    strategy_rows = len(rows)

    # 2. Extract reported base alignment counts and total MSAs from Results section
    sec2 = root.find(".//sec[@id='sec002']")
    sec2_text = " ".join("".join(sec2.itertext()).split()) if sec2 is not None else ""
    m_eq = re.search(
        r"generating a total of ([\d,]+) MSAs \[\(([\d,]+) mammalian \+ ([\d,]+) yeast \+ ([\d,]+) simulated MSAs\) \* \((\d+) trimming strategies",
        sec2_text,
    )
    if not m_eq:
        raise RuntimeError("Could not parse benchmark MSA equation in Results")

    reported_total = int(m_eq.group(1).replace(",", ""))
    mammalian_n = int(m_eq.group(2).replace(",", ""))
    yeast_n = int(m_eq.group(3).replace(",", ""))
    sim_n = int(m_eq.group(4).replace(",", ""))
    reported_strategies = int(m_eq.group(5))

    base_alignments = mammalian_n + yeast_n + sim_n
    recomputed_total = base_alignments * strategy_rows

    # 3. Check exact 0.90 gap-fraction realizability across the 6 taxon counts
    taxon_counts = [24, 12, 93, 70, 46, 96]
    exact_09_possible = {n: ((9 * n) % 10 == 0) for n in taxon_counts}

    out = {
        "declared_methods_run": {
            "total_msas": recomputed_total,
            "reported_total_msas": reported_total,
            "base_alignments": base_alignments,
            "strategy_rows": strategy_rows,
            "reported_strategies": reported_strategies,
            "exact_match": (recomputed_total == reported_total and strategy_rows == reported_strategies),
            "exact_09_gap_boundary_possible": exact_09_possible,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
