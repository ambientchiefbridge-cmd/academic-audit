# Small for gestational age and age at menarche: recomputation of printed tables

## Target Work & Canonical Source Anchors

The target is the article "Small for gestational age and age at menarche in a contemporary population-based U.S. sample" (Sabu et al., PLoS One, 2024; DOI 10.1371/journal.pone.0309363; PMC11379201). The canonical source is the PMC JATS XML record, registered in this bundle as source id pmc_pmc11379201. The article analyses a birth cohort over-sampled for non-marital births. The analysis sample is stated as 1,003 children in the statistical analysis section, and the abstract and the logistic-regression tables state a sample of 1,027 children.

Three printed tables were used: Table 1 (outcomes and sample characteristics by SGA status), Table 2 (OLS estimates for age at menarche in months), and Table 3 (logistic estimates for menarche before age 11). Figure 1, which is the derivation flow of the analysis sample, was not read, and no value in this bundle was read from a figure image. The supplementary tables were not in the cache.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the age-at-menarche row of Table 1: "Age, mean months (s.d.) 147.5 (15.8) 147.7 (15.6) 146.4 (17.3) 0.41" (xpath .//table-wrap[@id='pone.0309363.t001']). The text states "The average age at menarche was 147.5 months (12.3 years)."

Claim 2 concerns the fully adjusted logistic estimates for race-ethnicity in Table 3: "Non-Hispanic Black 2.21 2.06 (1.22, 4.03) (1.12, 3.79) Hispanic 2.38 2.28 (1.22, 4.66) (1.15, 4.49) Other 2.46 2.42 (0.82, 7.39) (0.80, 7.32)" (xpath .//table-wrap[@id='pone.0309363.t003']). The text states that the Black category was associated with twice the odds (AOR 2.06; CI 1.12, 3.79).

Claim 3 concerns the OLS estimates in Table 2 for pre-pregnancy obesity and SGA: "Pre-pregnancy weight Obese -3.16 (-5.78, -0.54) Overweight -2.90 (-5.52, -0.28)" and "SGA -1.27 -1.34 -1.18 (-4.54, 2.00) (-4.64, 1.97) (-4.55, 2.19)" (xpath .//table-wrap[@id='pone.0309363.t002']). The text states that obesity and overweight were independently associated with earlier menarche, and that SGA was not significantly associated with age at menarche.

## Deterministic Forensic Verification

Five kernel checks were run. All five reproduce within rounding.

The first check weighted the printed Not SGA row (n = 885, mean 147.7, SD 15.6) and SGA row (n = 118, mean 146.4, SD 17.3). The pooled mean is 147.55 over N = 1,003, which lies inside the rounding range of 147.50 to 147.60 for the printed 147.5. The pooled SD from within and between components is 15.81, which lies inside the range 15.76 to 15.86 for the printed 15.8. The two subgroup sizes sum to the printed N of 1,003, and 118 divided by 1,003 is 11.8%, which matches the text.

The second check tested the fully adjusted odds ratio for the Black category, 2.06 with interval 1.12 to 3.79, for log-scale centring. The geometric midpoint is 2.060, with a rounding range of 2.054 to 2.066. The third check applied the same test to the other-race category, 2.42 with interval 0.80 to 7.32. The geometric midpoint is 2.420, with a rounding range of 2.412 to 2.428, and the interval includes 1.

The fourth and fifth checks tested the OLS rows for pre-pregnancy obesity (-3.16, interval -5.78 to -0.54) and unadjusted SGA (-1.27, interval -4.54 to 2.00). Each printed coefficient equals the midpoint of its printed interval exactly. The implied standard errors are 1.34 and 1.67 months.

The values in this section are of three kinds. Printed values are the table entries, interval bounds, the N values, and the means and SDs in Table 1. Derived values are the pooled mean and SD, the geometric midpoints, the implied standard errors and t statistics, and the rounding ranges, which were obtained by evaluating each printed value at plus or minus half its last printed digit. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram in this bundle shows the printed estimate of SGA on age at menarche, with the unadjusted and fully adjusted coefficients.

![Mechanism diagram of SGA and menarche estimates](diagrams/mechanism.svg)

The counterfactual tested here is how far the SGA estimate would have to move to reach conventional significance. With an implied standard error of 1.67 months for the unadjusted OLS estimate, an interval excluding zero would require a coefficient of at least 3.27 months in absolute value. The printed unadjusted estimate of -1.27 months is about 0.76 implied standard errors from zero and sits well short of that threshold. Converted to years, the printed unadjusted coefficient is -0.11 years, and the printed fully adjusted coefficient of -1.18 months is -0.10 years.

For the logistic estimates, the crude odds ratio for SGA is not recomputed because Table 3 uses N = 1,027 and Table 1 uses N = 1,003, so the crude proportions cannot be placed on a single denominator. The printed unadjusted odds ratio of 1.46 is consistent with the Table 1 proportions for menarche before age 11 (14% overall, 14% not SGA, 19% SGA) only within the rounding bounds of those proportions. A crude odds ratio from the rounded proportions is about 1.44, with a rounding range that includes the printed value, and this comparison is reported only as a consistency observation.

## Falsification Checks & Alternative Explanations

The sample definition is the main alternative explanation to check. Table 1 states that its calculations are based on the sample used for the age-at-menarche analyses, and Table 2 reports N = 1,003. Table 3 reports N = 1,027, and the abstract also describes 1,027 children. The statistical analysis section describes the 1,003 sample as the one used for logistic models in a sensitivity analysis. The 1,027 and 1,003 figures therefore refer to different analysis samples, and the difference was not counted as a discrepancy.

Table 1 proportions were compared with the pooled values from the Not SGA and SGA rows. Most agree within rounding. The full-sample prenatal smoking proportion of 0.23 is reproduced only at the lower corner of the rounding bounds, where the Not SGA and SGA rows sit near 0.205 and 0.435, and the full-sample non-Hispanic Black proportion of 0.50 is reproduced only near the upper end of its range (0.495 to 0.499). Separately, the fully adjusted odds ratio for pre-pregnancy obesity has a geometric midpoint of 1.635 with a rounding range of 1.629 to 1.640, so the printed 1.64 sits at the upper edge. These three observations are inside the rounding bounds and were reported as discrepancies seen but not counted.

The t-test p values in Table 1 were not counted as checks, because the test statistics are not printed. A pooled two-sample t statistic from the printed Not SGA and SGA means and SDs is about 0.84, with an approximate two-sided p of 0.40 on 1,001 degrees of freedom. The printed value is 0.41, and the rounding of the means and SDs widens the implied p range to roughly 0.37 to 0.44, so the printed value is consistent with the inputs. This is reported as a consistency observation only.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the five listed deterministic checks. The OLS and logistic models were not re-estimated, because the individual-level data are not in the cache, so no adjusted estimate is verified beyond the internal consistency of the printed intervals. The verdict does not assess the causal interpretation of SGA, the choice of covariates, the survey weights, or the article's discussion. Figure 1 and the supplementary tables were not examined, and the weight-gain results mentioned in the text, which are not printed in any table, were not checked.
