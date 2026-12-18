# Audit Report: SWOG S1815: A Phase III Randomized Trial of Gemcitabine, Cisplatin, and Nab-Paclitaxel Versus Gemcitabine and Cisplatin in Newly Diagnosed, Advanced Biliary Tract Cancers

- Work ID: `clin-pmc11798714`
- Track: `clinical-trials`
- PMCID: `PMC11798714`
- Registry: `NCT03768414`

## Target Work & Canonical Source Anchors

- `pmc_pmc11798714` (`jats_xml`): full text of the open-access article, read from the cached JATS source. Seven tables (Tables 1, 2, 3 and Appendix Tables A1 to A4) and three figures are in the source. The trial randomized 452 participants at a 2:1 ratio, of whom 441 were eligible and analyzable. The registry record NCT03768414 lists overall survival as the primary outcome with 452 actual enrollment, which matches the article's primary outcome and randomized count.

## Audited Claims & Verbatim Quotes

The primary claim is that overall survival did not differ significantly between the gemcitabine, nab-paclitaxel and cisplatin arm (GAP) and the gemcitabine and cisplatin arm (GC). The article reports median overall survival of 14.0 months (95 percent CI, 12.4 to 16.1) and 13.6 months (95 percent CI, 9.7 to 16.6), with HR 0.91 (95 percent CI, 0.72 to 1.14) and P = .41. The article also reports an overall response rate of 31 percent versus 21 percent (Results, P = .03). The Table 3 row used in the discrepancy reads: "Maximum grade, any AE 68 (24) 206 (71) 49 (37) 81 (60)" under the header "AE GAP (n = 287), No. (%) GC (n = 134), No. (%)". The total adverse-event denominator is stated in the text: "A total of 421 of the 441 eligible participants (95%) were evaluable for AEs."

## Deterministic Forensic Verification

Rows run: all 34 count-percent pairs in Table 1, all 80 count-percent pairs in Table 3, all 16 in Table A1, the response-table totals, the OS and PFS hazard ratios, and the two-arm response p-values. Rows sealed: 4, all REPRODUCED_CLEAN. On review, the Table 3 cell originally sealed as a finding (chk-1) was removed under the never-finding rules and is listed below.

Sealed checks:
- chk-2, Table A1 GAP response categories (6, 55, 0, 30, 134, 38, 2, 25) sum to the printed 290, and each printed integer percentage reproduces on 290 (for example 134 of 290 = 46.21, printed 46).
- chk-3, Table A1 GC categories (1, 11, 0, 19, 67, 22, 3, 23) sum to the printed 146, and each percentage reproduces on 146 (for example 23 of 146 = 15.75, printed 16).
- chk-4, overall survival HR 0.91 (0.72 to 1.14), P = .41. The log-scale midpoint of the interval is 0.906 and the CI-implied two-sided p is 0.421; the range over the two-decimal rounding of the printed values contains .41.
- chk-5, progression-free survival HR 0.89 (0.71 to 1.12), P = .32. Midpoint 0.892; CI-implied p 0.316, which rounds to .32.

Discrepancies noted but not counted:
- Table 3, GAP maximum grade any AE, grade 3 and 4: 206 (71). 206 of the stated 287 is 71.78 percent, outside the [70.5, 71.5) band for the printed 71. 206 of 290, the GAP total in Table A1, is 71.03 percent, which reproduces 71. A mismatch that disappears under another plausible denominator is not a finding under the audit rules.
- Twelve grade-split percentages in Table 3 miss their half-unit band by less than 0.2 point (largest misses 0.13, for diarrhea GC grade 1 and 2, 34 of 134 = 25.37 printed 26, and platelet count decreased GC grade 1 and 2, 33 of 134 = 24.63 printed 24).
- The overall response P is printed as .03 in the Results and .04 in the Discussion. Uncorrected chi-square gives 0.026, Yates 0.035 and Fisher exact 0.032; the significance decision is the same under each.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The hazard-ratio checks recompute the Wald p implied by each printed interval and test whether the printed P lies within the range produced by the two-decimal rounding of the ratio and limits. The printed P values may come from a stratified log-rank test rather than the Cox Wald test; both printed values lie within the implied ranges, so the result does not depend on which test was used.

For the uncounted Table 3 cell, the denominator 287 gives 71.78 percent and 290 gives 71.03 percent; 289 would give 71.28 percent, also inside the printed band.

## Falsification Checks & Alternative Explanations

For the Table A1 conservation checks, the categories are printed as exhaustive and disjoint response classes, and the printed totals are 290 and 146 with 100 percent rows. For the hazard ratios, the Methods state stratified Cox regression; the check uses the printed interval and P only.

The Table 3 cell has a benign alternative the paper does not rule out (the 290 response-evaluable GAP denominator), and the small grade-split misses are under the 0.2-point threshold. No systematic truncation pattern was found.

## Limitations & Scope of Verdict

The verdict is limited to printed values in the JATS text and tables. Patient-level data, the Kaplan-Meier curves and the event counts behind the hazard ratios were not available, so the survival models were not refitted. No value was read off a figure image. The overall verdict is REPRODUCED_CLEAN on four sealed checks. The audit makes no statement about the authors' intentions.
