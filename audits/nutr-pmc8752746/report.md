# Audit Report: molBV reveals immune landscape of bacterial vaginosis and predicts human papillomavirus infection natural history.

- Work ID: `nutr-pmc8752746`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-021-27628-3`
- PMCID: `PMC8752746`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8752746` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8752746&retmode=xml` (SHA-256: `f7c9a6e18d23f2af36c7d324604b8e0f5bdf708a013d7fbaf01d9268ed22b36d`)
- `ctgov_nct00128661` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00128661` (SHA-256: `90c9d73d7587c7204c3f74a8713f9e4ad85198a9e54c0b8cdea2debe04699a34`)

The target article reports a combined immune-marker score called molBV in a cohort of women followed for two outcomes. Table 1 gives adjusted Cox proportional-hazards models for clearance of incident high-risk HPV infections, with four molBV visit-combination categories in Model 1 and IL-1β/IP-10 sustained-low status in Models 2 and 3. Table 2 gives models for progression to CIN2+, fitted as generalized linear models, with IL-1β/IP-10 and TNF-α/MIP-1β entered in Models 2 through 5 in different combinations. The article has two tables and three figures. This audit used the two tables only. No value in this report was read off a figure image, and no figure was digitized.

The JATS record lists receipt on 2021-06-11, acceptance on 2021-11-30 and publication on 2022-01-11, a turnaround of 172 days. The linked trial record NCT00128661 gives a start date of 2004-06-30 and a first submission date of 2005-08-08, which is 406 days after the start date. The precheck flagged this interval as a retrospective registration longer than 90 days. It is a registry-timing fact, not a statistic, and no check was run on it. The precheck found no retracted references, no expression of concern and no published correction. Its reference-status lookup returned HTTP 429 (too many requests), so the status of the 84 extracted references was not checked.

## Audited Claims & Verbatim Quotes

The audit covered the hazard ratios and odds ratios printed in Table 1 and Table 2, with their 95% confidence intervals and p-values. The results text restates two values, the Table 1 Model 3 hazard ratio of 1.86 (95% CI 1.19 to 2.90) for IL-1β/IP-10 sustained-low and the Table 1 Model 2 hazard ratio of 0.38 (95% CI 0.15 to 1.00) for molBV became-low. Both match the table cells. The verbatim source locators for the sealed checks are stored in the proof bundle, with the table xpath, the matching cell text and the numbers each check anchors on. The Table 1 methods footnote, which names the adjusted Cox models, is the methods quote for the four Table 1 checks. The Table 2 footnote names only generalized linear models, so no Table 2 row was sealed as a reproduction. One Table 2 row is sealed as a finding because its interval is impossible under any method.

All 41 printed ratio cells were run through the kernel. One fails: Table 2 Model 1 Age, which prints an odds ratio of 0.92 with the interval 0.92 to 0.77. Its lower bound is above its upper bound.

## Deterministic Forensic Verification

