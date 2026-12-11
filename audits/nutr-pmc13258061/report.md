# Audit Report: Sociodemographic Paradoxes and Enrollment Differences in In-Person Versus Online Recruitment to a Mobile Health Smoking Cessation Intervention for Food-Insecure Adults: Secondary Analysis of a Randomized Controlled Trial.

- Work ID: `nutr-pmc13258061`
- Track: `nutrition-epi`
- DOI: `10.2196/80530`
- PMCID: `PMC13258061`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc13258061` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13258061&retmode=xml` (SHA-256: `ddeb1b830d065061e25c8c079bfc70a2fbfb3df20dfb0972376416936c3e2da1`)

The target is a secondary analysis of a randomized smoking-cessation trial for adults experiencing food insecurity. It compares 502 enrolled participants recruited in person at food distribution events (March 2022 to February 2024, n=178) with participants recruited online through social-media and search advertising (February to June 2024, n=324). The analysis compares baseline characteristics by recruitment modality, screening and enrollment rates, and the contribution of recruitment modality to self-reported food insecurity in an exploratory regression.

The audit used the cached PMC JATS XML only. The CONSORT flow diagram (Figure 2), the food-insecurity figure (Figure 1) and the supplementary R code were not inspected, so no value in this report was read from a figure. Participant-level data are stated as available only on request, so every recomputation uses printed counts and printed summary statistics.

## Audited Claims & Verbatim Quotes

The audit covers the 2x2 comparisons of eligibility, enrollment and baseline characteristics (for example eligibility 457 of 575 online vs 361 of 480 in person, enrollment 324 of 457 vs 178 of 361, sex 250 of 324 vs 117 of 178, very high food insecurity 208 of 324 vs 66 of 178, and education beyond high school 225 of 324 vs 87 of 178). It also covers the regression F-tests, the R-squared values, and the Little's MCAR statistic. Each claim is tied to a `source_locator` in `proof.json`, and each locator was produced by `desk.py quote`.

## Deterministic Forensic Verification

Six `contingency` checks and four `nhst` checks were run. All ten reproduce at the printed precision.

1. Eligibility by recruitment modality: uncorrected chi-square 2.74 (printed 2.7), p 0.098 (printed P=.10).
2. Enrollment among eligible participants: chi-square 39.653 (printed 39.7), p 3.0e-10 (printed P<.001).
3. Enrollment among screened participants: chi-square 38.93 (printed 38.9), p 4.4e-10.
4. Female sex: chi-square 7.63 (printed 7.6), p 0.0057 (printed P=.006).
5. Very high food insecurity: chi-square 34.08 (printed 34.1), p 5.3e-9.
6. Education beyond high school: chi-square 20.66 (printed 20.7), p 5.5e-6.
7. Model 2 F(8,466)=10.29 with R2 0.150, implied p below 1e-12.
8. Model 1 F(7,467)=7.21, implied p 3.3e-8. Recomputed from R2 0.098 the statistic is 7.25, consistent within the printed R2 rounding.
9. Change in fit F(1,466)=28.86, implied p 1.2e-7. Recomputed from the printed R2 values the change statistic lies between about 27.9 and 29.1 under the rounding bounds, which contains 28.86.
10. Little's MCAR chi-square 52.9 on 32 degrees of freedom, implied p 0.0115, which rounds to the printed P=.01.

Derived values are the male and non-group counts (each the printed row total minus the printed count), the uncorrected and corrected chi-square statistics, and the odds-ratio point estimates. None of these values came from a figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path and the items recorded but not counted. The chi-square checks use integer counts, so the only rounding is the printed decimal of each statistic, and every printed chi-square in the checks reproduces to its printed decimal. Under the printed R2 rounding bounds the model 1 F ranges from 7.21 to 7.29, the model 2 F from 10.24 to 10.32, and the change F from 27.94 to 29.08, each containing the printed value.

The odds-ratio confidence intervals are the main sensitivity question. Woolf's log-transformation interval from the printed counts is narrower than the printed interval in every comparison I could recompute. For eligibility the printed interval is 0.95 to 1.72 and the Woolf interval from the counts is 0.96 to 1.71. For enrollment among eligible participants it is 1.86 to 3.38 printed and 1.88 to 3.34 from the counts. For very high food insecurity it is 2.05 to 4.53 printed and 2.08 to 4.45 from the counts. For Hispanic or Latino ethnicity the printed odds ratio is 0.25 (0.14 to 0.47), the counts give 0.258 (0.15 to 0.45). The Methods state that the odds-ratio intervals use the standard natural-logarithm formula, so these differences are not explained by the stated method.

## Falsification Checks & Alternative Explanations

Several discrepancies were found and are recorded without being counted.

First, the overall food-insecurity mean is printed as 3.9 (SD 2.2). From the two group means (3.0 in person, n=178; 4.5 online, n=324), the weighted mean is 3.968. Rounding each group mean by half a unit gives an overall range of 3.918 to 4.018. The printed 3.9 is consistent only at the lower edge of that range, when the in-person mean is near 2.95 to 3.04 and the online mean is near 4.45 to 4.50. This is recorded as tight rather than impossible.

Second, the text states that 28 of 39 significance tests were nominally significant, and that 3 became nonsignificant after Benjamini-Hochberg correction. Table 1 as printed contains 40 p-values, of which 29 are below .05. Applying Benjamini-Hochberg at q=0.05 to all 40 leaves 26 significant, and the three that fail are cigarette type, age at smoking initiation, and depressive symptoms. Those three match the text exactly. The printed count of 28 of 39 is reproduced if the food-insecurity score row, which is the primary comparison, is excluded. The Methods do not say this, so the count is recorded and not counted.

Third, the text says recruitment modality "accounted for approximately an additional 50% of the variability" in food insecurity. The printed change in R-squared is 0.053, which is 5.3 percentage points of total variance. Relative to the demographic-only R-squared of 0.098 it is a 54% increase. The sentence can be read as a relative increase, so it is recorded and not counted.

Fourth, the printed educational odds ratio of 2.37 recomputes to 2.377, which rounds to 2.38. The printed odds ratio for non-Hispanic White participants is 3.35, and the count gives 3.358. The depressive-symptom test (printed P=.04) reproduces at the central values (p 0.039), and its rounding range (0.025 to 0.061) contains the printed value. The HSI test (printed P=.01) gives a central p of 0.020 and a rounding range of 0.001 to 0.133, so the printed value lies inside the bounds but not at the central estimate. It is recorded as tight and not counted.

A further alternative explanation is that the odds-ratio intervals use a different formula from the one stated. This is the most likely explanation for the wider printed intervals, and it does not affect any printed p-value or chi-square statistic, which reproduce.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the ten checks listed above, and only for those checks. It is not a verdict on the randomized comparison of intervention arms, which the paper does not analyze, nor on the causal reading of recruitment modality. The authors describe the comparison as descriptive and the recruitment periods differ (2022 to 2024 in person, February to June 2024 online), which the paper acknowledges as a possible influence on the comparison. The participant-level data are available only on request, so the checks use printed summaries. The CONSORT and CONSORT-EHEALTH checklists, the supplementary R code and the figure images were not inspected. The unresolved items (the odds-ratio intervals, the food-insecurity mean at the rounding edge, the false-discovery-rate count, the "50%" wording and a few odds-ratio rounding differences) are listed in the falsification section and are not part of the verdict.
