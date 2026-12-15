# Audit Report: Prehospital transdermal glyceryl trinitrate in patients with ultra-acute presumed stroke (RIGHT-2): an ambulance-based, randomised, sham-controlled, blinded, phase 3 trial

- Work ID: `clin-pmc6497986`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)30194-1`
- PMCID: `PMC6497986`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the RIGHT-2 ambulance-based phase 3 randomised trial of transdermal glyceryl trinitrate (GTN) versus sham dressing in 1149 patients with ultra-acute presumed stroke, published in The Lancet in 2019 (DOI `10.1016/s0140-6736(19)30194-1`). The canonical source anchor is the JATS full-text XML (`pmc_pmc6497986`) with its SHA-256 hash recorded in `source_snapshot.json`.

The trial was prospectively registered with ISRCTN (`ISRCTN26986053`, registered March 5, 2015, before recruitment from Oct 22, 2015 to May 23, 2018) with the 7-level modified Rankin Scale (mRS) at 90 days as primary outcome. The JATS file contains two tables (Table 1 and Table 2) and three figures; figure images were not digitized.

## Audited Claims & Verbatim Quotes

Six claims were extracted from Table 1 and Table 2:

1. Cohort 2 baseline sex counts (`tbl1`): `Sex Men 234 (54%) 220 (53%) 294 (52%) 300 (52%) Women 200 (46%) 198 (47%) 274 (48%) 281 (48%)`.
2. Cohort 1 baseline consent counts (`tbl1`): `Number of patients 434 418 568 581 Consent Participant 220 (51%) 206 (49%) ... Relative, carer, or friend 169 (39%) 172 (41%) ... Paramedic 45 (10%) 40 (10%)`.
3. Cohort 2 baseline continuous variables (`tbl1`): age `72·3 (14·6)` vs `72·7 (14·6)`, systolic BP `161·5 (24·7)` vs `162·8 (25·5)`, diastolic BP `91·5 (18·5)` vs `91·6 (17·2)`, and heart rate `81·7 (18·0)` vs `82·6 (19·2)`.
4. Cohort 1 Day 90 mRS primary outcome (`tbl2`): `1·25 (0·97 to 1·60) 0·083`.
5. Cohort 2 Day 90 mRS primary outcome (`tbl2`): `1·04 (0·84 to 1·29) 0·69`.
6. Cohort 2 Day 4 hypotension (`tbl2`): `2·49 (1·11 to 5·57) 0·026`.

## Deterministic Forensic Verification

All six deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-t1-c2-sex` (contingency): Cohort 2 sex counts sum to `294 + 274 = 568` and `300 + 281 = 581` (`1149` total), and all four percentages (`52%`, `48%`, `52%`, `48%`) match exact rounding (`51.76%`, `48.24%`, `51.64%`, `48.36%`).
2. `chk-t1-c1-consent` (contingency): Cohort 1 consent counts (`220+169+45=434`; `206+172+40=418`) sum to `852`, and all six percentages (`51%`, `39%`, `10%`, `49%`, `41%`, `10%`) match exact rounding.
3. `chk-t1-c2-baseline-carlisle` (baseline_carlisle): Across age, systolic BP, diastolic BP, and heart rate for `n=568` vs `n=581`, the correlation-adjusted Stouffer Z is `-0.403` (`p=0.687`), consistent with random allocation.
4. `chk-t2-c1-mrs` (table_ratio_and_subgroup): The geometric midpoint of `[0.97, 1.60]` is `1.2458` (rounds to `1.25`), and the implied Wald p (`0.085`) matches the printed `p=0.083`.
5. `chk-t2-c2-mrs` (table_ratio_and_subgroup): The geometric midpoint of `[0.84, 1.29]` is `1.0410` (rounds to `1.04`), matching `p=0.69`.
6. `chk-t2-c2-hypotension` (table_ratio_and_subgroup): The geometric midpoint of `[1.11, 5.57]` is `2.4865` (rounds to `2.49`), and the implied Wald p (`0.027`) matches `p=0.026`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 25 ratio-and-CI tuples across Table 2 and the Results text were tested offline for log-scale midpoint symmetry and CI/p-value decision consistency, and all 25 fell within rounding tolerance of their geometric midpoints. In Table 2, each row lists a variable sample size (`Number of patients` column, such as `n=828` in Cohort 1 and `n=1102` in Cohort 2 for Day 90 mRS) because of outcome-specific availability; checking `mRS > 2` against the Abstract sample sizes (`286/420 = 68.1%`, `282/408 = 69.1%` in Cohort 1; `358/544 = 65.8%`, `373/558 = 66.8%` in Cohort 2) confirms the printed percentages use those row-specific denominators rather than the full baseline counts (`434/418` and `568/581`).

## Falsification Checks & Alternative Explanations

In the Results text, cardiovascular serious adverse events are printed as `29% [5%] vs 16 [3%]` where `29/568 = 5.1%`; the `%` after `29` is a minor typographical artifact next to `[5%]` and does not affect any table or test. In Table 2, footnote `‡` appears next to `Home time, days‡`, which is an editorial marker reuse of the neurological-deterioration footnote. Neither typographical note alters any quantitative result.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited Table 1 baseline counts and Carlisle balance, Table 2 primary and safety odds ratios, and ratio-CI consistency across the JATS text. Subgroup plots in Figures 2 and 3 and appendix tables were not digitized or audited. The precheck reference lookup returned HTTP 429, so bibliography DOIs were not checked externally.
