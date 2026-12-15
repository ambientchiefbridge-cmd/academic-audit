# Audit Report: Associations of colonic transit with the gut microbiota and short-chain fatty acids in health and irritable bowel syndrome.

- Work ID: `nutr-pmc13687258`
- Track: `nutrition-epi`
- DOI: `10.3389/fnut.2026.1953842`
- PMCID: `PMC13687258`
- Journal: Frontiers in nutrition

## Target Work & Canonical Source Anchors

The target article is a post-hoc mediation analysis of stool metagenomes, fecal short-chain fatty acids (SCFAs), and segmental colonic transit in 56 adults: 17 healthy volunteers (HV), 15 with IBS-C, and 24 with IBS-D. The cohort is drawn from a previously published study that the article cites. The two canonical source anchors are the PMC JATS full text for PMC13687258 (recorded in `source_snapshot.json` with SHA-256 `c34a88de29c164c3cdf38085562efe4958d02d7b9ec2e7bcd14fdf41903069fd`) and the ClinicalTrials.gov record NCT02981888 (SHA-256 `e5ad8743aa587b19f67e1d894aa3b8cfd616677b266d0caadc3332f8c7d4edb5`).

Every number in this report is labelled as one of three kinds. Printed values are numbers that appear in the article text or in Table 1. Derived values were computed in this audit from printed values. No value was read from a figure image in this run.

Table 1 reports median colonic transit times with interquartile ranges in days for the three groups. It prints neither counts nor test statistics, so it supports no recomputation in this audit.

## Audited Claims & Verbatim Quotes

The article makes six numerical claims that can be recomputed from printed values. Each is listed with its verbatim source phrase:

1. Sex distribution by group, with a Fisher's exact test: "women: HV 71%, IBS-C 87%, IBS-D 71%; Fisher's exact test, p = 0.50".
2. Cohort size: "The analytic cohort comprised 56 participants: 17 healthy volunteers (HV), 15 with IBS-C, and 24 with IBS-D".
3. Between-segment transit correlations: "r = 0.18-0.19, all p > 0.15" and "highly correlated with left colon transit ( r = 0.89, p < 0.001)".
4. Detected-only sensitivity analysis for B. thetaiotaomicron in IBS-C: "detected-only a-path r = 0.78, p = 0.005" and "b-path r = 0.67, p = 0.025".
5. Detected-only sensitivity analysis for P. succinatutens in IBS-D: "r = -0.88, p = 0.020" and "r = -0.89, p = 0.017".

The printed subset sizes are stated in the text: "the 11 taxon-positive samples" for B. thetaiotaomicron in IBS-C, and "the 6 taxon-positive samples" for P. succinatutens in IBS-D. The correlations on the full cohort do not print their sample size. This audit applies n = 56 to them, which is the analytic cohort size and is an inference.

## Deterministic Forensic Verification

Six correlation p-values were recomputed with the `nhst` kernel, test type r, using a two-sided t distribution with n - 2 degrees of freedom. The kernel uses the absolute value of the printed correlation.

| Check | Printed r | Printed p | n used (source) | Derived p | Derived minus printed |
|---|---|---|---|---|---|
| chk-1 | 0.78 | 0.005 | 11 (printed) | 0.00463 | -0.00037 |
| chk-2 | 0.67 | 0.025 | 11 (printed) | 0.02409 | -0.00091 |
| chk-3 | -0.88 | 0.020 | 6 (printed) | 0.02074 | +0.00074 |
| chk-4 | -0.89 | 0.017 | 6 (printed) | 0.01748 | +0.00048 |
| chk-5 | 0.89 | below 0.001 | 56 (inferred) | 4.6e-20 | not applicable |
| chk-6 | 0.19 | above 0.15 | 56 (inferred) | 0.16074 | not applicable |

