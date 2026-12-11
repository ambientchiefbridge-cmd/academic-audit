# Audit Report: Anxiety, depression, stress, fear and social support during COVID-19 pandemic among Jordanian healthcare workers.

- Work ID: `psyc-pmc7954309`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0247679`
- PMCID: `PMC7954309`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7954309` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7954309&retmode=xml` (SHA-256: `7695130e12be81e1da90730599ef40fced00546dfb2054c7ee5546b024aed822`)

The target is a cross-sectional online survey of 365 healthcare workers in Jordan, with data collected from August 16 to 23, 2020, as stated in the abstract. The instruments were the Fear of COVID-19 Scale (FCV-19S), the Depression, Anxiety and Stress Scale (DASS), and the Multidimensional Scale of Perceived Social Support (MSPSS). Results appear in six tables. Table 1 gives sociodemographic counts and chi-square p-values. Table 2 gives scale means and standard deviations. Tables 3 through 5 give independent-samples t-tests and one-way ANOVA results by demographic group. Table 6 gives an inter-correlation matrix. The canonical source is the PMC JATS XML cached for this run. All numbers below are either printed in that XML (labelled "printed"), computed by this audit from printed values (labelled "derived"), or computed by the deterministic kernel in `proof.json`. No value was read from a figure image. The three figures were not used.

## Audited Claims & Verbatim Quotes

The audited claims are the scale means in Table 2 and the inferential statistics in Tables 3 to 5. The methods section states the analysis approach in this verbatim sentence: "statistics approaches were used to identify differences in demographic variables; these approaches included independent samples t-tests and variations across demographic sub-groups." The text gives the FCV-19S total as "The total mean score for the FCV-19S was 23.64, (SD = 6.85)". Table 3 prints the t-statistic 3.644 for fear by gender with df 363 and p printed as "0.000". Table 3 prints t = 1.255 with p = 0.210 for social support by gender. Table 4 prints F = 4.799 with p = 0.001 for social support by age group. Table 5 prints F = 14.005 with p = 0.000 for depression by years of experience. The text does not name ANOVA; the ANOVA label comes from the table titles only.

## Deterministic Forensic Verification

Five checks were run and all five returned REPRODUCED_CLEAN.

1. GRIM check (`grim`) on the FCV-19S total mean. Inputs: n = 365, reported mean 23.64, two decimals, one item per score. The scale is an integer sum, so the mean times n must be near an integer. Integer totals 8627, 8628, 8629 and 8630 each round to 23.64 at two decimals (derived: 8627/365 = 23.6356, 8630/365 = 23.6438). The printed mean is therefore arithmetically possible.
2. t-test (`nhst`) for fear by gender: t = 3.644, df = 363, two-tailed, reported p below 0.0005. Recomputed two-tailed p = 0.000308 (derived), consistent with the printed "0.000".
3. t-test (`nhst`) for social support by gender: t = 1.255, df = 363, reported p = 0.210. Recomputed p = 0.2103 (derived). The rounding bound on t (1.2545 to 1.2555) gives p between 0.21011 and 0.21047, both of which round to 0.210.
4. F-test (`nhst`) for social support by age: F = 4.799, df 4 and 360, reported p = 0.001. Recomputed p = 0.00088 (derived), which rounds to 0.001.
5. F-test (`nhst`) for depression by years of experience: F = 14.005, df 2 and 362, reported p below 0.0005. Recomputed p = 1.4 x 10^-6 (derived).

The df values for Table 5 are read from the header cell "2.362" as 2 and 362, which matches three groups and N = 365. The tests use two-tailed p-values, which matches all five printed p-values.

Derived consistency observations, not counted as checks: the gender-weighted fear mean from Table 3 is (162 x 25.07 + 203 x 22.49) / 365 = 23.635 (derived). Using the female count of 202 printed in Table 3 instead gives 23.638. Both values sit at or near the printed 23.64. Subgroup means were also averaged by their printed group sizes (derived). The fear means by age group, experience group and marital status average to 23.636 to 23.637. The social-support means by gender and marital status average to 5.087 and 5.089. The social-support means by experience group average to 5.084. The social-support means by age group in Table 4 average to 4.967, which does not match the printed total of 5.09 (see the discrepancy list below).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed summary values to the recomputed statistics. The mechanism is arithmetic: each reported p-value is a function of its printed statistic and degrees of freedom, so a mismatch would appear only if one of those three printed numbers is wrong or the test was run differently from what is described.

Sensitivity for the rounding bounds: the GRIM check holds for any integer total from 8627 to 8630. The t-test checks hold across the full printed rounding interval for the statistic, with the p-values listed above.

One row does not reproduce at the printed precision and is reported here without being counted as a finding. In Table 3, the vacation-days row for depression prints t = 3.0158, df = 363 and p = 0.002. Recomputed two-tailed p is 0.00274 (derived), which rounds to 0.003 rather than 0.002. A printed p of 0.002 requires t between 3.0446 and 3.1991 (derived). The printed statistic is 0.03 below that range, so the difference is small but at the third decimal place of p.

## Falsification Checks & Alternative Explanations

Alternative explanation for the Table 3 row: the printed t may have been truncated or the p may have been taken from a different software default. Either would explain the gap, and neither is verifiable from the paper.

Alternative explanation for the Table 6 star markers: the printed stars follow n = 365 two-tailed tests. Recomputed p-values are 0.0066 for r = 0.142 (printed **), 0.0178 for r = 0.124 (printed *), and 0.0104 for r = 0.134 (printed *), all consistent with the printed markers (derived). The correlation matrix is positive definite, with smallest eigenvalue 0.064 (derived).

Discrepancies seen and not counted as defects:
- Female count: Table 1 prints 203 females, while Table 3 prints 202 females in its N line. Table 3 degrees of freedom (363) match N = 365.
- Table 6 footnote says "Correlation included only infertile participants," which conflicts with a sample of healthcare workers. The footnote may have been carried over from another source.
- Table 2 MSPSS: the three subscale means print as 5.17, 5.12 and 5.09, whose average is 5.13 (derived). The printed total is 5.09, and the total row repeats the friends subscale values exactly (5.09 and SD 1.18). The scoring rule is not stated.
- Table 4 social support: the five age-group means (4.37, 5.07, 5.37, 5.27, 5.36) with group sizes 117, 79, 88, 61 and 20 average to 4.967 (derived). The printed overall social-support mean is 5.09, and the gender and marital-status subgroup means in Table 3 average to 5.09 as well. Rounding of two-decimal means cannot account for a gap of 0.12.
- Scoring midpoints: the text states the per-item midpoint is 2.5, while the total-score midpoint is stated as 21. These two values imply different item ranges.

## Limitations & Scope of Verdict

This verdict covers only the internal arithmetic of the printed tables and the single methods sentence cited above. It does not assess the validity of the instruments, the sampling frame, or the causal interpretation in the discussion. The raw dataset is listed as supplementary file S1 (XLSX, `pone.0247679.s001.xlsx`). That file was not retrieved in this run, so no check on raw microdata was performed. The t-tests and F-tests were recomputed from the printed statistics and degrees of freedom, not from the underlying observations. The tests are reported without covariate adjustment, which matches the methods description of unadjusted independent-samples tests. The text does not name ANOVA, so the ANOVA reading rests on the table titles. The verdict is limited to the five checks listed above. Other tables and figures were not verified.
