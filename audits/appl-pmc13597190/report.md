# Audit Report: Young adult polysubstance use trajectories and later non-prescribed opioid use and drug use disorder symptoms: A propensity score-matched analysis.

- Work ID: `appl-pmc13597190`
- Track: `applied-econ`
- DOI: `10.1016/j.dadr.2026.100479`
- PMCID: `PMC13597190`
- Journal: Drug and alcohol dependence reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13597190` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13597190&retmode=xml` (SHA-256: `22716de9dcd5775aeea0be8990732533f95073a189c5210bf6306d7c11ddc657`)

The target is a full-length report published in 2026 that analyzes restricted-use Monitoring the Future panel data from 26 baseline cohorts (1976-2002). Group-based trajectory modeling of past-year alcohol, cannabis and nicotine use from baseline through three biennial follow-ups yielded five groups. The group labeled low-use (14.7% of the 84,307 participants classified) served as the reference. Two adult outcomes between modal ages 35 and 55 were analyzed with propensity-score weighted logistic models under ATT, ATU and ATE weights: any non-prescribed opioid use (analytic N = 28,924) and other drug use disorder symptoms (analytic N = 28,275). The canonical source is the PMC JATS XML recorded above. The two tables and the text were read from that XML. The supplement and the figure images were not used as data.

## Audited Claims & Verbatim Quotes

The audited claims are the sample partitions reported in Section 4.1, the Table 1 p-value cells for sex and number of parents in the home, and the ATE-weighted odds ratio for non-prescribed opioid use in Section 4.4 and Table 2.

Sample partitions, Section 4.1: "For the non-prescribed opioid use analysis, 25,492 participants were classified in the high-use groups and 3432 in the low-use group." The ODUD sentence reads "For the ODUD symptoms analysis, 24,932 participants were classified in the high-use groups and 3343 in the low-use group."

Table 1, sex row: "Male 12,313 (43%) 10,975 (43%) 1338 (39%)", with p-value cell "< 0.001".

Table 1, number of parents row: "Num. Parents in Home > 0.9 0.9", with counts 20,301 / 4,141 / 1,050 and 2,733 / 553 / 146 for the opioid sample and 19,856 / 4,055 / 1,021 and 2,669 / 534 / 140 for the ODUD sample.

Section 4.4: "In the ATE-weighted model, OR= 3.61; 95% CI: 3.34, 3.91; p < 0.001."

## Deterministic Forensic Verification

Six checks were run through the forensic kernels. All six returned REPRODUCED_CLEAN.

1. Denominator conservation, opioid sample. 25,492 high-use plus 3,432 low-use equals 28,924, the printed analytic N. Discrepancy zero.
2. Denominator conservation, ODUD sample. 24,932 plus 3,343 equals 28,275. Discrepancy zero.
3. Contingency, sex by group, opioid sample. The 2 x 2 table of counts gives Pearson chi-square 20.461 with 1 degree of freedom and p = 6.1 x 10^-6. The printed p < 0.001 reproduces.
4. Contingency, number of parents by group, opioid sample. The 2 x 3 table gives chi-square 0.166 with 2 degrees of freedom and p = 0.920. The printed "> 0.9" reproduces.
5. Contingency, number of parents by group, ODUD sample. The table gives chi-square 0.230 with 2 degrees of freedom and p = 0.892. The printed 0.9 reproduces at one decimal place.
6. Log-ratio interval check, ATE opioid odds ratio. The geometric midpoint of the printed interval is 3.614 against a printed point estimate of 3.61. The asymmetry z is 0.026. A Wald z implied by the interval is about 31.9, consistent with the printed p < 0.001.

Separately, I recomputed every printed count and percentage pair in Table 1 (174 pairs across both samples, the overall, high-use and low-use columns, and all variables). Each percentage reproduces at its printed precision against the column N. For example, 12,313 / 28,924 = 42.57%, which rounds to the printed 43%.

Printed values are the counts, percentages, odds ratios, intervals, p-values and sample sizes. Derived values are the row and column sums, the chi-square statistics and p-values, the geometric midpoint and the Wald z. No figure image was read as data, so the covariate balance and propensity overlap statements in Section 4.3 were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the analysis sequence in the paper: trajectory classification, propensity weighting, and weighted logistic outcome models. No counterfactual value was computed or asserted, because no check returned a discrepancy.

For the ratio check, the printed point estimate and interval were tested against the rounding half-step for two decimals (0.005). The kernel flags an interval only when its asymmetry z is at least 0.35 and the rounding-widened intervals do not overlap. No row met that rule. The largest asymmetry among the six Table 2 rows is z = 0.125, for the ODUD ATU row, whose printed interval (8.42, 20.6) has a geometric midpoint of 13.17 against a printed 12.8. That row was not counted; see the next section.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked before any cloned-value reading. The Table 1 rows carry distinct count vectors within each variable and across the two samples, so no duplicated row was found and no cloned-tuple check was run.

The chi-square p-values reproduce with ordinary unweighted Pearson tests. The Methods say the trajectory analyses used Taylor-linearized complex-design variance, but they do not state whether the Table 1 tests were design-based. A design-based test could give a different p-value. The reproduction here does not rule that out, but it does show the printed values are consistent with the unweighted test.

Discrepancies seen and not counted:

- Sample flow. Section 2.2 states 103,939 original participants, of whom 19,407 were excluded, yielding 84,307. The arithmetic gives 103,939 minus 19,407 equals 84,532, a difference of 225. The gap could come from a typo in one of the three printed figures or from an undisclosed exclusion of 225 participants, so it is not counted as a finding.
- Trajectory group totals. The five group counts in Section 4.1 (9,153; 20,351; 13,199; 12,205; 7,315) sum to 62,223, not the 84,307 classified in Section 2.2. The text does not describe a subset or exclusion that accounts for the 22,084 difference. Supplemental Table 2 was not accessible in the cache, so this is recorded only.
- ODUD ATU interval. The interval (8.42, 20.6) around 12.8 is asymmetric on the log scale, but below the kernel threshold. The CI method is not stated, and profile-likelihood intervals are asymmetric by construction.

## Limitations & Scope of Verdict

The verdict covers six deterministic recomputations from the printed tables and text. It does not test the restricted-use individual data, the propensity model coefficients, the weight construction or truncation at the 99th percentile, the group-based trajectory fit statistics, or the ODUD symptom coding. The supplement (Supplemental Tables 1 and 2 and the trajectory figure) and the figure images were not used. The citation-integrity lookup returned HTTP 429 and was not completed, so reference status was not checked. The REPRODUCED_CLEAN verdict says only that the printed numbers audited here are internally consistent. It makes no statement about the causal interpretation the authors draw.
