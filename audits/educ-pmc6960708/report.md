# Audit Report: High-School Satisfaction Scale (H-Sat Scale): Evaluation of Contextual Satisfaction in Relation to High-School Students' Life Satisfaction

- Work ID: `educ-pmc6960708`
- Track: `education-policy`
- DOI: `10.3390/bs9120125`
- PMCID: `PMC6960708`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc6960708` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6960708&retmode=xml` (SHA-256: `97578ee7fb7046989a478698133f7cef4b8b7cf110fddd636d21ae5165ecb92d`)

The paper reports the development of a five-subscale high-school satisfaction scale. The pilot study used 364 students (printed). The main study used 792 Italian high-school students (printed, Section 4.1), and all checks below use N = 792 as the sample size. The scale has 20 items (printed, Section 3.3). Table 1 assigns four items to each of the five subscales (derived by counting the items grouped under each factor column), so each subscale score ranges over four 5-point items. The audit used the six printed tables and the printed statistics in the Results text. No raw data, no supplementary dataset, and no figure values were used.

## Audited Claims & Verbatim Quotes

The audited statements are the printed subscale means and standard deviations (Table 2), the one-way ANOVA results across the five class levels (Table 6), the correlations between the subscales and the My Life as a Student and Satisfaction With Life Scale measures (Tables 4 and 5), and the confirmatory factor analysis fit values in the Results text (Section 4.4). The locators are the verified source spans returned by the quote tool for the Table 2, Table 6, Table 4, and Results passages, and each check carries its own locator in `proof.json`.

## Deterministic Forensic Verification

Each value below is either printed in the paper (P), derived by the audit from printed values (D), or read from a figure image (F). No figure values were read, so no value is marked F.

GRIM granularity (`grim`, n = 792, items per score = 1, Table 2 means, P): all five means are arithmetically feasible for integer scale sums over 792 respondents. The integer sums that round to each printed mean (D) are 9714 to 9721 for CH (12.27), 8511 to 8517 for SE (10.75), 10625 to 10632 for RE (13.42), 8962 to 8969 for ST (11.32), and 10593 to 10600 for CA (13.38). Re-running the same checks with items per score = 4 (mean of four item means) also returned REPRODUCED_CLEAN for all five means, so the result does not depend on the scoring convention, which the paper does not state.

ANOVA p-values (`nhst`, F test, df1 = 4, df2 = 792 - 5 = 787, D): the recomputed p for RE is 0.12259, which rounds to the printed 0.123 (P). The recomputed p for ST is 0.08810, which rounds to the printed 0.088 (P). For CH (F = 12.633), SE (F = 23.198), and CA (F = 14.047), the recomputed p is below 0.0005, matching the printed 0.000. All five checks returned REPRODUCED_CLEAN.

Correlation significance markers (`nhst`, r test, df = 792 - 2 = 790, two-tailed, D): SE with MLS Autonomy (r = 0.079, printed one star) gives a recomputed p of 0.02620, below the 0.05 threshold printed in the Table 4 notes. CA with MLS Autonomy (r = 0.084, printed one star) gives a recomputed p of 0.01806, also below 0.05. Both markers match the printed decision.

CFA fit (`clinical_psych_algebra`, `sem_cfa_fit_consistency`, chi-square = 790.589, df = 160, N = 792, printed RMSEA = 0.071, D): the RMSEA recomputed with the N - 1 denominator is 0.07059 and with the N denominator is 0.07054. Both round to the printed 0.071 at three decimals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the four check families and the sensitivity thresholds below. No check produced a discrepancy, so there is no counterfactual value that would reproduce a printed figure that the paper failed to reproduce.

The sensitivity analysis tests how much the verdicts depend on assumptions the paper does not state. The two single-star correlations reach two-tailed p below 0.05 only when the effective sample size is at least 617 for r = 0.079 and at least 546 for r = 0.084 (D, t distribution). Both thresholds lie below the printed N of 792, so the printed markers hold under the stated sample size. The RMSEA rounding interval for a printed 0.071 is [0.0705, 0.0715) (D). The recomputed values sit near the lower edge, about 0.00004 above it for the N denominator, so a chi-square value of about 789.03 (D), which is 1.55 units below the printed 790.589, would place the RMSEA at the 0.0705 boundary. The printed chi-square carries three decimals, so this does not change the verdict.

## Falsification Checks & Alternative Explanations

The GRIM result is unchanged under both scoring conventions. The alternative sample sizes that would matter are those below the thresholds above, and no such N is printed for the Table 4 correlations. The ANOVA check assumes that all 792 respondents contribute class data. If fewer respondents contribute, df2 falls below 787 and the p-values for RE and ST would move. The df2 values that reproduce the printed p-values are 442 to 855 for RE and 579 to 1739 for ST (D). The denominator of 787 lies inside both ranges, and the paper does not report per-class counts, so the audit could not test whether a smaller df2 applies.

Two alternative explanations were considered. First, a p-value that matches only under a different df or correction would be a discrepancy the paper does not rule out. No such mismatch occurred, because every ANOVA and correlation p-value matched at the printed precision with the default two-tailed analysis. Second, the CFA RMSEA could match only under an undisclosed denominator. The two denominators differ by 0.00005 and both match, so the result does not depend on the choice.

## Limitations & Scope of Verdict

The verdict covers the printed Table 2, Table 4, and Table 6 values and the RMSEA stated in the Results text. It does not cover the factor loadings in Table 1, the Cronbach alpha values in Table 3, the skewness and kurtosis values, the 68.54 percent of variance explained in the pilot, the CFI of 0.934 (which requires the baseline model chi-square), or the Figure 1 and Figure 2 values, which were not read. These statistics cannot be recomputed from printed summaries.

Items the audit saw but did not count: the CFA chi-square is printed with p < 0.000, which is a reporting-format issue and not a numeric mismatch. The ANOVA table prints only the numerator degrees of freedom (4), so the denominator df was derived from N. The pilot and main-study sample composition (gender percentages and mean ages) cannot be checked against any printed count. None of these was counted as a discrepancy.

The verdict is REPRODUCED_CLEAN because 13 checks were verified against printed values with no mismatch. It is not a judgement on the validity of the instrument, the adequacy of the sample, or the choice of analysis.
