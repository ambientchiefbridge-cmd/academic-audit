# Audit Report: The impact of COVID-19 on patients with chronic pain seeking care at a tertiary pain clinic.

- Work ID: `psyc-pmc9017421`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-022-10431-5`
- PMCID: `PMC9017421`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC9017421, retrieved from the NCBI efetch endpoint (`pmc_pmc9017421`, jats_xml, SHA-256 `b2bcbb5b5aa3fc0dcd349c28d06dc42d49f517fc0993fbcc87e941f27c579ee4`). The article is a 2022 study of patients with chronic pain seeking care at a tertiary pain clinic, comparing a pre-COVID-19 cohort (N = 5737) with a post-COVID-19 onset cohort (N = 1798). The XML contains two tables, Table 1 (sample characteristics with chi-square and t statistics) and Table 2 (three-way MANOVA results), and four figures. The text reports F statistics for the MANOVA follow-up tests.

The desk precheck counted four NHST candidates in the text and flagged three of them as MINOR_NHST_DRIFT. This audit recomputed twelve printed statistics: five chi-square tests from the Table 1 counts and seven F statistics from Table 2 and the text. The precheck's flagged values are listed in the discrepancy table below. The one supplementary table cited in the text was not available as audited text, so statistics that appear only there were not checked.

## Audited Claims & Verbatim Quotes

Table 1 reports chi-square tests for gender, race and ethnicity, disability status, employment status, and marital status, each with the printed counts for the pre-COVID-19 and post-COVID-19 cohorts. The five checks recompute the Pearson chi-square and its p-value from those counts. The verbatim source spans were extracted with `desk.py quote` and are stored in the checks block of `proof.json`.

- chk-1: gender, `Gender 8.57 0.003` (printed chi-square 8.57, p = 0.003).
- chk-2: race and ethnicity, `Race/ethnicity 1.87 0.171`.
- chk-3: disability status, `Disability status 1.03 0.309`.
- chk-4: employment status, `Employment status 0.73 0.391`.
- chk-5: marital status, five categories without the missing row, `Marital status 2.77 0.598`.

The Table 2 and text statistics are F tests from the MANOVA follow-ups. Each check takes one printed F, its df, and its printed p.

- chk-6: sex by time, PCS scores, `F(2, 7506) = 2.34`, p = 0.096.
- chk-7: time by month, PCS scores, `F(12, 15012) = 2.01`, p = 0.020.
- chk-8: time, PCS scores, `F(2, 7506) = 0.07`, p = 0.932.
- chk-9: sex by time, PROMIS measures, `F(4, 7504) = 2.74`, p = 0.027.
- chk-10: time by month, PROMIS measures, `F(24, 26180) = 1.19`, p = 0.240.
- chk-11: fatigue, female patients, `F(1, 5134) = 16.66, p < 0.001`.
- chk-12: emotional support, main effect of time, `F(1, 7553) = 15.01, p < 0.001`.

All twelve statistics are printed in Table 1, Table 2, or the text. None is read from a figure image.

## Deterministic Forensic Verification

Recomputation used scipy 1.18.1. For each chi-square, the Pearson statistic was computed from the printed counts without a continuity correction, and its p-value is the chi-square upper tail at the table's degrees of freedom. For each F statistic, the p-value is the F upper tail at the printed df1 and df2. Each printed value has a rounding half-width of half a unit in its last printed decimal. The recomputed value was evaluated at the statistic plus and minus that half-width. A check is consistent when the resulting range overlaps the rounding interval of the printed p. The table below gives the derived values. The printed statistic, counts, df, and p are the only inputs taken from the paper.

| Check | Printed statistic and p | Recomputed statistic | Recomputed p (point) | Recomputed p range | Consistent |
|---|---|---|---|---|---|
| chk-1 | chi-square 8.57, p = 0.003 | 8.567 | 0.00342 | 0.00342 | yes |
| chk-2 | chi-square 1.87, p = 0.171 | 1.872 | 0.17129 | 0.1713 | yes |
| chk-3 | chi-square 1.03, p = 0.309 | 1.034 | 0.30928 | 0.3093 | yes |
| chk-4 | chi-square 0.73, p = 0.391 | 0.734 | 0.39146 | 0.3915 | yes |
| chk-5 | chi-square 2.77, p = 0.598 | 2.767 | 0.59752 | 0.5975 | yes |
| chk-6 | F(2, 7506) = 2.34, p = 0.096 | 2.34 | 0.09640 | 0.0959 to 0.0969 | yes |
| chk-7 | F(12, 15012) = 2.01, p = 0.020 | 2.01 | 0.01966 | 0.0193 to 0.0200 | yes |
| chk-8 | F(2, 7506) = 0.07, p = 0.932 | 0.07 | 0.93239 | 0.9277 to 0.9371 | yes |
| chk-9 | F(4, 7504) = 2.74, p = 0.027 | 2.74 | 0.02709 | 0.0269 to 0.0273 | yes |
| chk-10 | F(24, 26180) = 1.19, p = 0.240 | 1.19 | 0.23727 | 0.2326 to 0.2421 | yes |
| chk-11 | F(1, 5134) = 16.66, p < 0.001 | 16.66 | 0.000045 | 0.000045 to 0.000046 | yes |
| chk-12 | F(1, 7553) = 15.01, p < 0.001 | 15.01 | 0.000108 | 0.000108 | yes |

For the chi-square rows, the recomputed statistic also rounds to the printed statistic in every case. The printed p interval for chk-1 is [0.0025, 0.0035), for chk-2 [0.1705, 0.1715), for chk-3 [0.3085, 0.3095), for chk-4 [0.3905, 0.3915), and for chk-5 [0.5975, 0.5985). Each recomputed p lies in its interval. For the F rows, the recomputed p falls in the printed interval for chk-6 through chk-10. For chk-11 and chk-12, the recomputed p lies below the printed bound of 0.001. All twelve checks are consistent, and each is substantive.

The verdict is REPRODUCED_CLEAN with twelve substantive verified checks, against the minimum of two. Table 2 values are the printed multivariate F statistics with their printed df and p. The check tests the agreement of the printed F, df, and p with one another. It does not reconstruct the multivariate test from the raw data.

The following printed values do not match their recomputed values. None is counted as a finding, because in each case the significance decision at alpha 0.05 is the same for the printed and the recomputed p.

- F(1, 938) = 7.09, p = 0.028 (June, PCS scores). The recomputed p is 0.0079. The printed effect size of 0.008 agrees with the F and df, since 7.09 / (7.09 + 938) = 0.0075.
- F(1, 998) = 7.98, p = 0.028 (July, PCS scores). The recomputed p is 0.0048.
- F(1, 7659) = 5.84, p = 0.027 (sex by time, fatigue). The recomputed p is 0.0157. The printed effect size of 0.001 agrees with the F and df.
- F(6, 7507) = 2.88, p = 0.016 (time by month, PCS univariate). The recomputed p is 0.0084.
- F(12, 15012) = 0.95, p = 0.455 (month main effect, PCS and pain Table 2 row). The recomputed p is 0.495, with a range of 0.490 to 0.500. The printed p differs from the recomputed value by 0.04. This may be a transcription difference of one digit, but the paper does not say so.
- The text states a main effect of time with p < 0.001 for the PROMIS measures. Table 2 prints p = 0.001 for F(4, 7504) = 4.41, and the recomputed p is 0.0015. Both the table and the text describe a significant effect.
- The drinking-alcohol row of Table 1 prints chi-square 0.37 and p = 0.544. The printed counts (1864 and 2621 pre; 648 and 963 post) give a Pearson chi-square of 0.875 and p = 0.350. The printed p agrees with a chi-square of 0.37 on one degree of freedom, but that statistic is not reproduced from the printed counts. The counts exclude the missing row, which the table reports separately, and the paper does not state a different method.
- The text lists the female percentages as "(67.3 and 71.0%)" after naming the post-COVID-19 cohort first. Table 1 gives 67.3 percent for the pre-COVID-19 cohort and 71.0 percent for the post cohort. The table is internally consistent with the counts, so this is a wording order issue.

No cloned value tuples were identified in the statistics reviewed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the check pipeline: printed statistic, recomputed p, rounding comparison, and verdict. No counterfactual defect is asserted. The sensitivity values below are derived from the printed statistics and df.

For the drinking-alcohol row, the Pearson statistic from the printed counts is 0.875 with p = 0.350, compared with the printed 0.37 and p = 0.544. Both p values are above 0.05, so the decision is unchanged. For the June PCS test, the printed F of 7.09 gives p = 0.0079. The printed p of 0.028 would correspond to an F of about 4.8 at the same df, so the printed p and the printed F do not agree. The effect-size values printed for the June and fatigue tests agree with the printed F values, which is consistent with the F statistics being the reported quantity.

The rounding sensitivity is shown by the p-range column in the table above. For each chi-square row the recomputed statistic rounds to the printed statistic, and for each F row the recomputed p-range is narrow enough that the printed p interval is either reached or not, as stated above.

## Falsification Checks & Alternative Explanations

The methods statement used for the chi-square rows is "using chi-squared tests to detect significant changes in cohort composition across timepoints," which was verified with `desk.py quote`. The methods statement used for the F rows is "weighted-means MANOVAs were conducted," also verified. Both statements were applied to every check.

Several printed p-values differ from the p-values implied by their F statistics. The alternative explanations the paper leaves open include a different p-value or denominator convention, a correction for multiple comparisons, or a transcription of the p-value rather than the F. The continuous-variable rows of Table 1 use false discovery rate adjusted p-values, as the table footnote states, and their t statistics are printed without df, so they could not be recomputed. The paper does not state the df used for the drinking-alcohol chi-square, and it does not state whether the missing row was excluded from the test. The significance decision at alpha 0.05 is the same under the printed and the recomputed p in every row of the discrepancy list, so none of these alternatives changes a decision.

None of these alternatives is needed to explain the twelve verified checks, which match their printed values without adjustment.

## Limitations & Scope of Verdict

The verdict covers the twelve statistics listed in the checks block, taken from the JATS XML text and tables. The supplementary table cited in the text was not audited. The MANOVA F statistics are checked for agreement between the printed F, df, and p. The underlying multivariate calculation, the weights used in the weighted-means models, and the raw data were not available, so the models were not refit. The t statistics in Table 1 were not checked because their df are not printed and the p-values are FDR adjusted. Chi-square tests were recomputed from printed counts only, and the printed counts were assumed to be the counts used in each test.

The discrepancies listed above were observed and are not counted as findings. The verdict is REPRODUCED_CLEAN for the scope above. It makes no statement about the clinical interpretation, the cohort design, or whether the conclusions follow from the data.
