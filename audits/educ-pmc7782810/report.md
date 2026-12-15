# Audit Report: Common health conditions in childhood and adolescence, school absence, and educational attainment: Mendelian randomization study

- Work ID: `educ-pmc7782810`
- Track: `education-policy`
- DOI: `10.1038/s41539-020-00080-6`
- PMCID: `PMC7782810`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

The target is a Mendelian randomization study in NPJ Science of Learning, with analytic sample N = 6113 (printed in the Table 1 header). The canonical source is the PMC JATS XML record, source anchor `pmc_pmc7782810` (`jats_xml`), whose SHA-256 is recorded in `source_snapshot.json`. The Methods state that linear regression was used, that all analyses clustered standard errors by school, and that all hypothesis tests were two-sided. The mediation analyses in Table 3 were run with the paramed package. The supplementary file and the GitHub repository listed in the precheck were not used.

## Audited Claims & Verbatim Quotes

The audited claim is that each pathway estimate in Table 3 has a 95% confidence interval and a p-value that are consistent with one another under a two-sided test. Five pathway estimates were selected from Table 3 to cover different exposures, pathways and ages. The source locators are verbatim table rows, for example the migraine row "Migraines at 10 10 Direct -1.84 -10.95 7.26 0.69 71.97 Indirect -4.73 -8.28 -1.19 0.01 Total -6.58 -16.11", and the methods sentence "All analyses clustered standard errors by school. All hypothesis tests were two-sided." is the methods anchor for each check. Each row was extracted with `desk.py quote` and the locator recorded in `proof.json`.

## Deterministic Forensic Verification

For each estimate, the standard error was derived from the printed interval as (upper minus lower) divided by 2 x 1.959964. The two-sided normal p-value was then computed from the printed estimate and that standard error. Rounding bounds were computed by perturbing each printed estimate and limit by plus or minus 0.005 (the half-unit of the two-decimal printing) and taking the minimum and maximum of the resulting p-values.

- chk-1, migraines at age 10, indirect pathway (printed estimate -4.73, interval -8.28 to -1.19, printed p 0.01): derived standard error 1.8087, derived z -2.615, derived p 0.00892, rounding range 0.00875 to 0.00909. The printed value lies inside the range.
- chk-2, BMI z-score at age 10, total effect (printed -2.30, interval -4.42 to -0.18, printed p 0.03): derived standard error 1.0817, derived z -2.126, derived p 0.03347, rounding range 0.03268 to 0.03428.
- chk-3, asthma in past 12 months at age 13, total effect (printed -1.27, interval -7.87 to 5.32, printed p 0.71): derived standard error 3.3649, derived z -0.377, derived p 0.70585, rounding range 0.70454 to 0.70717.
- chk-4, MFQ depressive symptoms at age 10, indirect pathway (printed -1.84, interval -3.02 to -0.67, printed p 0.002): derived standard error 0.5995, derived z -3.069, derived p 0.00215, rounding range 0.00200 to 0.00230.
- chk-5, BMI z-score at age 13, direct pathway (printed -2.71, interval -4.78 to -0.65, printed p 0.01): derived standard error 1.0536, derived z -2.572, derived p 0.01011, rounding range 0.00979 to 0.01043.

All five printed p-values fall inside their derived rounding ranges. These five checks are the substantive checks for the REPRODUCED_CLEAN verdict.

Other values were recomputed and found consistent. For every Table 3 row, direct plus indirect equals the total to within 0.01 (derived). The arithmetic midpoints of the printed Table 2 and Table 4 intervals lie within 0.005 of the printed estimates. These observations are not entered as checks, because interval containment and midpoint symmetry alone do not test a reported statistic.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the identity between an interval and a p-value under a normal approximation. If the printed p-value is a two-sided test of the same estimate, the standard error implied by the interval determines it. Under the tolerance that a row flags only when derived and printed values differ by more than 2 x half-unit, the derived p-values differ from the printed values by 0.0011, 0.0035, 0.0042, 0.00015 and 0.0001 for chk-1 to chk-5, against thresholds of 0.01 for the two-decimal p-values and 0.001 for the p = 0.002 row (derived). None of the five rows flags.

The normal reference was used throughout. The paper does not print degrees of freedom for the clustered-by-school models in Table 3, so a t-based reference was not tested and the p-values are reported under the normal approximation only.

## Falsification Checks & Alternative Explanations

Three alternative explanations were considered for the discrepancies in the other sections of the paper.

First, the Table 2 and Table 3 total effects share identical point estimates for six exposures at age 10 (for example BMI z-score -2.30 and asthma 2.06), but their intervals differ. For BMI at age 10 Table 2 prints -4.11 to -0.49, while Table 3 prints -4.42 to -0.18 for the total effect. The table notes and the Methods do not state whether the two tables use the same variance estimator or the same analysis sample, so the difference was not counted. A different variance estimator in the paramed mediation models, or a different analytic sample, would each account for it.

Second, in Table 5 the weighted mode p-value for asthma (outcome: years of schooling) is printed as 0.396. The derived normal p-value is 0.353, and the range implied by the printed rounding of the estimate and standard error is 0.317 to 0.389, so the printed value lies outside by about 0.007. The significance decision is unchanged, because both values are above 0.05. This is a p mismatch that does not change the significance decision, and it was not counted.

Third, the MR-Egger p-value for asthma in Table 5 is printed as 0.313. The derived normal p-value is 0.269, while a Student t distribution with 6 degrees of freedom (eight SNPs minus two) gives 0.311. The printed value matches under the t reference, which the paper does not state. This is a p that matches under a different distribution, and it was not counted.

## Limitations & Scope of Verdict

The verdict covers the five Table 3 pathway checks listed above. The Table 1 descriptive values were not recomputed, because only percentages are printed for the categorical variables and no counts are available. Tables 2, 4 and 5 were not re-estimated; their values were checked only at the level of interval midpoints and of the Table 5 p-values noted above. The mediation results depend on the paramed model, which was not reproduced. The verdict does not address the validity of the instruments, the Mendelian randomization assumptions, or the choice of covariates.
