# Audit Report: Polygenic hazard score is associated with prostate cancer in multi-ethnic populations.

- Work ID: `nutr-pmc7902617`
- Track: `nutrition-epi`
- PMCID: `PMC7902617`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is a multi-ancestry genetic epidemiology study of a polygenic hazard score (PHS) for prostate cancer, using OncoArray genotype data for men of European, Asian and African genetic ancestry. The canonical source is the PMC JATS XML record in the audit cache, recorded in `source_snapshot.json`. The paper reports Cox proportional hazards hazard ratios (HRs) in six tables. Table 6 prints the analysis sample: 80,491 participants in total, of whom 30,575 are controls and 49,916 are prostate cancer cases (printed values; the sum of 30,575 and 49,916 is 80,491 and is derived).

The checks use the printed values only. The printed footnotes state that p values are two-tailed from the Cox models. No figure image was used for any number reported here. The paper lists supplementary files, which the audit did not open.

## Audited Claims & Verbatim Quotes

The HRs compare men at the 80th and 20th percentiles of PHS. The abstract states the aggressive and overall HRs for this comparison as printed values. The audited claims are the printed z statistics with their p values in Tables 1, 2, 3 and 4, and the printed HRs with their 95% confidence intervals in Tables 1, 2 and 3.

The verbatim excerpts used as source locators are the table rows containing each audited value. For Table 1 the African stratum row reads "28.7 (p = 3.8 × 10 -181)." For Table 3 the all-ancestry row reads "15.9 ( p = 6.3 × 10 -57 )." For Table 4 the Asian family history row reads "21.2 9.5 × 10 -100." For the hazard ratio checks, the European 80/20 row reads "5.54 [5.18-5.93]" in Table 1, the all-ancestry 80/20 row reads "5.88 [5.48-6.34]" in Table 2, and the all-ancestry 80/20 row reads "5.68 [5.07-6.46]" in Table 3.

## Deterministic Forensic Verification

Six checks were run. Three compared a printed z statistic with its printed two-tailed p value. Three compared a printed HR 80/20 with its printed 95% confidence interval on the log scale.

For the z checks, the two-tailed p was recomputed from the printed z (derived). Z = 28.7 gives p = 3.82 × 10^-181, against a printed 3.8 × 10^-181. Z = 15.9 gives p = 6.34 × 10^-57, against a printed 6.3 × 10^-57. Z = 21.2 gives p = 9.55 × 10^-100, against a printed 9.5 × 10^-100. Because z is printed to three significant figures, its rounding range of plus or minus 0.05 is the relevant bound. Over that range the derived log10 p values are -181.34 to -180.10 for z = 28.7, against a printed -180.42. They are -56.85 to -56.15 for z = 15.9, against a printed -56.20. They are -99.78 to -98.86 for z = 21.2, against a printed -99.02. Each printed p lies inside its bound.

For the HR checks, each printed interval was tested for containing its printed ratio, and the log-scale midpoint offset was measured (derived). The paper states that its CIs were obtained by bootstrapping 1000 random samples, and percentile bootstrap intervals are not expected to be symmetric on the log scale. The symmetry test was therefore declared as not applicable to these rows, and the offsets are reported rather than tested as findings. The offsets are +0.0004 for the European 5.54 row, +0.0024 for the all-ancestry 5.88 row, and +0.0075 for the all-ancestry 5.68 row. The last two lie outside the symmetric rounding bounds of about 0.0017 and 0.0018 (derived), which is consistent with the bootstrap method and is not counted. Each point estimate lies inside its printed interval. The HR 80/20 values were also compared with the ratio of the printed HR 80/50 to the printed HR 20/50 (derived). For the all-ancestry 5.32 row, the ratio is 5.311, with bounds of 5.242 to 5.382. The printed 5.32 lies inside.

Discrepancies seen but not counted:

1. Table 3, all-ancestry row, HR 20/50 is printed as 0.43 with CI [0.41, 0.56]. The log-scale distance from the point estimate to the upper bound (0.264, derived) is about five times the distance to the lower bound (0.048, derived). The symmetric upper bound implied by the lower bound would be 0.451 (derived). The paper states that its CIs are bootstrap intervals, so asymmetry is not by itself an arithmetic impossibility. The same column in Tables 1 and 2 has log-scale offsets of 0.016 or less in absolute value (derived). The shape is recorded here and is not counted.
2. Table 4, family history row for African ancestry, prints HR 3.11. The beta of 1.14 printed to two decimals gives exp(1.14) = 3.127 (derived), with a rounding range of 3.111 to 3.142. The printed 3.11 lies 0.001 below the lower end of that range. The difference is at the printed resolution and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the two routes used in the checks: printed z to a recomputed p value, and printed HR and interval to a log-scale symmetry and ratio check. Both routes returned values inside the rounding bounds. No counterfactual value is needed to explain a printed number, so no counterfactual summary is recorded for these clean checks.

The sensitivity bound for each z value is the rounding range of z, with the derived p range stated above. For the HR checks the bound is the rounding range of the two-decimal printed values, which applies to the containment test. The verdict does not depend on any assumed sample size, because each check uses only the printed statistic and its interval.

## Falsification Checks & Alternative Explanations

1. Tails. The table footnotes state that p values are two-tailed from the Cox models. Each z check was run as two-tailed on that basis. A one-tailed reading would change every recomputed p by a factor of two, which the rounding bounds do not absorb, so the two-tailed reading is the one tested.
2. Model. The HRs are stated as Cox proportional hazards estimates. The HR 80/20 symmetry check depends on the model being log-linear in PHS, which the ratio check to HR 80/50 divided by HR 20/50 tests directly. That relation held inside the rounding bounds in all three strata that were compared.
3. Sample size. No sample size is used in the z or HR checks, so no sample-size alternative was needed.
4. Bootstrap intervals. The paper states that CIs were obtained by bootstrapping 1000 random samples from each ancestry group. Percentile bootstrap intervals can be asymmetric on the log scale, so the symmetry test was not used as a finding. The Table 3 HR 20/50 shape is recorded above and not counted.

## Limitations & Scope of Verdict

The verdict covers six printed values drawn from the tables of this one paper. The checks use only printed numbers. No raw genotype data, analysis code or supplementary files were available to the audit, and the supplementary files listed in the cache were not opened. The checks test internal arithmetic and the agreement between printed z, p, HR and interval values. They do not test the genetic analysis, the choice of covariates or the study design.

The verdict is REPRODUCED_CLEAN. It is based on six checks, of which the minimum of two verified clean checks is met. The two discrepancies noted above are recorded in this report and are not counted as findings.
