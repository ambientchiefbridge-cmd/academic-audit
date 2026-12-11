#!/usr/bin/env python3
"""Deterministic reproduction witness for clin-pmc6112627 (S1 Data, pmed.1002645.s007.xlsx)."""
import json
from collections import Counter
import openpyxl


def main() -> None:
    wb = openpyxl.load_workbook("blob_pmc_s007_data.xlsx", read_only=True, data_only=True)
    ws = wb["RAW_DATA"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = rows[0]
    data = [r for r in rows[1:] if r[0] is not None]
    idx = {h: i for i, h in enumerate(hdr)}
    gmap = {1: 1, 7: 1, 4: 2, 5: 2, 3: 3, 6: 3, 2: 4, 8: 4}

    q74_yes = Counter()
    q74_no = Counter()
    fu_participants = 0
    unique_testers = 0

    for r in data:
        g = gmap[r[idx["Q1"]]]
        if r[idx["Q74"]] == 1:
            q74_yes[g] += 1
        elif r[idx["Q74"]] == 2:
            q74_no[g] += 1

        any_fu = any(
            r[idx[f"F{fu}Q7"]] in (1, 2) or r[idx[f"F{fu}Q12"]] in (1, 2)
            for fu in (1, 2, 3, 4)
        )
        any_test = any(
            r[idx[f"F{fu}Q7"]] == 1 or r[idx[f"F{fu}Q12"]] == 1
            for fu in (1, 2, 3, 4)
        )
        if any_fu:
            fu_participants += 1
        if any_test:
            unique_testers += 1

    fu1_g1_num = sum(
        1
        for r in data
        if gmap[r[idx["Q1"]]] == 1
        and (r[idx["F1Q7"]] in (1, 2) or r[idx["F1Q12"]] in (1, 2))
        and (r[idx["F1Q7"]] == 1 or r[idx["F1Q12"]] == 1)
    )
    fu1_g1_den = sum(
        1
        for r in data
        if gmap[r[idx["Q1"]]] == 1
        and (r[idx["F1Q7"]] in (1, 2) or r[idx["F1Q12"]] in (1, 2))
    )

    out = {
        "declared_methods_run": {
            "enrolled_n": len(data),
            "ever_tested_yes_by_group": [q74_yes[g] for g in (1, 2, 3, 4)],
            "ever_tested_yes_total": sum(q74_yes.values()),
            "ever_tested_no_total": sum(q74_no.values()),
            "fu_participants_n": fu_participants,
            "unique_fu_testers": unique_testers,
            "fu1_g1_num": fu1_g1_num,
            "fu1_g1_den": fu1_g1_den,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
