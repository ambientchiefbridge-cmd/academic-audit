# Audit Report: Effects of nurse-to-patient ratio legislation on nurse staffing and patient mortality, readmissions, and length of stay: a prospective study in a panel of hospitals.

- Work ID: `appl-pmc8408834`
- Track: `applied-econ`
- DOI: `10.1016/s0140-6736(21)00768-6`
- PMCID: `PMC8408834`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

This audit evaluates the 2021 prospective panel evaluation of Queensland's minimum nurse-to-patient ratio legislation by McHugh and colleagues in The Lancet (DOI 10.1016/s0140-6736(21)00768-6, PMCID PMC8408834). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8408834`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study compares 27 intervention hospitals and 28 comparison hospitals across baseline (2016) and post-implementation (2018) periods using Queensland hospital admitted-patient administrative records linked with death registries (489 155 patients in the 30-day mortality dataset) and nurse surveys (17 010 responses across both waves).

## Audited Claims & Verbatim Quotes

Six deterministic checks anchor directly to verbatim quotes in `proof.json`: (1) Table 1 patient counts across comparison and intervention hospitals at baseline and post-implementation; (2) Table 2 30-day mortality counts and rates; (3) Table 2 7-day readmission counts and rates; (4) the Table 3 interaction odds ratio for 30-day mortality ("0·84 (0·75–0·93) 0·0016"); (5) the Table 4 staffing-change odds ratio for 30-day mortality ("0·93 (0·86–0·99) 0·045"); and (6) the hospital-panel transition from 55 hospitals in Table 3 to 36 hospitals with reliable nurse staffing measures in Table 4 ("21 (78%) of 27 intervention hospitals and 15 (54%) of 28 comparison hospitals").

## Deterministic Forensic Verification

All six forensic checks passed with zero discrepancies:

1. `chk-t1-patient-totals` (contingency): Comparison counts (88 916 + 97 086 = 186 002) and intervention counts (142 986 + 160 167 = 303 153) match column totals (231 902 baseline; 257 253 post-implementation) and sum to 489 155.
2. `chk-t2-mortality-rates` (contingency): All six 30-day mortality percentages in Table 2 (1·07%, 1·12%, 1·10%, 1·60%, 1·51%, and 1·55%) match exact integer ratios to two decimal places.
3. `chk-t2-readmissions-rates` (contingency): All six 7-day readmission percentages in Table 2 (2·79%, 2·96%, 2·88%, 3·20%, 3·23%, and 3·21%) match exact integer ratios to two decimal places.
4. `chk-t3-mortality-interaction` (table_ratio_and_subgroup): All 12 ratios in Table 3 were inspected; the focal mortality interaction OR 0·84 (0·75–0·93) has geometric midpoint 0·835 and implied Wald p = 0·00149 against printed p = 0·0016.
5. `chk-t4-staffing-mortality` (table_ratio_and_subgroup): The Table 4 staffing-improvement OR 0·93 (0·86–0·99) has geometric midpoint 0·923 (overlapping the printed 2-decimal rounding interval 0·925–0·935 under bound rounding) and implied Wald p = 0·0433 against printed p = 0·045.
6. `chk-hospital-restriction-55-to-36` (economics_forensics): The reduction from 55 hospitals in Table 3 to 36 hospitals in Table 4 is explicitly disclosed in both Methods and Results and reconciles exactly (`21 + 15 = 36`; `21/27 = 77·8% -> 78%`; `15/28 = 53·6% -> 54%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Additional secondary checks on the full text and tables confirm internal arithmetic consistency across the paper. In Table 1, all 12 comorbidity rows sum identically across baseline and post-implementation to the printed totals, and every comorbidity percentage matches to one decimal place. In Table 2, total LOS episodes sum exactly (`117 809 + 126 236 = 244 045`; `176 396 + 193 318 = 369 714`), and staffing shifts (`4·84 - 4·37 = 0·47`; `6·13 - 5·96 = 0·17`) match the Results text. Nurse survey responses sum to the abstract count (`8732 + 8278 = 17 010`; response rates `8732/26 871 = 32·5% -> 32%` and `8278/30 658 = 27·0% -> 27%`). Cost-avoidance arithmetic also reproduces: `29 222` averted hospital days multiplied by `$2312` per day equals `$67 561 264` to the exact dollar, and `255` averted readmissions at `$2312` per day yield `$1 589 594` (implying an unrounded average LOS of `2·696` days, printed as `2·7` days).

## Falsification Checks & Alternative Explanations

In Table 1, Female plus Male counts in the comparison post-implementation column (`49 762 + 47 323 = 97 085`) are one below the total patient count (`97 086`). Rather than an error, the Table 1 footnote explicitly accounts for this: "Some values do not add up to the total; categorisations with fewer than ten individuals were suppressed to maintain confidentiality." Similarly, in Table 4, all nine regression ratios pass log-scale midpoint symmetry within rounding bounds and maintain consistent statistical significance between their 95% confidence intervals and printed p values.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the counts, percentages, odds-ratio and incidence-rate-ratio confidence intervals, hospital sample conservation, and cost-avoidance calculations reported in the JATS XML. Because patient-level Queensland Health administrative files and nurse survey microdata are restricted by ethics and data-use agreements, the multilevel regression models themselves were not re-estimated from raw records.