The rounding range of each printed correlation is plus or minus 0.005. Across that range the derived p-values are 0.00421 to 0.00508 (chk-1), 0.02268 to 0.02557 (chk-2), 0.01908 to 0.02246 (chk-3), and 0.01596 to 0.01908 (chk-4). Each of these ranges overlaps the interval of values that would round to the printed p. For chk-6 the derived range is 0.14981 to 0.17225. The derived p exceeds 0.15 for every r below 0.19491, so the printed statement holds across the rounding range of r except for the sliver from 0.19491 to 0.195. All six checks return REPRODUCED_CLEAN.

A separate derived value was computed for the sex distribution. The printed percentages 71%, 87%, and 71% correspond to 12 of 17, 13 of 15, and 17 of 24 women, and no other integer count reproduces each percentage. Exact enumeration of all 3 x 2 tables with these margins gives a two-sided Fisher p of 0.4975, which rounds to the printed 0.50. The scoring kernel evaluates exact tests only for 2 x 2 tables, so this value was not scored as a check.

Table 1 medians and interquartile ranges were not recomputed because they cannot be reduced to counts or sums.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path structure the article reports for F. prausnitzii: a negative a-path to total colonic transit, a negative b-path to butyrate, and an indirect effect of 0.49 with a 95% confidence interval of 0.06 to 0.89. These values are printed. They were not recomputed, because the mediation models require participant-level data that were not retrieved in this run.

The kernel flags a row only when the derived and printed values differ by more than two half-units of the printed precision. For p-values printed to three decimals, that tolerance is 0.001. Converting the tolerance into a correlation range gives the following derived thresholds, holding n fixed:

- chk-1 (printed r 0.78, p 0.005): consistent for r between 0.7658 and 0.7876. The rounding range 0.775 to 0.785 lies inside this interval, so no printed value in range would be flagged.
- chk-2 (printed p 0.025, n = 11): consistent for r between 0.6636 and 0.6703. The unrounded r lies in 0.665 to 0.675, so values from 0.6703 up to 0.675 would be flagged.
- chk-3 (printed p 0.020, n = 6): consistent for |r| between 0.8792 and 0.8852. The unrounded |r| lies in 0.875 to 0.885, so values from 0.875 up to 0.8792 would be flagged.
- chk-4 (printed p 0.017, n = 6): consistent for |r| between 0.8884 and 0.8949. The unrounded |r| lies in 0.885 to 0.895, so values from 0.885 up to 0.8884 would be flagged.

For chk-2 and chk-3, the derived value differs from the printed value by less than the tolerance at the printed r, and the rounding ranges overlap the printed p interval. These two rows are therefore reported as consistent. Their sensitivity to rounding of r is stated here and was not scored as a discrepancy.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for a p-value that differs slightly from its recomputed value is rounding of the correlation coefficient. Each printed correlation carries two decimal places, and the rounding ranges above account for the small offsets in chk-2 and chk-3.

A second alternative is that the full-cohort correlations used a sample size other than 56, for example after exclusions. The article does not print that sample size for these correlations. If a different n were used, the derived p-values for chk-5 and chk-6 would change. chk-6 is the closest of the six to its threshold and is the most sensitive to the inferred n.

The sensitivity subsets are small (6 and 11 participants). Small subsets widen the rounding ranges, and the article reports these analyses as supporting checks rather than primary results.

Table 1 rows were checked for whole-row duplication. No two rows repeat the same median and IQR tuples, so no cloned-row finding was considered.

The precheck flagged the registration timing for NCT02981888 as a lead. That lead concerns protocol history rather than a printed statistic, so it was not scored. The GitHub data deposit listed in the precheck metadata was not retrieved in this run.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers six recomputed correlation p-values, each within the rounding range of its printed correlation, and one derived Fisher p-value that was checked by enumeration and not scored. It does not evaluate the mediation models, the bootstrap or permutation p-values, the centered log-ratio sensitivity analysis, or the adjusted models reported in the confounder sensitivity section. Those analyses require participant-level data and the supplementary tables, and none were retrieved in this run.

The sample sizes for chk-5 and chk-6 are inferred from the analytic cohort. The sample sizes for chk-1 to chk-4 are printed. The verdict is limited to the recomputed values and their printed precision, and it makes no claim about whether the reported mediation effects are correct.
