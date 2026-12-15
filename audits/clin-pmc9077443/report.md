# Audit Report: Cabotegravir for the prevention of HIV-1 in women: results from HPTN 084, a phase 3, randomised clinical trial

- Work ID: `clin-pmc9077443`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)00538-4`
- PMCID: `PMC9077443`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the primary report of HPTN 084, a phase 3 double-blind randomized controlled trial of long-acting injectable cabotegravir versus daily oral TDF-FTC in 3224 women across seven countries in sub-Saharan Africa, published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)00538-4`, PMCID `PMC9077443`, cited 724 times in the catalog). Canonical source anchors are the JATS XML full text (`pmc_pmc9077443`, SHA-256 `593a5176a44590d602409118fc8bc8496b2802d2f733caec5428649f8de806ce`) and the ClinicalTrials.gov record `NCT03164564` (`ctgov_nct03164564`, SHA-256 `72c74167c10e1ae95a760cec375e64d10d2c7422913e1a63e7e0d33ee50dace8`).

## Audited Claims & Verbatim Quotes

Five claims were anchored and verified: (1) Table 1 age `<25 years` counts `814 (50·4%)` and `816 (50·7%)`; (2) Table 1 five-level education counts across the `1614` cabotegravir and `1610` TDF-FTC participants; (3) Table 2 overall primary endpoint hazard ratio `0·12 (0·05–0·31)`; (4) Table 2 subgroup hazard ratio for participants aged `<25 years`, `0·17 (0·05–0·54)`; and (5) registration alignment with `NCT03164564`.

## Deterministic Forensic Verification

1. `chk-t1-age-lt25` (`contingency`): Counts of participants aged `<25 years` (`814` and `816`) versus `>=25 years` (`800` and `794`) sum to `1614` and `1610` (`3224` total). Exact percentages `50.434%` and `50.683%` round to `50.4%` and `50.7%`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-education` (`contingency`): All five education strata sum cleanly to `1614` in the cabotegravir arm (`20+251+1154+48+141 = 1614`) and `1610` in the TDF-FTC arm (`12+255+1182+41+120 = 1610`), and all ten one-decimal percentages match exact rounding. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-hr-overall` (`table_ratio_and_subgroup`): For the overall hazard ratio `0.12 (95% CI 0.05-0.31)`, the derived geometric midpoint is `0.1245`, and bound rounding (`0.045-0.055`, `0.305-0.315`) yields `[0.1173, 0.1316]`, overlapping `[0.115, 0.125]`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-hr-age-lt25` (`table_ratio_and_subgroup`): For the `<25 years` subgroup hazard ratio `0.17 (95% CI 0.05-0.54)`, the derived geometric midpoint is `0.1643`, with bound-rounding range `[0.1552, 0.1731]` overlapping `[0.165, 0.175]`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct03164564` (`registry_diff`): `NCT03164564` was first submitted on 2017-05-22, 169 days prior to the 2017-11-07 study start date (prospective registration). Its `ACTUAL` enrollment (`3224`) matches the ITT sample (`3224`, ratio `1.0`), and its primary outcomes (incident HIV infections and grade >=2 clinical and laboratory adverse events) match the paper. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All Table 1 categorical counts tested (`Country`, `Race`, `Marital status`, `Education`, `Gender identity`) conserve the `1614` and `1610` arm totals identically. Table 2 zero-infection subgroup estimates (e.g., contraceptive implant `0.06 [0.00-1.16]`, BMI >30 `0.05 [0.00-0.96]`) explicitly disclose the use of Firth's penalized likelihood in the Table 2 footnote, and the overall HR (`0.12`) uses a median unbiased estimator adjusted for site and group-sequential monitoring.

## Falsification Checks & Alternative Explanations

We checked Table 1 and Table 3 footnotes for missing-denominator disclosures and noted minor non-primary discrepancies without flagging a material defect: (a) Table 1 prints `Age, years` for the TDF-FTC arm as `25 (22–20)` rather than `25 (22–30)`, whereas the Results text correctly states `"median age of 25 years (IQR 22–30)"`; (b) Table 1 `Body-mass index >=30 kg/m2` in TDF-FTC prints `430 (26·8%)` (`430/1610 = 26.71%`, consistent with 5-6 missing BMI values not footnoted); (c) Table 3 `Vulvovaginal candidiasis` in cabotegravir prints `127 (7·8%)` (`127/1614 = 7.869%`, consistent with truncation rather than rounding); and (d) Results prose reports `558 [17·3%]` grade >=3 adverse events overall, whereas Table 3 prints `276` plus `280` (`556`). None of these alter the primary efficacy or safety conclusions.

## Limitations & Scope of Verdict

This audit verdict applies to the five checked Table 1, Table 2, and ClinicalTrials.gov items. Subsequent open-label follow-up studies in adolescents (`NCT04692077`, `NCT04824131`) cited in the Discussion and appendix pharmacokinetic analyses were outside the scope of this bundle.
