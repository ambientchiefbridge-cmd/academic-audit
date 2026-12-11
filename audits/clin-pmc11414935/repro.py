#!/usr/bin/env python3
"""Offline reproduction script for clin-pmc11414935 (HVTN 100 Part B, PMC11414935).

License: Apache-2.0
Verifies Table 1/Table 2 cohort and demographic counts, inline safety percentages,
two-sided Barnard exact tests, and ClinicalTrials.gov NCT02404311 Part B outcome
and adverse-event alignments from extracted CSV tables in data/.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
from scipy.stats import barnard_exact


def _round_half_up(numerator: int, denominator: int, decimals: int = 1) -> float:
    quant = Decimal("1") if decimals == 0 else Decimal("1." + "0" * decimals)
    val = (Decimal(numerator) * Decimal(100)) / Decimal(denominator)
    return float(val.quantize(quant, rounding=ROUND_HALF_UP))


def main() -> None:
    data_dir = Path("data")
    with (data_dir / "partb_demographics_and_safety.csv").open("r", encoding="utf-8") as fh:
        demo_rows = list(csv.DictReader(fh))
    with (data_dir / "nct02404311_partb_outcomes.csv").open("r", encoding="utf-8") as fh:
        om_rows = list(csv.DictReader(fh))
    with (data_dir / "nct02404311_partb_aes.csv").open("r", encoding="utf-8") as fh:
        ae_rows = list(csv.DictReader(fh))

    # 1. Verify Table 2 sex & race counts and 1-decimal percentages
    t2_max_diff = 0.0
    t2_checked = 0
    for row in demo_rows:
        if row["section"].startswith(("sex_", "race_")):
            cnt = int(row["count"])
            den = int(row["denominator"])
            pub = float(row["published_pct"])
            calc = _round_half_up(cnt, den, 1)
            t2_max_diff = max(t2_max_diff, abs(calc - pub))
            t2_checked += 1

    # 2. Verify inline safety percentages (note Grade 2 erythema 4/63 = 6.3492% -> 6.3% vs 6.4%)
    inline_exact = 0
    erythema_exact_pct = 0.0
    for row in demo_rows:
        if row["section"] in ("reactogenicity", "ae_any_paper", "ae_creatinine_g3"):
            cnt = int(row["count"])
            den = int(row["denominator"])
            pub = float(row["published_pct"])
            calc = _round_half_up(cnt, den, 1)
            if row["arm"] == "vaccinees_g2_erythema":
                erythema_exact_pct = round(cnt * 100.0 / den, 6)
            if abs(calc - pub) == 0.0:
                inline_exact += 1

    # 3. Exact two-sided Barnard tests reported in Results
    # Paper AEs: 28/63 vaccinees vs 1/7 placebo
    ae_paper_barnard = float(barnard_exact([[28, 35], [1, 6]], alternative="two-sided").pvalue)
    # Paper Month 30.5 ADCC TV1: 23/30 T1b (76.7%) vs 13/28 T1a (46.4%)
    adcc_tv1_barnard = float(barnard_exact([[23, 7], [13, 15]], alternative="two-sided").pvalue)

    # 4. Aggregate NCT02404311 Part B outcomes across combined vaccinees (T1a + T1b)
    grouped: dict[tuple[int, str], dict[str, tuple[int, int]]] = defaultdict(dict)
    for row in om_rows:
        om_idx = int(row["om_index"])
        cls = row["class_title"]
        arm = row["arm"]
        if arm in ("T1a", "T1b") and row["category"] in ("Responder", "Moderate"):
            grouped[(om_idx, cls)][arm] = (int(row["count"]), int(row["denominator"]))

    # Key combined vaccinee rates cited in PMC11414935 prose
    def comb(om_idx: int, cls: str) -> tuple[int, int, float]:
        d = grouped[(om_idx, cls)]
        num = d["T1a"][0] + d["T1b"][0]
        den = d["T1a"][1] + d["T1b"][1]
        return num, den, num * 100.0 / den

    _, _, gp120_m30_zm96 = comb(35, "96ZM651.D11gp120.avi (Month 30)")
    _, _, gp120_m30_1086 = comb(35, "1086C_D7gp120.avi/293F (Month 30)")
    _, _, gp120_m305_zm96 = comb(23, "96ZM651.D11gp120.avi")
    _, _, gp120_m36_zm96 = comb(35, "96ZM651.D11gp120.avi (Month 36)")
    _, _, cd4_m30_1086 = comb(39, "1086 gp120 (Month 30)")
    _, _, cd4_m305_tv1 = comb(25, "TV1 gp120")
    cd4_m36_1086_n, cd4_m36_1086_d, cd4_m36_1086_pct = comb(39, "1086 gp120 (Month 36)")

    # 5. Aggregate NCT02404311 Part B non-serious adverse events
    nct_ae_participants = sum(int(r["num_affected"]) for r in ae_rows if r["record_type"] == "summary")
    nct_ae_vacc = sum(
        int(r["num_affected"]) for r in ae_rows if r["record_type"] == "summary" and r["arm"] in ("T1a", "T1b")
    )
    nct_ae_events = sum(int(r["num_events"]) for r in ae_rows if r["record_type"] == "event_item")
    nct_ae_barnard = float(barnard_exact([[nct_ae_vacc, 63 - nct_ae_vacc], [1, 6]], alternative="two-sided").pvalue)

    result = {
        "declared_methods_run": {
            "ae_barnard_p": round(ae_paper_barnard, 6),
            "adcc_tv1_barnard_p": round(adcc_tv1_barnard, 6),
            "table2_rows_checked": t2_checked,
            "table2_max_pct_diff": t2_max_diff,
            "inline_safety_exact_matches": inline_exact,
            "erythema_4_of_63_exact_pct": erythema_exact_pct,
            "gp120_m30_zm96_pct": round(gp120_m30_zm96, 2),
            "gp120_m30_1086_pct": round(gp120_m30_1086, 2),
            "gp120_m305_zm96_pct": round(gp120_m305_zm96, 2),
            "gp120_m36_zm96_pct": round(gp120_m36_zm96, 2),
            "cd4_m30_1086_pct": round(cd4_m30_1086, 2),
            "cd4_m305_tv1_pct": round(cd4_m305_tv1, 2),
            "cd4_m36_1086_num": cd4_m36_1086_n,
            "cd4_m36_1086_den": cd4_m36_1086_d,
            "cd4_m36_1086_exact_pct": round(cd4_m36_1086_pct, 4),
            "nct_partb_ae_participants": nct_ae_participants,
            "nct_partb_ae_events": nct_ae_events,
            "nct_partb_ae_barnard_p": round(nct_ae_barnard, 6),
        }
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