Rows run: 41 printed ratio cells (17 in Table 1, 24 in Table 2), all through the `log_ratio_ci_midpoint` kernel. Forty pass and one fails. Rows sealed: 5, of which four are Table 1 rows that reproduce and one is the failing Table 2 Model 1 Age row (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`).

Method. Each row was converted to the log scale only for the separate Wald comparison. The printed ratio, interval and p-value were entered in their printed form. The sealed checks use the table_ratio_and_subgroup kernel in log_ratio_ci_midpoint mode with decimals of 2 and the ratio kind declared as HR. That kernel tests whether the log-scale midpoint of the printed interval agrees with the printed ratio within rounding, and whether the printed interval and p-value agree on the significance decision at 0.05. It computes an implied Wald p-value from the printed interval but does not compare p-value magnitudes. The magnitude comparison in the table below was therefore computed separately. For each row the Wald p-value is 2 times the upper tail of the normal distribution at |ln ratio| divided by a standard error, which is (ln U − ln L) divided by 2 times 1.959964. The rounding range is a grid search over the half-unit rounding cube of the printed ratio and interval bounds, giving the minimum and maximum Wald p-value compatible with the printed figures. A printed p-value is treated as consistent when its own rounding interval overlaps that range. Printed values are the ratios, intervals and p-values. Derived values are the log transforms, the standard errors, the Wald p-values, the rounding ranges and the midpoints. No value was read off a figure image.

Sealed checks. Each sealed check is one printed ratio, interval and p-value triple. No two sealed checks reuse the same triple.

| Sealed check | Printed ratio (CI) p | Kernel-implied Wald p | Rounding range of Wald p | Kernel verdict |
|---|---|---|---|---|
| Table 1 Model 1, molBV Became-high | 0.84 (0.51–1.38) 0.49 | 0.4923 | [0.4717, 0.5129] | REPRODUCED_CLEAN |
| Table 1 Model 1, Smoking | 0.87 (0.66–1.14) 0.32 | 0.3179 | [0.2876, 0.3487] | REPRODUCED_CLEAN |
| Table 1 Model 2, molBV Sustained-high | 1.05 (0.57–1.90) 0.88 | 0.8738 | [0.8603, 0.8871] | REPRODUCED_CLEAN |
| Table 1 Model 3, IL-1β/IP-10 Sustained-low | 1.86 (1.19–2.90) 0.006 | 0.0063 | [0.0058, 0.0069] | REPRODUCED_CLEAN |

The finding. Table 2 Model 1 prints Age as 0.92 with a 95% interval of 0.92 to 0.77 and p = 0.33. A confidence interval cannot have a lower limit above its upper limit. Reversing the two limits does not repair the row: 0.77 to 0.92 has a log-scale midpoint of 0.842, and it would exclude 1 while the printed p is 0.33.

Kernel-passing row not sealed. Table 2 Model 4, Age, prints 0.86 (0.71–1.04) with p = 0.12. The kernel returns REPRODUCED_CLEAN, and the Wald p-value is 0.1214 with a rounding range of [0.0969, 0.1486]. It was not sealed because the Table 2 footnote names only generalized linear models and does not state the link function or the test.

Substantive count. Four sealed Table 1 checks reproduce, each a ratio, interval and p-value triple. Interval containment alone was not used as a reproduction.

Rows that sit near a threshold or outside rounding. The table below compares the magnitude of each printed p-value with a Wald p-value derived from its interval. No printed standard error or test statistic exists for these rows, and the paper does not name the test that produced the p-values, so rows beyond the rounding range depend on an unstated method and are not deterministic findings. All of them pass the interval kernel. The full list follows, with every row run and its status.

| Model | Row | HR (CI) p | Wald p | Rounding range of Wald p | Status |
|---|---|---|---|---|---|
| T1 M1 | Age | 1.07 (1.00–1.14) 0.063 | 0.0430 | [0.0198, 0.0787] | consistent with printed rounding; rounding range straddles 0.05 |
| T1 M1 | Smoking | 0.87 (0.66–1.14) 0.32 | 0.3179 | [0.2876, 0.3487] | consistent with printed rounding |
| T1 M1 | HPV16 | 1.04 (0.73–1.49) 0.82 | 0.8294 | [0.8062, 0.8522] | consistent with printed rounding |
| T1 M1 | molBV Became-high | 0.84 (0.51–1.38) 0.49 | 0.4923 | [0.4717, 0.5129] | consistent with printed rounding |
| T1 M1 | molBV Became-low | 0.55 (0.31–0.97) 0.039 | 0.0399 | [0.0336, 0.0470] | consistent with printed rounding |
| T1 M1 | molBV Sustained-high | 0.85 (0.56–1.28) 0.43 | 0.4409 | [0.4173, 0.4645] | consistent with printed rounding |
| T1 M2 | IL-1b/IP-10 Sustained-low | 1.87 (1.08–3.20) 0.027 | 0.0239 | [0.0225, 0.0253] | beyond rounding; significance decision at 0.05 unchanged |
| T1 M2 | Age | 1.05 (0.97–1.10) 0.21 | 0.1283 | [0.0706, 0.2028] | beyond rounding; significance decision at 0.05 unchanged; CI midpoint 1.033 vs HR 1.05 |
| T1 M2 | Smoking | 0.9 (0.64–1.30) 0.53 | 0.5600 | [0.5327, 0.5870] | consistent with printed rounding |
| T1 M2 | HPV16 | 0.97 (0.61–1.60) 0.91 | 0.9015 | [0.8835, 0.9190] | consistent with printed rounding |
| T1 M2 | molBV Became-high | 0.97 (0.52–1.80) 0.94 | 0.9234 | [0.9096, 0.9369] | consistent with printed rounding |
| T1 M2 | molBV Became-low | 0.38 (0.15–1.00) 0.051 | 0.0456 | [0.0387, 0.0533] | consistent with printed rounding; rounding range straddles 0.05 |
| T1 M2 | molBV Sustained-high | 1.05 (0.57–1.90) 0.88 | 0.8738 | [0.8603, 0.8871] | consistent with printed rounding |
| T1 M3 | IL-1b/IP-10 Sustained-low | 1.86 (1.19–2.90) 0.006 | 0.0063 | [0.0058, 0.0069] | consistent with printed rounding |
| T1 M3 | Age | 1.05 (0.98–1.10) 0.16 | 0.0978 | [0.0474, 0.1680] | consistent with printed rounding; rounding range straddles 0.05 |
| T1 M3 | Smoking | 0.9 (0.64–1.30) 0.53 | 0.5600 | [0.5327, 0.5870] | consistent with printed rounding |
| T1 M3 | HPV16 | 0.98 (0.61–1.60) 0.91 | 0.9345 | [0.9171, 0.9516] | beyond rounding; significance decision at 0.05 unchanged |
| T2 M1 | Smoking | 1.47 (0.66–3.23) 0.33 | 0.3416 | [0.3346, 0.3487] | consistent with printed rounding |
| T2 M1 | HPV16 | 1.26 (0.48–3.29) 0.63 | 0.6379 | [0.6300, 0.6457] | consistent with printed rounding |
| T2 M1 | molBV | 1.24 (1.02–1.55) 0.039 | 0.0439 | [0.0363, 0.0524] | consistent with printed rounding; rounding range straddles 0.05 |
| T2 M2 | IL-1b/IP-10 | 1.15 (0.92–1.46) 0.22 | 0.2355 | [0.2124, 0.2595] | consistent with printed rounding |
| T2 M2 | Age | 0.92 (0.77–1.10) 0.4 | 0.3595 | [0.3137, 0.4059] | consistent with printed rounding |
| T2 M2 | Smoking | 1.51 (0.67–3.36) 0.31 | 0.3164 | [0.3099, 0.3230] | consistent with printed rounding |
| T2 M2 | HPV16 | 1.27 (0.48–3.35) 0.67 | 0.6296 | [0.6219, 0.6374] | beyond rounding; significance decision at 0.05 unchanged |
| T2 M2 | molBV | 1.16 (0.92–1.48) 0.23 | 0.2210 | [0.1995, 0.2434] | consistent with printed rounding |
| T2 M3 | Age | 0.86 (0.71–1.03) 0.1 | 0.1120 | [0.0882, 0.1387] | consistent with printed rounding |
| T2 M3 | Smoking | 1.37 (0.59–3.14) 0.54 | 0.4604 | [0.4525, 0.4683] | beyond rounding; significance decision at 0.05 unchanged |
| T2 M3 | HPV16 | 1.62 (0.58–4.69) 0.44 | 0.3656 | [0.3603, 0.3709] | beyond rounding; significance decision at 0.05 unchanged |
| T2 M3 | molBV | 1.03 (0.81–1.31) 0.82 | 0.8095 | [0.7745, 0.8436] | consistent with printed rounding |
| T2 M3 | TNF-a/MIP-1b | 2.71 (1.46–5.61) 0.002 | 0.0037 | [0.0035, 0.0039] | beyond rounding; significance decision at 0.05 unchanged; CI midpoint 2.862 vs HR 2.71 |
| T2 M4 | IL-1b/IP-10 | 1.04 (0.80–1.34) 0.73 | 0.7657 | [0.7330, 0.7976] | consistent with printed rounding |
| T2 M4 | TNF-a/MIP-1b | 2.65 (1.39–5.58) 0.004 | 0.0060 | [0.0057, 0.0062] | beyond rounding; significance decision at 0.05 unchanged; CI midpoint 2.785 vs HR 2.65 |
| T2 M4 | Age | 0.86 (0.71–1.04) 0.12 | 0.1214 | [0.0969, 0.1486] | consistent with printed rounding |
| T2 M4 | Smoking | 1.39 (0.59–3.21) 0.53 | 0.4460 | [0.4384, 0.4537] | beyond rounding; significance decision at 0.05 unchanged |
| T2 M4 | HPV16 | 1.6 (0.57–4.65) 0.45 | 0.3801 | [0.3747, 0.3855] | beyond rounding; significance decision at 0.05 unchanged |
| T2 M4 | molBV | 1.01 (0.78–1.32) 0.92 | 0.9409 | [0.9099, 0.9709] | consistent with printed rounding |
| T2 M5 | Age | 0.86 (0.71–1.02) 0.08 | 0.1027 | [0.0797, 0.1288] | consistent with printed rounding |
| T2 M5 | Smoking | 1.35 (0.59–3.05) 0.56 | 0.4739 | [0.4658, 0.4821] | beyond rounding; significance decision at 0.05 unchanged |
| T2 M5 | HPV16 | 1.63 (0.58–4.70) 0.44 | 0.3600 | [0.3548, 0.3653] | beyond rounding; significance decision at 0.05 unchanged |
| T2 M5 | TNF-a/MIP-1b | 2.81 (1.62–5.42) 0.0007 | 0.0008 | [0.0008, 0.0008] | beyond rounding; significance decision at 0.05 unchanged; CI midpoint 2.963 vs HR 2.81 |

Table 2 Model 1 Age is the sealed finding described above and is not in this table. Model 2 prints the same covariate as 0.92 (0.77–1.10), so the Model 1 interval appears to contain a transcription slip in a single cell. The correct Model 1 interval cannot be determined from the printed cells.

Near the 0.05 threshold. Four rows have printed p-values or intervals close enough to the threshold that rounding decides the side. Table 1 Model 1 Age (p = 0.063, Wald p = 0.0430, rounding range [0.0198, 0.0787]) has an interval whose lower bound is printed as 1.00. Table 1 Model 2 molBV became-low (p = 0.051, Wald p = 0.0456, rounding range [0.0387, 0.0533]) has an interval whose upper bound is printed as 1.00. Table 1 Model 1 molBV became-low (p = 0.039, Wald p = 0.0399) and Table 2 Model 1 molBV (p = 0.039, Wald p = 0.0439) sit just below the threshold. Each of these rows is consistent with printed rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the failing row: the printed ratio and limits, the ordering test, and the same covariate as printed in Model 2.

The counterfactual for a row that is beyond rounding is the standard error that would reproduce the printed p-value exactly, given the printed ratio. It is |ln ratio| divided by the two-sided normal quantile for the printed p-value. Compared with the standard error derived from the printed interval, these are the values that would have reproduced the printed p-values. For the rows beyond rounding, the implied standard error ranges from 0.73 to 1.23 times the standard error derived from the printed interval. Examples, with derived and implied standard errors: Table 1 Model 2 Age, derived 0.0321 and implied 0.0389, a ratio of 1.21; Table 1 Model 3 HPV16, derived 0.2460 and implied 0.1787, a ratio of 0.73; Table 2 Model 5 Smoking, derived 0.4191 and implied 0.5149, a ratio of 1.23. These counterfactuals are computed, not asserted, and they show what would be needed, not what the authors did.

For the three TNF-α/MIP-1β rows in Table 2 whose intervals are asymmetric on the log scale, the counterfactual is different. The printed p-values would be reproduced by a Wald interval only if the intervals were centred on the ratio, and they are not. The log-scale midpoint of each interval sits about 0.05 above the printed ratio, which is beyond printed rounding. A likelihood-based interval is one common cause of this pattern, so the counterfactual is an interval method, not a different number.

## Falsification Checks & Alternative Explanations

The sealed finding was tested against the alternatives the kernel requires. Rounding cannot reverse the limits, which differ by 0.15. An asymmetric or likelihood-based interval still has its lower limit below its upper limit. Reversed printing of the two limits was also tested, and it conflicts with both the ratio and the p-value. The remaining explanation is a transcription slip in one cell, which the Model 2 row supports. That explanation accounts for the error and does not make the printed interval valid.

Alternative explanations for the rows beyond rounding were checked against the printed text and tables. First, the tests and interval methods are not named for Table 2 and not fully specified for Table 1. A likelihood-ratio or score test, or a profile-likelihood interval, would give p-values and intervals that differ from Wald values in the way several rows here do. The asymmetric TNF-α/MIP-1β intervals and the asymmetric Table 1 Model 2 Age interval fit this explanation, and they cannot be settled from printed values. Second, if the progression events in Table 2 are few, Wald p-values and symmetric intervals can differ from likelihood-based ones. The event counts are not printed in the tables, so this cannot be tested. Third, rounding explains the rows marked consistent with printed rounding, including the two straddling 0.05.

None of the rows beyond rounding changes the significance decision at 0.05. The Wald-implied side of 0.05 agrees with the printed side for every such row. They are reported here without a verdict because the test behind the printed p-values is not stated.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on one impossible interval in Table 2, for the age covariate in Model 1. It does not affect the immune-marker or molBV results. Four Table 1 ratio, interval and p-value triples reproduce. The audit does not assert that the models are correctly specified, that the covariate adjustments are complete, or that the analysis matches the protocol, because the audit had only printed values. No raw data, no event counts, no sample sizes for the regression models, and no supplementary material were available to the audit. The two tables were the only tables examined, and the three figures were not digitized. The sealed kernel checks confirm log-scale midpoint symmetry and agreement of the printed interval and p-value on the significance decision; they do not test p-value magnitude, which was compared separately against the printed interval as described in the verification section. The Table 2 estimator and its test are not named, so no Table 2 row was sealed as a reproduction.

The p-value differences and interval asymmetries listed in the table above depend on a test and interval method that the paper does not name. The report makes no claim about their cause.
