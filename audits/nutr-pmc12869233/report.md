# Audit Report: Association between dietary amino acid intake and the risk of metabolic dysfunction-associated steatotic liver disease.

- Work ID: `nutr-pmc12869233`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jare.2025.05.029`
- PMCID: `PMC12869233`
- Journal: Journal of advanced research

## Target Work & Canonical Source Anchors

- `pmc_pmc12869233` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12869233&retmode=xml` (SHA-256: `ff7305cc0a716fda0682d8d113bd766e2e3d8c0dfd59a16413d2ea0fefef1d49`)

The target is an observational study of dietary amino acid intake and metabolic dysfunction-associated steatotic liver disease (MASLD). It uses two cohorts: the U.S. National Health and Nutrition Examination Survey (NHANES, 2017 to 2020, 5,568 participants) and the UK Biobank (48,261 participants). The full text in the local cache was used as the only canonical source. The precheck counted six figures, one table, and one supplement file, and no clinical trial registration is listed for this work.

The analysis reports odds ratios from multivariable logistic and quantile g-computation models, and hazard ratios from Cox models of incident severe MASLD in the UK Biobank. The printed Table 1 gives baseline characteristics for both cohorts, and the results text reports the odds and hazard ratios that this audit checks.

Scope of the sources: the audit did not open the supplementary tables (Supplementary Tables 1 to 12), the supplementary figures, or the figure images. No value in this report is read off a figure. The raw cohort data are not available to the audit.

## Audited Claims & Verbatim Quotes

Four ratio results from the UK Biobank were selected because each prints a point estimate, a 95% confidence interval, and a p-value to three decimals or fewer, which allows a log-scale check. The quotes below were extracted with the desk quote tool from the full text, and each is stored in `proof.json` as the source locator for its check.

| Claim | Printed ratio | Printed 95% CI | Printed p | Ratio type |
| --- | --- | --- | --- | --- |
| Glutamic acid and proline pattern, MASLD (multivariable logistic) | 0.93 | 0.89 to 0.98 | 0.003 | OR |
| Glutamic acid and proline pattern, severe MASLD (Cox) | 0.85 | 0.76 to 0.95 | 0.004 | HR |
| Lysine and methionine pattern, severe MASLD (Cox) | 1.09 | 1.02 to 1.17 | 0.013 | HR |
| Lysine intake, severe MASLD (Cox) | 1.13 | 1.04 to 1.23 | 0.002 | HR |

The methods state that the associations were evaluated with multivariable logistic regression and Cox proportional hazards models, and that odds ratios were reported with 95% confidence intervals. The audit treats each printed interval as a symmetric interval on the log scale, which is the standard form for ratio models.

## Deterministic Forensic Verification

For each printed ratio, the audit computed the log of the point estimate and the log-scale standard error from the interval, SE = (ln upper minus ln lower) divided by 2 times 1.96. It then computed a two-sided Wald p from the normal distribution. Rounding bounds were computed by moving the point estimate and both interval limits by plus or minus 0.005, which gives 27 combinations per row. All values below are derived from printed numbers.

- Check 1, UK Biobank glutamic acid and proline pattern on MASLD (`table_ratio_and_subgroup`, log_ratio_ci_midpoint, verdict REPRODUCED_CLEAN). Central Wald p 0.0031. Bounds 0.0004 to 0.0139, which contain the printed 0.003. The interval excludes 1 and the printed p is below 0.05, so the significance decision matches.
- Check 2, UK Biobank glutamic acid and proline pattern on severe MASLD (`table_ratio_and_subgroup`, verdict REPRODUCED_CLEAN). Central p 0.0043. Bounds 0.0018 to 0.0090, which contain the printed 0.004.
- Check 3, UK Biobank lysine and methionine pattern on severe MASLD (`table_ratio_and_subgroup`, verdict REPRODUCED_CLEAN). Central p 0.0138. Bounds 0.0055 to 0.0289, which contain the printed 0.013.
- Check 4, UK Biobank lysine intake on severe MASLD (`table_ratio_and_subgroup`, verdict REPRODUCED_CLEAN). Central p 0.0043. Bounds 0.0018 to 0.0090, which overlap the rounding interval of the printed 0.002 (0.0015 to 0.0025).

Four substantive checks were verified, which meets the two-check minimum for a REPRODUCED_CLEAN verdict. Each check also confirms that the interval excludes 1 where the printed p is below 0.05.

Discrepancies seen but not counted. Each of the following keeps the same significance decision at the 0.05 level, so none is treated as a finding.

