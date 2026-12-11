# Audit Report: Self-reported symptoms of arm lymphedema and health-related quality of life among female breast cancer survivors.

- Work ID: `psyc-pmc8139966`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-021-89055-0`
- PMCID: `PMC8139966`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

- `pmc_pmc8139966` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8139966&retmode=xml` (SHA-256: `ee00ead4898fa9a31aed6ef0deb6d3e9c3df047e1abf217996fe7f77e231683f`)

The target is a cross-sectional analysis within the Health, Eating, Activity and Lifestyle (HEAL) Study, a multi-center prospective cohort of female breast cancer survivors. The analytic cohort is 499 women aged 35 to 64 years at diagnosis, assessed on average 40 months after diagnosis. Table 1 partitions the cohort into three groups: 362 women with no lymphedema, 40 women who were lymphedema symptom-free at assessment, and 97 women with one or more lymphedema symptoms. The three counts sum to the printed total of 499. The abstract reports 137 women with self-reported lymphedema, of whom 98 had current lymphedema. The published record lists a received date of 2021-01-13 and a published date of 2021-05-21, both printed in the cached editorial metadata. The only canonical source is the PMC JATS XML above. The supplementary PDF was listed by the precheck but was not examined.

## Audited Claims & Verbatim Quotes

The paper reports Pearson chi-square tests comparing participant characteristics across the three groups. The statistical methods sentence reads: "We used Pearson chi-square tests to compare participants’ characteristics across the three groups: 362 women who reported no lymphedema, 39 who had lymphedema in the past and were lymphedema symptom-free at the time of assessment and 98 who reported current lymphedema."

Four printed Table 1 p-values were audited. The surgery type row reads "Total or modified radical mastectomy 179 (36) 119 (66) 11 (6) 49 (27) 0.003 c", with the footnote stating that P-values are based on a Chi-square test without missing values. The race/ethnicity row reads "American Indian, Asian Pacific, other 18 (4) 16 (89) 1 (6) 1 (6) 0.0002 c". The lymph node row reads "≥ 20 81 (16) 54 (67) 9 (11) 18 (22) 0.0002". The chemotherapy row reads "Yes 239 (48) 159 (67) 19 (8) 61 (26) 0.004". Each locator was produced by `desk.py quote` and is recorded in proof.json.

## Deterministic Forensic Verification

Four contingency checks were run on the printed Table 1 counts. Printed values are the cell counts, row totals, column totals, N = 499, and the printed p-values. Derived values are the Pearson chi-square statistics, degrees of freedom, p-values, and rounding bands, all computed in Python with scipy. Missing-data rows were excluded for each variable, as the footnote states.

- Surgery type (2 by 3): chi-square 11.676 on 2 df, p = 0.00291, which rounds to the printed 0.003.
- Race/ethnicity (4 by 3): chi-square 26.116 on 6 df, p = 0.000212, which rounds to the printed 0.0002.
- Number of excised lymph nodes (3 by 3): chi-square 21.764 on 4 df, p = 0.000223, which rounds to the printed 0.0002.
- Chemotherapy (2 by 3): chi-square 11.027 on 2 df, p = 0.00403, which rounds to the printed 0.004.

Row and column totals for all four tables reconcile to 499, with column totals of 362, 40 and 97. Across Table 1, every printed all-women percentage reproduces at integer rounding. Of 143 printed within-group percentages, 142 reproduce; one does not (income above 50,000 dollars, no-lymphedema column, printed 72 where 153 of 214 is 71.5 percent, which rounds to 71). Table 2 to Table 4 were not recomputed as regression tests because residual degrees of freedom and the covariate coding are not printed. Figure values were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is direct. The printed counts determine the Pearson statistic, and the printed p-value fixes a band of statistics. A printed p of 0.003 covers p from 0.0025 up to 0.0035, which is chi-square from 11.310 to 11.983 on 2 df. The derived statistic of 11.676 falls inside that band. The race band (p from 0.00015 to 0.00025) corresponds to chi-square from 25.730 to 26.918 on 6 df, and the derived 26.116 falls inside it. The lymph node band corresponds to chi-square from 21.517 to 22.632 on 4 df, and the derived 21.764 falls inside it. The chemotherapy band (p from 0.0035 to 0.0045) corresponds to chi-square from 10.807 to 11.310 on 2 df, and the derived 11.027 falls inside it. Because the counts are integers, no input rounding enters the calculation.

Sensitivity is greatest for the race/ethnicity table, where three of twelve expected cell counts fall below 5 (minimum 1.44). The Pearson p-value is asymptotic, so its agreement with the printed value is a statement about the stated method, not a claim that the approximation is accurate for that table. No exact-test value was computed.

## Falsification Checks & Alternative Explanations

The methods sentence names the Pearson test, and the recomputed statistics match that test at the printed precision, which is the most direct explanation for the agreement. A different test that happens to land on the same rounded p was not ruled out by a separate calculation.

Internal inconsistencies were observed and not counted. First, the methods sentence gives 39 women who were symptom-free and had lymphedema in the past, while Table 1 prints 40 and its footnote explains that one woman reporting no symptoms was added to that group. With 39, the group total would be 498 rather than the printed 499. The paper does not say whether the methods sentence reflects an earlier count. Second, the methods sentence states that PCS, MCS and perceived stress were compared using standard analysis of variance, while the Table 3 footnote states that the means are from a covariate-adjusted analysis of covariance. Under a raw-mean reading, 5 of the 18 printed Table 3 group means for perceived stress (four-item integer sums of 0 to 16) would be arithmetically infeasible at their printed group sizes. Because the footnote describes those means as covariate-adjusted, the GRIM test was not applied and these values are not counted as findings.

A third discrepancy concerns the Results text, which prints 137 women as 28 percent of the cohort. The computed share is 137 divided by 499, or 27.45 percent, which rounds to 27. This was observed and not counted.

## Limitations & Scope of Verdict

The verdict covers four Pearson chi-square p-values in Table 1 and the reconciliation of their margins. It does not establish that the ANCOVA estimates in Table 2, Table 3 or Table 4 reproduce, because residual degrees of freedom and the exact covariate coding are not printed. It does not address the Scheffé post-hoc comparisons, the sexual-functioning analysis, the trend tests, or Supplementary Table S1, which was not examined. The race/ethnicity table has sparse expected counts, which limits how much the asymptotic p-value can be relied on for that table. The cohort is cross-sectional and the verdict does not speak to causal interpretation of the symptom associations. All numbers in this report are printed in the paper, derived from printed counts, or the discrepancy values noted above. No values were read from figure images.
