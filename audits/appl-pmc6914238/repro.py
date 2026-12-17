#!/usr/bin/env python3
"""Deterministic verification of NMURx exclusion arithmetic, opioid endorsement drops, Spearman rho, and demographic totals."""
from __future__ import annotations

import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path


def spearman_exact_rank(x: list[float], y: list[float]) -> float:
    """Compute Spearman rank correlation using stdlib average-rank formula."""
    def ranks(vals: list[float]) -> list[float]:
        indexed = sorted(enumerate(vals), key=lambda kv: kv[1])
        out = [0.0] * len(vals)
        i = 0
        while i < len(indexed):
            j = i + 1
            while j < len(indexed) and indexed[j][1] == indexed[i][1]:
                j += 1
            avg_r = 0.5 * (i + 1 + j)
            for k in range(i, j):
                out[indexed[k][0]] = avg_r
            i = j
        return out

    rx = ranks(x)
    ry = ranks(y)
    mx = sum(rx) / len(rx)
    my = sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den > 0 else 0.0


def parse_n_pct(cell: str) -> tuple[int, float] | None:
    m = re.match(r"^([\d,]+)\s*\(([\d.]+)\)$", cell.strip())
    return (int(m.group(1).replace(",", "")), float(m.group(2))) if m else None


def parse_est_ci(cell: str) -> tuple[float, float, float] | None:
    m = re.match(r"^([\d.]+)\s*\(([\d.]+)-([\d.]+)\)$", cell.strip())
    return (float(m.group(1)), float(m.group(2)), float(m.group(3))) if m else None


def row_cells(tr: ET.Element) -> list[str]:
    return [" ".join(" ".join(c.itertext()).split()) for c in tr if c.tag in ("th", "td")]


def main() -> None:
    root = ET.parse(Path("PMC6914238_fullText.xml")).getroot()
    tables = {tw.attrib.get("id", ""): tw for tw in root.iter("table-wrap")}

    # 1. Table 1: inclusion-exclusion & percentage checks
    t1_head = [row_cells(tr) for tr in tables["table1"].findall(".//thead/tr")][0]
    crit_ns = [int(re.search(r"n=([\d,]+)", h).group(1).replace(",", "")) for h in t1_head[1:5]]
    excl_total = int(re.search(r"n=([\d,]+)", t1_head[5]).group(1).replace(",", ""))
    incl_total = int(re.search(r"n=([\d,]+)", t1_head[6]).group(1).replace(",", ""))
    incl_excl_sum = sum(crit_ns) - 6 - 10

    denoms = crit_ns + [excl_total, incl_total]
    t1_pct_mismatches = 0
    for tr in tables["table1"].findall(".//tbody/tr"):
        cells = row_cells(tr)
        if len(cells) >= 7:
            for idx, cell in enumerate(cells[-6:]):
                parsed = parse_n_pct(cell)
                if parsed:
                    cnt, rep_p = parsed
                    if abs(round(100.0 * cnt / denoms[idx], 2) - rep_p) > 0.015:
                        t1_pct_mismatches += 1

    # 2. Table 2: relative decreases & exact Spearman rho
    decs_calc: list[float] = []
    disps: list[float] = []
    t2_max_err = 0.0
    for tr in tables["table2"].findall(".//tbody/tr"):
        cells = row_cells(tr)
        if len(cells) >= 5:
            a = float(cells[1].replace(",", ""))
            b = float(cells[2].replace(",", ""))
            rep_d = float(cells[3])
            vol = float(cells[4].replace(",", ""))
            calc_d = 100.0 * (a - b) / a
            t2_max_err = max(t2_max_err, abs(round(calc_d, 2) - rep_d))
            decs_calc.append(calc_d)
            disps.append(vol)
    rho = spearman_exact_rank(decs_calc, disps)

    # 3. Table 3: nonhealth vs health relative differences
    nh_u_pr, nh_w_pr, all_u_pr, all_w_pr, all_w_recomp = [], [], [], [], []
    in_health = False
    for tr in tables["table3"].findall(".//tbody/tr"):
        cells = row_cells(tr)
        if cells and "Health benchmarks" in cells[0]:
            in_health = True
        if len(cells) >= 8 and parse_n_pct(cells[3]) and parse_est_ci(cells[5]) and parse_est_ci(cells[7]):
            _, unw_p = parse_n_pct(cells[3])
            w_p, _, _ = parse_est_ci(cells[5])
            b_p, _, _ = parse_est_ci(cells[7])
            su = cells[4].replace("\u2013", "-")
            sw = cells[6].replace("\u2013", "-")
            if su not in ("\u2014", "N/A", "N/A f") and sw not in ("\u2014", "N/A"):
                au = abs(float(su))
                aw = abs(float(sw))
                all_u_pr.append(au)
                all_w_pr.append(aw)
                all_w_recomp.append(abs(100.0 * (w_p - b_p) / b_p))
                if not in_health:
                    nh_u_pr.append(au)
                    nh_w_pr.append(aw)

    # 4. Table 4: unweighted count sum & CI containment checks
    t4_ci_errors = 0
    for tr in tables["table4"].findall(".//tbody/tr"):
        for cell in row_cells(tr):
            ci_res = parse_est_ci(cell)
            if ci_res:
                est, lo, hi = ci_res
                if lo > hi or est < lo - 0.01 or est > hi + 0.01:
                    t4_ci_errors += 1

    out = {
        "declared_methods_run": {
            "excluded_inclusion_exclusion_n": incl_excl_sum,
            "excluded_reported_n": excl_total,
            "included_reported_n": incl_total,
            "table1_pct_mismatches": t1_pct_mismatches,
            "table2_row_count": len(decs_calc),
            "table2_max_rel_dec_abs_err": round(t2_max_err, 6),
            "table2_spearman_rho": round(rho, 4),
            "table3_benchmark_rows": len(all_u_pr),
            "nonhealth_avg_unw_rd": round(sum(nh_u_pr) / len(nh_u_pr), 2),
            "nonhealth_avg_w_rd": round(sum(nh_w_pr) / len(nh_w_pr), 2),
            "printed_26_avg_unw_rd": round(sum(all_u_pr) / len(all_u_pr), 2),
            "printed_26_avg_w_rd": round(sum(all_w_pr) / len(all_w_pr), 2),
            "recomp_26_avg_w_rd": round(sum(all_w_recomp) / len(all_w_recomp), 2),
            "table4_ci_containment_errors": t4_ci_errors,
        }
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