- NHANES lysine intake, aOR 1.49 with 95% CI 1.08 to 2.05 and printed P = 0.023: the interval-implied central p is 0.0147, with rounding bounds 0.0129 to 0.0168. The printed value lies outside those bounds, but both values are below 0.05.
- NHANES joint effect of the 18 amino acids, aOR 1.17 with 95% CI 1.01 to 1.37 and printed P = 0.035: the central p is 0.0435, with bounds 0.0329 to 0.0562. The printed value lies inside the bounds, so the difference from the central value is within rounding.
- UK Biobank joint effect, aOR 1.07 with 95% CI 1.002 to 1.15 and printed P = 0.042: the central p is 0.054, with bounds 0.038 to 0.075. The printed value lies inside the bounds, but the bounds span 0.05, so the significance decision depends on the unrounded point estimate. This row is recorded for transparency and is not counted.
- E-values, results text for lysine: the text states an E-value of 1.73 with a lower 95% CI of 1.24 for NHANES, and 1.31 with a lower 95% CI of 1.08 for UK Biobank. The printed NHANES lower limit is 1.08 and the printed UK Biobank lower limit is 1.01. The value 1.24 is the printed UK Biobank upper limit. Under the odds-ratio form of the E-value formula, the printed limits give 1.37 (NHANES lower limit 1.08), 1.11 (UK Biobank lower limit 1.01), and 1.79 (UK Biobank upper limit 1.24). The printed E-values of 1.73 and 1.31 do not match these values, and the text does not state the scale or the outcome prevalence used, so the E-values were not recomputed. The apparent cross-cohort pairing of limits is noted and not counted.
- Table 1, NHANES percentages: the counts add to the stated totals in every row (for example 1,590 and 1,060 sum to 2,650), but several printed percentages are not count divided by denominator (for example 1,060 of 1,989 is 53.3%, printed 54.1%). The NHANES percentages are consistent with survey weighting, which the table footnote describes, so the difference is not counted. The UK Biobank percentages reconcile with the counts (for example 20,463 of 48,261 is 42.4%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the derivation path for each ratio check. The printed point estimate and interval give the log-scale standard error, the standard error gives a z statistic, and the z statistic gives the Wald p that is compared with the printed value. Only printed numbers enter at the top of the path. Each later step is derived by the audit.

Sensitivity to rounding is the main counterfactual question for these rows. For Check 1, moving the printed values across their rounding limits moves the implied p between 0.0004 and 0.0139, so the printed 0.003 is reproduced within the bounds. For Check 3, the implied p ranges from 0.0055 to 0.0289. For Check 4, the implied p ranges from 0.0018 to 0.0090. In each case the bounds stay below 0.05, so the significance decision does not depend on rounding.

The row that could change a decision under rounding is the UK Biobank joint effect with an aOR of 1.07. Its implied p crosses 0.05 within the rounding bounds, so the decision is not fixed by the printed numbers alone. No value that would change a verdict among the four verified checks was identified.

## Falsification Checks & Alternative Explanations

The first alternative explanation is a different interval method. If the authors used a profile or bootstrap interval, the log-scale symmetry used here would not hold exactly. The four checks each passed the log-scale midpoint and Wald p checks. The printed intervals are close to symmetric on the log scale, which is consistent with a standard Wald interval, but the audit cannot confirm the method from the printed text.

The second alternative explanation is that the printed p value and the printed interval come from different models or different variance estimators. A difference in the variance estimator would normally change the interval as well, so it does not by itself explain the NHANES lysine mismatch. The paper does not state which model produced the printed p value for that row, so the cause of the mismatch is not determined.

The third alternative explanation concerns the survey design of NHANES. The Table 1 footnote describes Rao and Scott corrections for survey samples. The audit did not recompute any NHANES ratio from weighted data, and none of the four verified checks uses an NHANES row, so the NHANES discrepancies cannot be assigned to the design correction from the printed numbers.

The fourth alternative explanation concerns the E-values. The printed E-values depend on a scale conversion and an outcome prevalence that are not printed in the text. Different conversions give different values, so the mismatch with the printed E-values is not evidence of an error in the regression values, and it is not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for four UK Biobank ratio checks only. It states that the printed point estimate, interval, and p value of those four rows are mutually consistent under a log-scale Wald approximation. It does not assess confounding, exposure measurement, the choice of amino acids, the quantile g-computation method, the validity of the MASLD diagnosis, or the causal reading of any association.

No raw data were available, so every check uses printed numbers only. The supplementary tables and figures were not opened, and no value is read off a figure image. The NHANES discrepancies and the E-value mismatch are recorded as discrepancies that were not counted, and the NHANES ratio rows are not part of the verified set.

All numbers in this report are either printed in the paper (point estimates, interval limits, p values, counts, and percentages) or derived by the audit (log-scale standard errors, Wald p values, and rounding bounds). The derivations use standard normal calculations, and the rounding bounds are stated for each row. The verdict covers only the cited checks and does not assess the paper's conclusions.
