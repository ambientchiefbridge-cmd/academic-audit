# Audit Report: Burden of 375 diseases and injuries, risk-attributable burden of 88 risk factors, and healthy life expectancy in 204 countries and territories, including 660 subnational locations, 1990–2023: a systematic analysis for the Global Burden of Disease Study 2023

- Work ID: `nutr-pmc12535840`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01637-x`
- PMCID: `PMC12535840`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines Hay et al. (2025), the Global Burden of Disease Study 2023 (GBD 2023) global analysis of 375 diseases and injuries and 88 risk factors across 204 countries and territories published in The Lancet. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc12535840`, PMCID PMC12535840), recorded with its SHA-256 digest in `source_snapshot.json`.

GBD 2023 synthesises more than 310,000 data sources using DisMod-MR 2.1, DisMod-AT, MR-BRT, and comparative risk assessment models implemented in Python (3.10.4), Stata (13.1), and R (4.2.1). Counts are reported to three significant figures and rates per 100,000 person-years to one decimal place, with 95% uncertainty intervals (UIs) derived from the 2.5th and 97.5th percentiles of a 250-draw posterior distribution.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to exact verbatim passages in `PMC12535840_fullText.xml`. First, Results (`cesec120`) states that in 2023, males accounted for `1·47 billion (95% UI 1·37-1·59)` global all-cause DALYs and females for `1·33 billion (1·20-1·49)`, against `2·80 billion (2·57-3·08)` total DALYs. Second, Results (`cesec120`) states that 2023 all-cause DALYs comprised `990 million (95% UI 756-1280)` YLDs (`35·4%` of `2·80 billion`) and `1·81 billion (1·78-1·84)` YLLs (`64·6%`). Third and fourth, Table 1 (`tbl1`) reports 2023 global YLDs for low back pain (`70·4` million, `95% UI 49·7 to 95·1`) and depressive disorders (`56·0` million, `38·2 to 80·3`). Fifth, Table 2 (`tbl2`) reports 2023 global age-standardised summary exposure value (SEV) for metabolic risks (`20·3`, `95% UI 18·3 to 22·4`).

## Deterministic Forensic Verification

1. `chk-2023-daly-sex-conservation` (`supplement_conservation`): **REPRODUCED_CLEAN**. Expressed in integer millions, `1,470 + 1,330 = 2,800` million, matching `2.80` billion total DALYs exactly.
2. `chk-2023-daly-yld-yll-conservation` (`supplement_conservation`): **REPRODUCED_CLEAN**. Expressed in integer millions, `990 + 1,810 = 2,800` million, matching `2.80` billion total DALYs, and `990 / 2,800 = 35.36%` (`35.4%` printed) and `1,810 / 2,800 = 64.64%` (`64.6%` printed).
3. `chk-t1-low-back-pain-yld` (`regression_consistency`): **REPRODUCED_CLEAN**. The point estimate `70.4` lies cleanly inside `[49.7, 95.1]`, and the implied 2010-23 count change `(70.4 - 58.6) / 58.6 = 20.14%` matches the printed `20.1%`.
4. `chk-t1-depressive-yld` (`regression_consistency`): **REPRODUCED_CLEAN**. The point estimate `56.0` lies cleanly inside `[38.2, 80.3]`, and `(56.0 - 37.5) / 37.5 = 49.33%` matches the printed `49.5%` within 3-significant-figure rounding.
5. `chk-t2-metabolic-sev` (`regression_consistency`): **REPRODUCED_CLEAN**. The 2023 SEV point estimate `20.3` lies cleanly inside `[18.3, 22.4]`, and the implied 2010-23 annualised rate of change `((20.3 / 17.5)^(1/13) - 1) = 1.15%` matches the printed `1.1%`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the five counted checks, an automated scan across all 195 uncertainty intervals in Table 1, all 430 uncertainty intervals in Table 2, and 612 parenthetical/bracketed uncertainty intervals in Results text (1,237 intervals total) found zero bound inversions (`low > high`) and zero out-of-range point estimates. Across all non-NA rows in Table 1, computed 2010-23 percentage changes from the printed three-significant-figure counts and rates reproduced within rounding tolerance (`<=1.5` percentage points for counts, `<=0.5` percentage points for rates). In Table 2, 77 of 86 non-NA risk rows matched the geometric annualised rate of change formula `((SEV_t2 / SEV_t1)^(1/dt) - 1)` within `0.3` percentage points; the 9 rows exceeding `0.3` percentage points (such as occupational exposure to beryllium at `0.1` across 1990-2023) occur exclusively where printed SEVs are small values rounded to one decimal place (`0.1` to `0.7`).

## Falsification Checks & Alternative Explanations

Because GBD 2023 reports 250-draw posterior simulation uncertainty intervals (`95% UI`) rather than symmetric normal-approximation confidence intervals, asymmetric interval bounds around point estimates are expected by design and do not represent errors. For level 1 cause counts in 2023 (`1.80` billion NCDs + `681` million CMNN + `316` million injuries = `2,797` million vs `2,800` million total), the 3-million difference (`0.11%`) arises solely from rounding each level 1 count to three significant figures (`1.80` billion can span `1,795` to `1,805` million).

## Limitations & Scope of Verdict

This audit is limited to deterministic arithmetic conservation and interval checks across the JATS full-text XML (`PMC12535840_fullText.xml`). Underlying 250-draw posterior arrays and the three online appendices were not re-simulated. Within this scope, all five counted checks and full-table interval scans support the verdict `REPRODUCED_CLEAN`.
