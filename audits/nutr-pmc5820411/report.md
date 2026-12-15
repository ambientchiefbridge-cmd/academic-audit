# Audit Report: Transparency about the outcomes of mental health services (IAPT approach): an analysis of public data

- Work ID: `nutr-pmc5820411`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32133-5`
- PMCID: `PMC5820411`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

The target paper is a 2018 analysis in The Lancet (DOI 10.1016/s0140-6736(17)32133-5) examining public NHS Digital and Public Health England data across 211 clinical commissioning groups (CCGs) in 2014-15 (468 881 treated patients) and 209 CCGs in 2015-16 (537 131 treated patients) in England's Improving Access to Psychological Therapies (IAPT) programme. The canonical anchor is the Europe PMC JATS full-text XML (`pmc_pmc5820411`), recorded with its SHA-256 hash in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Five deterministic checks examine unit odds ratios, Additive ORs (`exp(log[OR] * range)`), and change-score regression slopes across Tables 2, 3, and 4. In Table 4 (`tbl4`), the first row (`Patients with problem descriptor completeness (%)`, reliable recovery, single regression) prints unit OR `1·003 (1·002-1·004) <0·0001` followed by Additive OR `1·221 (1·349-1·491)`. The fifth row (`Mean number of days before entering treatment*`, reliable improvement, single regression) prints unit OR `1·004 (1·003-1·006) <0·0001` followed by Additive OR `1·703 (1·491-1·703)`. Verbatim quotes for Tables 2, 3, and 4 and the Methods Additive OR formula are stored in `proof.json`.

## Deterministic Forensic Verification

Two checks returned confirmed interval anomalies, and three returned `REPRODUCED_CLEAN`.

1. `chk-t4-descriptor-add-or-transposed` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`). In Table 4 row 1, the printed Additive OR `1.221` lies strictly below its own printed 95% CI `(1.349-1.491)`. Applying the Methods formula `exp(log[OR] * range)` to the unit OR `1.003 (1.002-1.004)` over the Table 1 2015-16 range of 100 percentage points (`0-100`) gives `1.003^100 = 1.349` for the point estimate, `1.002^100 = 1.221` for the lower CI bound, and `1.004^100 = 1.491` for the upper CI bound. The printed entry transposed the point estimate (`1.349`) and the lower CI bound (`1.221`); the adjacent reliable improvement column on the same row correctly prints `1.349 (1.221-1.491)`.
2. `chk-t4-days-add-or-upper-bound` (`table_ratio_and_subgroup` -> `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`). In Table 4 row 5 (reliable improvement, single regression), the printed Additive OR `1.703 (1.491-1.703)` repeats the point estimate `1.703` as the upper CI bound (asymmetry z = 1.96). Using the unit OR `1.004 (1.003-1.006)` and the Table 1 2015-16 waiting-time range of `139.30 - 5.90 = 133.40` days yields `1.003^133.40 = 1.491`, `1.004^133.40 = 1.703`, and `1.006^133.40 = 2.221`. Thus the upper bound `2.221` was misprinted as `1.703`.
3. `chk-t4-descriptor-unit-or` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`). Unit OR `1.003 (1.002-1.004)` has log-scale midpoint `1.0030` and agrees with `p < 0.0001`.
4. `chk-t2-course-unit-or` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`). In Table 2, unit OR `1.014 (1.012-1.017)` has log-scale midpoint `1.0145` and agrees with `p < 0.0001`.
5. `chk-t3-change-descriptor-nhst` (`nhst` -> `REPRODUCED_CLEAN`). In Table 3, `beta = 0.051 (SE 0.017)` yields `t = 3.00`, giving two-sided `t(208) p = 0.0030`, consistent within 3-decimal rounding of `beta` and `SE` with printed `p = 0.0027`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exhaustive checking across all 48 unit OR entries in Tables 2 and 4 shows that every unit OR lies inside its 95% CI and matches log-scale midpoint symmetry within three-decimal rounding. The apparent asymmetry in valid Additive ORs such as `1.221 (1.105-1.490)` in Table 2 row 1 arises because the authors exponentiated the three-decimal-rounded unit OR and bounds (`1.001^100 = 1.105`, `1.002^100 = 1.221`, `1.004^100 = 1.490`) rather than unrounded regression coefficients. Those rounded-input exponentiations are consistent with the stated Methods formula and were not flagged.

## Falsification Checks & Alternative Explanations

In Table 3 (`tbl3`), all 23 regression entries with printed `beta (SE)` values match their reported `p` values under `t(df ~ 205)` within rounding tolerance; one cell (`Missed appointments`, reliable improvement single regression) prints `-0.761` with `<0.0001` and omits its parenthetical SE in the XML table cell, which is a display omission rather than a mathematical conflict. For the two flagged Table 4 Additive OR entries, neither rounding nor reciprocal transformation (`1/OR`, used on negatively associated predictors) can place `1.221` inside `(1.349-1.491)` or reconcile `1.703` as both point estimate and upper bound when the underlying unit upper bound is `1.006 > 1.004`.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is confined to the two Table 4 Additive OR transcription errors (`1.221 [1.349-1.491]` and `1.703 [1.491-1.703]`). What still stands: all primary unit beta-regression ORs and 95% CIs in Tables 2 and 4, all year-to-year change-score linear regressions in Table 3, and the study's conclusions on service organisation predictors of IAPT outcomes remain intact. Public NHS Digital microdata and Cook's distance exclusion details in the external appendix were not part of this audit.
