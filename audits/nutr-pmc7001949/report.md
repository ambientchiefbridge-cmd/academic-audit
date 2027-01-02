# Audit Report: iCARE: An R package to build, validate and apply absolute risk models.

- Work ID: `nutr-pmc7001949`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0228198`
- PMCID: `PMC7001949`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7001949` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7001949&retmode=xml` (SHA-256: `2287a686306e1c6eab8aec7e0e887727e60406a435a34cffdf2784f5878039c4`)

The target is a software report for the iCARE R package, which builds, validates and applies absolute-risk models from a relative-risk model, an age-specific incidence rate and a reference distribution of risk factors. The cached source is the PMC JATS full text. It contains two tables: Table 1 is a feature matrix comparing existing R packages with check and cross marks, and Table 2 lists the classical risk factors with their variable names, types and category cut-points. Neither table prints counts, percentages or test statistics. The text contains a worked validation example whose program output is printed in a monospace block. That block holds the statistics audited here: a Hosmer-Lemeshow goodness-of-fit chi-square for absolute risk, a goodness-of-fit chi-square for relative risk, an area under the curve with its interval, and an expected-to-observed ratio with its interval.

Two figures are present, and their images were not read numerically. The article lists one supporting archive, S1 Data (ZIP), which was not downloaded. The linked code repository was not retrieved. The automated pre-screen flagged no retraction or prior public scrutiny, and the version metadata lists a preprint DOI. The reference retraction lookup returned an HTTP 429 response and did not complete, so the retraction status of cited references was not checked.

## Audited Claims & Verbatim Quotes

The worked-example output is quoted as printed. The absolute-risk goodness-of-fit line reads "Chisquare = 25.925, df = 10, p-value = 0.003843". The relative-risk line reads "Chisquare = 35.528, df = 9, p-value = 4.807e-05". The overall ratio reads "Estimate: 0.967" with "95% CI: (0.908,1.03)". The area under the curve reads "Estimate of AUC: 0.587" with "95% CI of AUC: (0.568,0.605)". The study size reads "Number of cases: 1251".

The Methods text states the degrees of freedom. It reads "The above HL statistic approximately follows a chisquare distribution with C degrees of freedom", and it defines "C = 10 for deciles". The relative-risk test is stated to follow a chi-square distribution "with (C - 1) degrees of freedom".

The simulated example states that "on average women of age 50 years have a 9.6% chance of being diagnosed with breast cancer before age 80", with the 72-SNP model ranging "from a minimum risk of 5.75% to a maximum risk of 15.88%".

## Deterministic Forensic Verification

Three printed statistics were run through the kernel, and all three reproduced. The rows run were 3, the rows passed were 3, and the checks sealed were 3.

The absolute-risk Hosmer-Lemeshow statistic, chi-square 25.925 with 10 degrees of freedom, gives an upper-tail probability of 0.0038424. Across the printed rounding of the chi-square (plus or minus 0.0005), the probability lies between 0.0038417 and 0.0038431, which contains the printed 0.003843. The kernel reports the printed value as consistent.

The relative-risk calibration statistic, chi-square 35.528 with 9 degrees of freedom, gives 4.8066e-05. Across the printed rounding of the chi-square, the probability lies between 4.8057e-05 and 4.8076e-05, which contains the printed 4.807e-05. The kernel reports the printed value as consistent.

The overall expected-to-observed ratio of 0.967, with limits 0.908 and 1.03, was tested on the log scale. The geometric midpoint of the limits is 0.9671, which rounds to 0.967. The arithmetic midpoint is 0.9690. The interval width is 0.122, which is wider than the 0.05 threshold, so the midpoint test is not limited to the interval edges. The paper does not name an exact, profile or bootstrap interval, so the midpoint test was applicable. Both midpoints pass the kernel's tolerance, but the geometric midpoint matches the printed ratio more closely, and the interval is consistent with a log-scale construction.

The area under the curve, 0.587 with limits 0.568 and 0.605, was not sealed. The estimator is inverse-probability weighted for the nested case-control sample, and its variance formula in the Appendix needs the weights and sample counts, which are not printed. The printed midpoint is 0.5865, and the distances to the limits are 0.019 below and 0.018 above. Those values are consistent with a near-symmetric interval, but they do not test the interval.

The simulated risk percentages, 9.6 percent and 5.75 to 15.88 percent, were not recomputed. They depend on the package's reference incidence table, the 72-SNP table and a simulated cohort, none of which were downloaded.

The study-size line, 5285 subjects with 1251 cases, has no second printed figure to reconcile. The case share is 23.7 percent, but the paper does not print that share, so it is not compared.

The Table 1 feature matrix and the Table 2 variable definitions contain no counts, percentages or test statistics, and were recorded as explained rather than tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The two goodness-of-fit p values depend on the degrees of freedom. Using the degrees of freedom the paper states (10 for absolute risk and 9 for relative risk), both printed p values are reproduced. Changing the absolute-risk degrees of freedom to 8, the classic Hosmer-Lemeshow convention of C minus 2, gives 0.0010818, which does not match the printed 0.003843. Changing the relative-risk degrees of freedom to 10 gives 1.0143e-04, which does not match the printed 4.807e-05. The printed values therefore identify the degrees of freedom used, and the stated convention is the one that reproduces.

For the ratio, the geometric midpoint of the printed limits reproduces the printed 0.967 to three decimals. The arithmetic midpoint of 0.9690 differs by 0.002, so the printed value fits a log-scale construction more closely than an arithmetic one.

The area-under-the-curve interval would need the inverse-probability weights and the nested-sample counts to be recomputed, and those are not printed. No sensitivity bound was computed for it.

## Falsification Checks & Alternative Explanations

The absolute-risk test could have used a different degrees-of-freedom convention. The Methods text states C degrees of freedom, and the printed p value matches that convention. The classic alternative of C minus 2 does not reproduce the printed value, so it is not a benign explanation of this output.

The relative-risk test could have used C degrees of freedom instead of C minus 1. The Methods text states C minus 1, and the printed p value matches. The alternative C gives a different p value and is ruled out by the printed value.

The ratio's interval method is not named. Two readings were tested, the geometric and arithmetic midpoints. The geometric reading matches to the printed precision, and the arithmetic reading differs by 0.002. Neither reading produces a kernel failure. If the paper named an exact or bootstrap interval, the midpoint test would not apply, but it names none.

The worked-example output was taken from the cached full text, and it was not re-run. Its inputs (the 5285-subject nested sample) were not available, so the chi-square statistics were not recomputed from the underlying counts. The kernel tested the printed statistics against their own printed degrees of freedom and p values only.

The area under the curve and the simulated percentages are not sealed. Their failure to recompute is a limit on what could be tested, not a discrepancy between printed values.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies to the three printed statistics of the worked example: two chi-square goodness-of-fit p values and one expected-to-observed ratio interval. It does not extend to the package code, the figures, the simulated percentages, the area-under-the-curve interval, or the supporting archive.

The supporting archive S1 Data (ZIP) was not downloaded, so its contents were not checked. The linked code repository was not retrieved, so the implementation was not compared with the text. The figure images were not read numerically.

The source of the statistics is the cached JATS full text, and the degrees of freedom are those the output prints. Neither was independently re-derived from the underlying data.

The reference retraction lookup returned an HTTP 429 response and did not complete, so cited works were not checked for retraction or correction. The automated pre-screen flagged no prior scrutiny.
