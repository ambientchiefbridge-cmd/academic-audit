# Audit Report: Use of anastrozole for breast cancer prevention (IBIS-II): long-term results of a randomised controlled trial

- Work ID: `clin-pmc6961114`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)32955-1`
- PMCID: `PMC6961114`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the long-term follow-up report of the International Breast Cancer Intervention Study II (IBIS-II) published in The Lancet (DOI 10.1016/s0140-6736(19)32955-1, PMCID PMC6961114). The study is a randomised, double-blind, placebo-controlled trial comparing oral anastrozole (1 mg daily for 5 years, n=1920) against matching placebo (n=1944) in 3864 postmenopausal women at elevated risk of breast cancer, registered as ISRCTN31488319. The canonical source anchored by SHA-256 in `source_snapshot.json` is the NCBI PMC JATS XML full text (`pmc_pmc6961114`). No figure image or supplementary appendix file was parsed for numeric extraction.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim text and table excerpts in the JATS XML. First, the Abstract states for ductal carcinoma in situ (DCIS): "especially in participants known to be oestrogen receptor-positive (0·22, 0·78–0·65, p<0·0001)." By contrast, the Results section reports: "in particular for lesions known to be oestrogen-positive (0·22, 0·07–0·65, p=0·0062; figure 2)." Second, Table 2 reports total non-breast cancers under column headers `Anastrozole N=1920, n (%)` and `Placebo, N=1944, n (%)` as `Total 147 (7·1%) 200 (9·8%) 0·72 (0·57–0·91)`, while the Skin sub-row reads `Skin 52 (2·7%) 85 (4·4%) 0·61 (0·42–0·88)`. Third, Table 1 reports the primary endpoint overall as `Overall 85 vs 165 0·51 (0·39–0·66) <0·0001`. Fourth, Table 4 reports all-cause mortality as `All 69 (3·6%) 70 (3·6%) 0·96 (0·69–1·34)`.

## Deterministic Forensic Verification

1. `chk-abstract-dcis-erpos-hr` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): **RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY**. The Abstract interval `0·78–0·65` has `ci_low` (0.78) exceeding `ci_high` (0.65) and excludes the printed hazard ratio `0·22`. The Results section prints `0·22, 0·07–0·65, p=0·0062` for the identical endpoint, showing that the Abstract contains both an inverted lower CI bound (`0.78` rather than `0.07`) and a discrepant p-value (`p<0.0001` versus `p=0.0062`).
2. `chk-t2-nonbreast-total-pct` (`contingency`): **CONTINGENCY_MARGIN_IMPOSSIBILITY**. Dividing the Table 2 total non-breast cancer counts by the column-header sample sizes yields `147/1920 = 7.66%` (`7.7%`) and `200/1944 = 10.29%` (`10.3%`), rather than the printed `7.1%` and `9.8%`. Every organ-specific sub-row in Table 2 uses `1920` and `1944` as denominators, and the crude odds ratio `(147/1773)/(200/1744) = 0.723` matches the printed `0·72` (chi-squared uncorrected `p = 0.0042`).
3. `chk-t1-overall-breast-cancer-hr` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. The primary endpoint HR `0.51 (0.39–0.66)` gives a geometric midpoint of `0.5073` and implied Wald `p < 0.0001`, matching Table 1.
4. `chk-t2-skin-cancer-contingency` (`contingency`): **REPRODUCED_CLEAN**. Skin cancer counts `52/1920 (2.71%)` and `85/1944 (4.37%)` match the printed `2.7%` and `4.4%`.
5. `chk-t4-all-deaths-hr` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. All-cause death HR `0.96 (0.69–1.34)` gives a geometric midpoint of `0.9616`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Abstract ER-positive DCIS interval, replacing the printed `0·78` lower bound with the Results value `0·07` yields a geometric midpoint `sqrt(0.07 * 0.65) = 0.2133`, consistent with the printed HR `0.22` at two decimals, and an implied Wald `z = -2.663` (`p = 0.0077`), consistent in order of magnitude with the Results `p = 0.0062` rather than `p < 0.0001`. For Table 2, `7.1%` of `1920` corresponds to `136` women (`136/1920 = 7.08%`) and `9.8%` of `1944` corresponds to `191` women (`191/1944 = 9.83%`); if `147` and `200` count total non-breast cancer events while `7.1%` and `9.8%` count unique participants with at least one event, that distinction is undocumented in Table 2 and conflicts with the Results wording ("147 vs 200 cases").

## Falsification Checks & Alternative Explanations

We searched the Results text and Table 2 footnotes for alternative denominators (such as the `3704` women remaining at risk after 5 years: `1866` anastrozole, `1838` placebo), which give even larger percentages (`147/1866 = 7.88%`, `200/1838 = 10.88%`). Table 2 contains no footnote explaining participant-level versus event-level percentages. Two additional minor text discrepancies were observed in the Results prose but not counted as kernel failures: (a) baseline prior hormone replacement therapy use is reported as `1893 women (47·0%)`, whereas `1893/3864 = 48.99%`; and (b) breast cancer deaths are written in Results text as `three anastrozole vs two placebo`, reversing Table 4 and the Abstract (`2 [0·1%]` anastrozole vs `3 [0·2%]` placebo).

## Limitations & Scope of Verdict

This audit is restricted to the JATS XML main text and Tables 1–4; the online appendix and ISRCTN31488319 registry record were not ingested into the canonical snapshot. The confirmed findings represent localized Abstract and Table 2 reporting errors that do not alter the trial's primary breast cancer prevention finding (`HR 0.51, 95% CI 0.39–0.66, p<0.0001`) or overall mortality and safety conclusions.
