# Audit Report: Higher Rates of Persistence and Adherence in Patients with Type 2 Diabetes Initiating Once-Weekly vs Daily Injectable Glucagon-Like Peptide-1 Receptor Agonists in US Clinical Practice (STAY Study)

- Work ID: `nutr-pmc8776963`
- Track: `nutrition-epi`
- DOI: `10.1007/s13300-021-01189-6`
- PMCID: `PMC8776963`
- Journal: Diabetes Therapy

## Target Work & Canonical Source Anchors

The target is a retrospective claims analysis of adults with type 2 diabetes who started once-weekly or daily injectable GLP-1 receptor agonists. The main analysis uses 1:1 propensity-score matched cohorts of 784 patients per arm, followed for 365 days. The canonical source is the PMC JATS full-text XML, `pmc_pmc8776963` (`jats_xml`, SHA-256 `771df173036f9e501f2e02ff2705bb102f56c22c3ed368c501534e14cff8b16f`). Precheck found two tables, five figures and one supplement reference. Only the printed text and the two JATS tables were used. No values were read off figure images, and the supplementary tables (S1, S2, S6) were not available in the cached source.

## Audited Claims & Verbatim Quotes

The audited claims are the matched-cohort counts that the Results section prints alongside percentages and significance statements, and the Table 1 women row. Each quote below was extracted with `desk.py quote`.

Persistence at 12 months (Results, Persistence in PS-Matched Cohorts): "once-weekly: 376/784 patients persistent [48%]; daily: 322/784 patients persistent [41%]".

Adherence at 6 months (Results, Adherence in PS-Matched Cohorts): "once-weekly: 427/784 patients adherent [54%]; daily: 343/784 patients adherent [44%]; p < 0.01".

Adherence at 12 months (Results, Adherence in PS-Matched Cohorts): "once-weekly: 361/784 patients adherent [46%]; daily: 263/784 patients adherent [34%]; p < 0.01".

Table 1 women row: "Women, n (%) 392 (50.0) 402 (51.3) 0.03", with the header "n = 784" for each arm.

The methods sentence that names the test for categorical variables reads: "Fisher's exact test was performed for categorical variables."

## Deterministic Forensic Verification

Rows run: four contingency rows (chk-1 to chk-4). Rows sealed: four, all with verdict REPRODUCED_CLEAN; `routine.py verify` returned ok true.

Printed values are the counts, the group sizes of 784 and the printed percentages. Derived values are the complementary counts (784 minus the printed count), the exact percentages, and the Fisher exact two-sided p values. Each derived count is bound to its printed operands in `proof.json`.

| Row | Count / n | Exact percent | Printed percent (bound) | Fisher two-sided p |
|---|---|---|---|---|
| chk-1, adherence 6 months, once-weekly | 427/784 | 54.464 | 54 ([53.5, 54.5)) | 2.7e-5 vs printed p < 0.01 |
| chk-1, adherence 6 months, daily | 343/784 | 43.750 | 44 ([43.5, 44.5)) | (same table) |
| chk-2, adherence 12 months, once-weekly | 361/784 | 46.046 | 46 ([45.5, 46.5)) | 5.4e-7 vs printed p < 0.01 |
| chk-2, adherence 12 months, daily | 263/784 | 33.546 | 34 ([33.5, 34.5)) | (same table) |
| chk-3, persistence 12 months, once-weekly | 376/784 | 47.959 | 48 ([47.5, 48.5)) | 0.0071 (not printed) |
| chk-3, persistence 12 months, daily | 322/784 | 41.071 | 41 ([40.5, 41.5)) | (same table) |
| chk-4, Table 1 women, once-weekly | 392/784 | 50.000 | 50.0 ([49.95, 50.05)) | 0.649 (not printed) |
| chk-4, Table 1 women, daily | 402/784 | 51.276 | 51.3 ([51.25, 51.35)) | (same table) |

All eight printed percentages reproduce within their rounding bounds. The two Fisher p values that the text prints as "p < 0.01" are far below the threshold. The chi-square values without continuity correction (2.2e-5 and 4.3e-7) lead to the same decisions. The persistence and Table 1 rows print no p value, so their p values are reported for context only.

