# Audit Report: Loneliness among emerging adults in rural reservation-based communities: longitudinal effects of 12th grade substance use and mental health symptoms.

- Work ID: `nutr-pmc12397287`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-025-18008-8`
- PMCID: `PMC12397287`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc12397287` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12397287&retmode=xml` (SHA-256: `f22cf4d97b0a184a502ad9425a3a617bcb1a0662b08a1cb7e03b19b6396ce2f4`)

The target is a 2025 Scientific Reports article (DOI 10.1038/s41598-025-18008-8) reporting a longitudinal observational analysis of loneliness among rural reservation-based emerging adults. The analytic sample is 483 twelfth-grade students who completed surveys at both Time 1 (Spring 2024) and Time 2 (Fall 2024), drawn from a cohort of 776 students surveyed at Time 1. The canonical source is the PMC JATS XML cached for this audit. The S3 manifest lists no figure or supplement files for this article, so every quantitative claim audited here is a printed value in Table 1 or Table 2 or a sentence in the Methods, Results, or Discussion.

## Audited Claims & Verbatim Quotes

The Results section states that the five substance-use predictors and the two mental-health predictors each predicted loneliness. The verbatim anchor for the anxiety estimate is: "Every 5-point increase in anxiety symptoms in 12th grade significantly predicted higher risk of loneliness post high school (RR: 1.15, 95% CI [1.10, 1.19])." Table 2 prints the same estimate, with the other seven risk ratios and their intervals, as "Alcohol use 1.23 (1.07, 1.42) 0.004" and the remaining rows in the same format.

The Methods section states the model: "Poisson regression was used to model loneliness as a count outcome, with risk ratios estimated for each predictor of interest." Table 1 states the denominator rule: "Percentages were calculated on available data for each variable." The GAD-7 score range is given as "GAD-7 total scores ranged from 0 to 21", and the PHQ-8 range as "PHQ-8 total scores ranged from 0 to 24". Those ranges set the scale bounds used in the mean and standard deviation checks.

## Deterministic Forensic Verification

Twelve checks were run and all twelve returned REPRODUCED_CLEAN. Eight are log-scale midpoint and p-value consistency checks on the Table 2 risk ratios. Four are GRIM and GRIMMER feasibility checks on the anxiety and depressive means and SDs in Table 1, run at the analytic sample size of 483.

The Table 2 risk ratios and intervals are printed values. The standard error, z statistic, and Wald p-value in the table below are derived here from the printed interval as SE = (ln upper minus ln lower) / (2 x 1.96). The p-range column is the minimum and maximum Wald p-value across all 27 combinations of two-decimal rounding of the printed RR and the two interval bounds.

| Predictor | Printed RR (95% CI) | Printed p | Derived SE | Derived z | Derived Wald p | Derived p range under rounding |
|---|---|---|---|---|---|---|
| Alcohol use | 1.23 (1.07, 1.42) | 0.004 | 0.0722 | 2.867 | 0.00414 | 0.00261 to 0.00630 |
| Binge drinking | 1.22 (1.02, 1.46) | 0.029 | 0.0915 | 2.174 | 0.02974 | 0.02315 to 0.03750 |
| Cannabis use | 1.21 (1.03, 1.43) | 0.022 | 0.0837 | 2.277 | 0.02277 | 0.01697 to 0.02981 |
| Vaping cannabis | 1.23 (1.01, 1.50) | 0.038 | 0.1009 | 2.052 | 0.04019 | 0.03262 to 0.04883 |
| Vaping nicotine | 1.24 (1.12, 1.38) | < 0.0001 | 0.0533 | 4.039 | 0.00005 | 0.00002 to 0.00014 |
| Prescription opioid misuse | 1.21 (0.94, 1.57) | 0.139 | 0.1309 | 1.457 | 0.14519 | 0.13020 to 0.16097 |
| Anxiety symptoms (per 5 points) | 1.15 (1.10, 1.19) | < 0.0001 | 0.0201 | 6.966 | below 0.00001 | below 0.00001 |
| Depressive symptoms (per 5 points) | 1.21 (1.14, 1.28) | < 0.0001 | 0.0295 | 6.451 | below 0.00001 | below 0.00001 |

Every printed p-value is consistent with its derived rounding range: the five numeric printed values fall inside their ranges, and the three inequality entries (below 0.0001) are satisfied across their ranges. Every printed decision at alpha 0.05 matches the derived decision. The geometric midpoint of each printed interval, exp of the mean of the two log bounds, was also computed. For all eight rows the midpoint interval under rounding overlaps the rounding interval of the printed RR. The anxiety row is the narrowest overlap: the midpoint of the printed interval is 1.1441, the rounding range of that midpoint is 1.1391 to 1.1491, and the rounding range of the printed RR is 1.145 to 1.155.

The Table 1 percentages were recomputed from the printed counts. The seven categorical blocks each sum to 483. For the 27 demographic and normative percentages, the printed value equals count divided by 483, rounded to two decimals. The six substance-use percentages do not match 483. Each one matches a single integer denominator within rounding: alcohol use 97 of 480 gives 20.21; binge drinking 58 of 481 gives 12.06; cannabis use 62 of 479 gives 12.94; vaping cannabis 49 of 480 gives 10.21; vaping nicotine 102 of 481 gives 21.21; and prescription opioid misuse 8 of 478 to 480 gives 1.67.

The GRIM check on the anxiety mean of 5.46 at n = 483 is feasible with an integer score total of 2635 (2635 / 483 = 5.4555, which rounds to 5.46). The depressive mean of 5.70 is feasible with a total of 2751 (5.6957, which rounds to 5.70). The GRIMMER checks are feasible at the same totals, with integer sums of squares of 30956 for anxiety (derived sample SD 5.86515, which rounds to 5.87) and 31578 for depression (derived sample SD 5.74515, which rounds to 5.75). Each SD lies 0.00015 above a rounding boundary (5.865 and 5.745), so both SD checks are feasible but narrow. GRIM was feasible for every n from 470 to 483 for both means, so these two checks carry little power at this sample size.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed values to the verdict. Printed risk ratios and intervals feed a log-scale midpoint check and a derived Wald p-value check. Printed counts feed the percentage recomputation. The Table 1 means and SDs feed the GRIM and GRIMMER checks.

For the risk-ratio checks, a printed RR that does not equal the geometric midpoint of its printed interval would indicate an asymmetric interval, which would be inconsistent with a Wald-type interval on the log scale. No row was inconsistent after rounding. The sensitivity of the conclusion to the two-decimal rounding is bounded by the ranges in the table above: the widest p-value range is for prescription opioid misuse, from 0.130 to 0.161, which contains the printed 0.139 and remains above 0.05 in every rounding combination. The narrowest decision margin is for vaping cannabis, whose derived p-value ranges from 0.0326 to 0.0488, below 0.05 in every combination.

The percentage sensitivity is a denominator question. If the six substance-use percentages were computed on 483, the printed values would differ by up to 0.13 percentage points (for example, alcohol use would print as 20.08). The footnote states that percentages use available data, and the printed values are consistent with denominators of 478 to 481. Under that reading, the audit treats the difference as explained and does not count it.

The GRIM sensitivity to the analytic n is reported above: both means remain feasible for every n from 470 to 483. The conclusions therefore do not depend on whether the means were computed on 483 or on the slightly smaller available-data subsets.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the Table 1 percentage mismatch is the available-data denominator described above. The footnote is a direct benign explanation, and the per-variable denominators that reproduce the printed values are all between 478 and 481, which implies 2 to 5 missing responses per substance-use item (0.4 to 1.0 percent of 483). The Methods describe item non-response as minimal and report total missingness of 4 to 7 percent across the models, so the per-item denominators are compatible with the Methods text, although the paper does not print per-item counts. This explanation was adopted, and the mismatch is recorded as a disclosed denominator choice, not as a defect.

The second alternative explanation is that the printed p-values come from a robust sandwich variance rather than a Wald interval on the log scale. The derived p-values use the symmetric log-scale standard error implied by the printed interval. Under that construction, all eight printed p-values fall inside their rounding ranges, so no evidence of a different variance construction appears in the printed numbers.

The third alternative explanation is that the printed risk ratios are rescaled per five points for the mental-health predictors. The table caption states this rescaling, and the check treats the printed RR and interval as already rescaled, which is the reading the caption gives.

The audit also ran a citation-integrity lookup and an NHST scan for the paper. The citation-integrity lookup returned an HTTP 400 error and reported zero references checked, so no citation finding is made. The automated NHST scan reported zero candidate statistics, so the Table 2 rows were checked directly instead. The text reports an inverse probability weighting sensitivity analysis and emotional and social subscale analyses as similar or consistent, but neither is printed as a table, so those sentences were not verified.

## Limitations & Scope of Verdict

The verdict covers the printed values in Table 1 and Table 2 and the Methods sentences cited above. The regression models were not re-estimated because no microdata are cached, so the risk ratios are checked only for internal consistency with their printed intervals and p-values, not for their values. The inverse probability weighting sensitivity analysis and the subscale analyses are described in prose only and were not verified. The GRIM and GRIMMER checks have little power at this sample size, and the verdict gives them little weight. The derived p-values assume a Wald-type interval; a profile or bootstrap interval would not be expected to reproduce them exactly. The citation-integrity lookup did not complete. The verdict is a consistency verdict for the printed numbers and makes no statement about the causal interpretation, the choice of covariates, or the adequacy of the sample for the conclusions drawn.
