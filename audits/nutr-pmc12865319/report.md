# Audit Report: Plasma and neuroimaging biomarkers of small vessel disease and Alzheimer's disease in a diverse cohort: MESA

- Work ID: `nutr-pmc12865319`
- Track: `nutrition-epi`
- DOI: `10.1002/alz.71131`
- PMCID: `PMC12865319`
- Journal: Alzheimer's & Dementia

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of 251 Wake Forest site participants in the Multi-Ethnic Study of Atherosclerosis (MESA), Exam 6, relating plasma Alzheimer's disease biomarkers to cerebral small vessel disease and amyloid PET measures. The canonical source is the PMC JATS record `pmc_pmc12865319`, hashed in the scaffold source snapshot. The article's cognitive groups are cognitively unimpaired (CU), mild cognitive impairment (MCI) and probable dementia. Table 1 reports the group counts as 172, 69 and 10, which sum to the 251 participants named in the Results. The article also cites a clinical trial registration, NCT04908358, but only in the author disclosures, where it is attached to a different study on which an author serves as a data safety monitoring board member. That record was not treated as a registration of this analysis.

The article contains five tables. Table 1 is a baseline table with counts, percentages, means and standard deviations by cognitive group. Tables 2 through 5 give odds ratios, unstandardized coefficients and standard errors from adjusted models, with confidence intervals and p-values. Every number in this bundle is either printed in the article or marked as derived. No figure image was examined.

## Audited Claims & Verbatim Quotes

The Table 1 gender row is quoted as "Women 100 58% 34 49% 10 * 100% 0.009" and continues "Men 72 42% 35 51% 0 0%". The table header gives the group denominators of 172 for CU, 69 for MCI and 10 for dementia, and the Results state that the analysis covers "the 251 participants in the present study".

The Statistical analysis section states: "Chi‐squared and ANOVA tests were used to examine differences in baseline demographics by cognitive classification." Table 2 reports, for the GFAP row, "3.842 (1.539, 9.591) 0.004" for dementia versus CU and "3.247 (1.262, 8.352) 0.015" for dementia versus MCI. The P‐tau231 row reports "2.223 (1.103, 4.479) 0.025" for dementia versus CU. The Statistical analysis section also states: "Model significance is primarily reported at an exploratory p < 0.05 threshold".

## Deterministic Forensic Verification

Three checks were run and each reproduced its printed value.

Check chk-1 is a chi-squared test of the gender distribution in Table 1 across the three cognitive groups. The 2 by 3 table of women and men by group was entered as 100, 34 and 10 for women and 72, 35 and 0 for men. The verifier recomputed the margins: group totals of 172, 69 and 10 (derived, from the cells) match the printed denominators, and the grand total of 251 matches the stated sample. The uncorrected chi-squared statistic is 9.321 on 2 degrees of freedom (derived), with p of 0.00947 (derived), which rounds to the printed 0.009. The printed percentages reproduce: 100 of 172 is 58.1 percent, 72 of 172 is 41.9 percent, 34 of 69 is 49.3 percent and 35 of 69 is 50.7 percent (all derived), matching the printed 58, 42, 49 and 51 after rounding.

Check chk-2 tests the GFAP dementia-versus-CU odds ratio. The geometric midpoint of the printed confidence interval, the square root of 1.539 times 9.591 (derived), is 3.842, which equals the printed odds ratio. The Wald p-value implied by the interval on the log scale is 0.0039 (derived), and the envelope from the three-decimal rounding of the interval endpoints is 0.0039 to 0.0039 (derived). The printed 0.004 agrees, and the interval excludes 1, consistent with a p-value below 0.05.

Check chk-3 tests the P-tau231 dementia-versus-CU odds ratio in the same way. The geometric midpoint is 2.223 (derived), matching the printed 2.223. The implied Wald p-value is 0.0254 (derived), with an envelope of 0.0254 to 0.0255 (derived), which rounds to the printed 0.025.

Several further recomputations were run and are not counted as checks. Tables 3 and 4 give unstandardized coefficients with standard errors and p-values. Each printed p-value falls within the interval produced by a z-test on the printed coefficient and standard error, allowing for the rounding of both. Every Table 2, 4 and 5 odds ratio, with its confidence interval, was checked the same way, and each printed p-value lies inside its rounding envelope. Sample sizes also reconcile: the Table 2 counts of 167 CU, 66 MCI and 10 dementia sum to 243 (derived), which equals 251 minus the 8 participants the footnote excludes for missing plasma data.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram separates the three verified paths. The categorical path tests the Table 1 gender distribution with a chi-squared statistic. The two odds ratio paths test the printed confidence intervals on the log scale. A change in one printed count changes the derived group total, and the printed total would expose it, so the count arithmetic is a direct sensitivity test.

For the gender test, the uncorrected p-value of 0.00947 (derived) would cross the 0.05 threshold only if the chi-squared statistic fell to about 5.99 (derived), which is far below the derived statistic of 9.321. The printed 0.009 and the derived 0.00947 are both well below that boundary, so the decision at 0.05 does not depend on rounding. For the two odds ratio checks, the rounding envelope on each printed p-value is narrower than the distance to 0.05, so the significance decision is also insensitive to the rounding of the printed interval.

The article's false discovery rate statement, that all p-values below 0.023 are significant after correction, cannot be recomputed here. The article does not list the family of tests the correction applies to, so the critical value is not reproduced by this bundle.

## Falsification Checks & Alternative Explanations

The required methods quote for every check is recorded. For chk-1, the alternative that the printed p-value came from a different test was considered. The uncorrected chi-squared p-value reproduces the printed value, so no alternative test is needed to explain it. For chk-2 and chk-3, the alternative that the printed p-value reflects a different reference category was considered. The printed odds ratios and p-values are both reported for dementia versus CU, and the interval midpoint matches the printed odds ratio, so the reference category is consistent with the printed values.

Several Table 1 p-values were not reproduced by the chi-squared test the article names, and these are recorded below as discrepancies that were not counted. The race row, with printed p of 0.022, gives a recomputed chi-squared p of 0.0413 (derived). The APOE row, with printed p of 0.021, gives 0.0159 (derived). The microbleed presence row, printed 0.681, gives 0.477 (derived). The lacune row, printed 0.193, gives 0.322 (derived). The microbleed count row, printed 0.325, gives 0.141 (derived). In each case the recomputed and printed p-values fall on the same side of 0.05, so no significance decision changes. Several of these tables also have small expected counts, with a smallest expected count of 1.41 for the microbleed count table, so an exact test would be an alternative explanation the article does not name. These are not counted because no decision flips.

The microbleed count and lacune rows use a mild cognitive impairment denominator of 67 (derived sum of the printed cells), whereas the microbleed presence row sums to 65. Each row reproduces its printed percentages with its own denominator, so this is recorded as an unexplained denominator difference and not counted.

## Limitations & Scope of Verdict

The verdict covers three printed checks: one contingency table and two odds ratio intervals. It does not cover the continuous-variable p-values in Table 1, which are ANOVA results that cannot be recomputed from the printed means and standard deviations without the within-group variance decomposition the article does not print. It also does not cover the false discovery rate family, the adjusted model specifications, the missing-data handling beyond the footnote, or the supplementary tables and files, which were not available to this bundle. The registration NCT04908358 is not treated as a claim of this study, and the registry was not compared with the analysis. The scaffold track of nutrition-epi is kept as found.
