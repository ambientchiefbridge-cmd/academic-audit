#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify CHARM hierarchical ROI counts from the NMT v2.0 distribution CSV against Table 3."""
from __future__ import annotations

import csv
import json
from pathlib import Path

# Hippocampal CHARM indices removed from volumetric NIfTI files in NMT v2.0
# directory version 21 (2020-09-27) due to overlap with SARM, while still
# listed in CHARM_key_table.csv and counted in text section 3.2 and Fig. 5.
HIPPOCAMPAL_EXCLUDED_IDS = {"140", "141", "142", "143", "144", "145", "146", "147"}


def _roi_id(cell: str) -> str:
    return cell.split(":", 1)[0].strip()


def _count_levels(rows: list[list[str]], exclude_ids: set[str]) -> tuple[list[int], int]:
    level_counts: list[int] = []
    all_ids: set[str] = set()
    for col in range(6):
        seen: set[str] = set()
        for row in rows:
            if len(row) <= col:
                continue
            val = row[col].strip()
            if not val:
                continue
            rid = _roi_id(val)
            if rid in exclude_ids:
                continue
            seen.add(val)
            all_ids.add(rid)
        level_counts.append(len(seen))
    return level_counts, len(all_ids)


def main() -> None:
    csv_path = Path("data/CHARM_key_table.csv")
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.reader(fh))

    data_rows = rows[1:]
    full_counts, full_unique = _count_levels(data_rows, set())
    active_counts, active_unique = _count_levels(data_rows, HIPPOCAMPAL_EXCLUDED_IDS)

    out = {
        "declared_methods_run": {
            "level_counts": full_counts,
            "unique_regions_total": full_unique,
            "level6_roi_count": float(full_counts[5]),
        },
        "mechanism_counterfactual_run": {
            "mechanism_type": "undeclared_subset",
            "excluded_hippocampal_ids": sorted(HIPPOCAMPAL_EXCLUDED_IDS),
            "level_counts": active_counts,
            "unique_regions_total": active_unique,
            "level6_roi_count": float(active_counts[5]),
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