Rows that miss or sit near a threshold: chk-1 once-weekly (54.464 sits 0.036 below the upper bound 54.5), chk-2 daily (33.546 sits 0.046 above the lower bound 33.5), and chk-4 daily (51.276 sits 0.026 above the lower bound 51.25). None of the eight rows misses its bound.

Table 1 SMD values were recomputed from the printed means and SDs. Age gives 0.020 (printed 0.02), weight gives -0.037 (printed -0.04), and the women row gives 0.026 (printed 0.03). The HbA1c SMD gives 0.061 from the rounded values, against a printed 0.05. The rounding range of the printed means and SDs spans 0.00 to 0.12, so 0.05 is not excluded. The SMD is not a kernel check and was not counted.

Sibling rows of the Table 1 claim-count block (metformin, DPP-4 inhibitors, SGLT-2 inhibitors, sulfonylureas) were tested for the same percentage reproduction. Each row reproduces with one common per-arm denominator: 1394 for the once-weekly arm and 1292 or 1293 for the daily arm. These rows count claims rather than patients, and the denominator is not printed, so they were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each printed percentage, the set of counts that reproduce it is computed from the 784 denominator. The printed 54% is produced by counts 420 to 427, so the printed count of 427 is the upper end of that set. The printed 44% is produced by 342 to 348 (printed 343), 46% by 357 to 364 (printed 361), 34% by 263 to 270 (printed 263), 48% by 373 to 380 (printed 376), and 41% by 318 to 325 (printed 322). The printed 50.0% pins the women count to exactly 392, and the printed 51.3% pins it to exactly 402.

Under the kernel tolerance, a row flags only when the derived and printed values differ by more than two half-units of the printed precision. At zero decimals that is more than 1.0 percentage point, and at one decimal it is more than 0.1 point. No row in this bundle exceeds that tolerance, and the largest difference between an exact and a printed percentage is 0.45 point (33.546 against 34).

## Falsification Checks & Alternative Explanations

The percentages were tested against the printed denominator of 784 only. No alternative denominator was needed to reproduce them. The adherence p values were also tested under the uncorrected chi-square test, which gives the same decision at the printed 0.01 threshold. The Cox hazard ratio (0.80, 95% CI 0.71 to 0.90) was checked for internal consistency. Its log-scale standard error from the CI is 0.0605, giving z of about -3.69 and p of about 0.0002, consistent with the printed p < 0.01. That test re-expresses the same CI, so it was not counted as a separate check.

The HbA1c difference at 6 months (-1.1% vs -0.9%, printed p < 0.05) was not counted. The means are printed only with 95% CIs, and the between-group test is not named for this comparison. The printed bounds allow a two-sided p from about 0.001 to 0.54.

Discrepancies seen but not counted:

1. The Key Points state that HbA1c reductions were greater with once-weekly treatment at both 6 and 12 months. The Results report the 12-month difference (-0.9% vs -0.7%) as not statistically significant. The magnitudes match the printed values; the wording differs from the test result.
2. The Results write "p = not significant" for the 12-month HbA1c comparison, which is a wording inconsistency rather than a numeric one.
3. The printed women SMD (0.03) is reported as a positive value, while the once-weekly minus daily difference is negative. This is a sign convention and was not counted.
4. The HbA1c SMD of 0.05 is within rounding bounds of the printed means and SDs, as stated above.

No check was run on the Table 1 medication rows as a partition, because they count claims. Reproduction of their percentages does not establish that the underlying claim counts are complete.

## Limitations & Scope of Verdict

The verdict covers only the four contingency rows listed above and the test named in the methods. It does not cover the Cox model, the Kaplan-Meier medians, the propensity-score model, the HbA1c and weight outcomes, or the IPTW secondary analysis. The supplementary tables and the MarketScan source data were not available to this audit. Figure images were not read. The statement REPRODUCED_CLEAN means that the printed counts, percentages and named tests are internally consistent with one another; it does not establish that the underlying claims data are complete or correct.
