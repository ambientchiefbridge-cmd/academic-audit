# Audit Report: Associations between digital media use and brain surface structural measures in preschool-aged children

- Work ID: `educ-pmc9645312`
- Track: `education-policy`
- DOI: `10.1038/s41598-022-20922-0`
- PMCID: `PMC9645312`
- Journal: Scientific Reports (2022)

## Target Work & Canonical Source Anchors

- `pmc_pmc9645312` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9645312&retmode=xml` (SHA-256: `b1048872dcbf693587186dc3d5fd7bba00c436b5ca2d484945b11a3bece986dd`)

The article reports a cross-sectional MRI study of 52 healthy children aged 3 to 5 years. It relates a parent-report screen-use composite (ScreenQ) to cortical thickness (CT) and sulcal depth (SD), with whole-brain and region-of-interest analyses. The cached JATS XML is the audited source. Supplementary files are not part of the cache. Table 1 gives the demographic counts that anchor the sample, and Tables 2 to 5 give the cluster and region results.

## Audited Claims & Verbatim Quotes

The audited claims are the sample counts and percentages in Table 1 (child age groups, child sex, household income, poverty status and maternal education), and the reported Pearson correlation between ScreenQ and maternal education. Each quote was obtained with `routine.py desk quote` against the cached XML, and the Table 1 header quote states the total N of 52. The verbatim locators are stored in `proof.json`.

The text states that ScreenQ scores were negatively associated with maternal education (Pearson r = - 0.41, p < 0.001). That sentence is quoted from the Results section and is sealed as a separate check (see below). The Table 1 quotes cover the total row, the age and sex rows, the income rows, the poverty rows and the maternal education rows.

## Deterministic Forensic Verification

Rows run: 6 sealed checks. Five contingency checks return REPRODUCED_CLEAN, and one nhst check returns MINOR_NHST_DRIFT.

1. `chk-t1-child-age-percent`: 15, 23 and 14 children in the 36+, 48+ and 60+ month groups out of 52. The printed 29%, 44% and 27% reproduce at zero decimals (derived 28.8, 44.2 and 26.9).
2. `chk-t1-child-gender-percent`: 23 male and 29 female children out of 52. The printed 44% and 56% reproduce (derived 44.2 and 55.8).
3. `chk-t1-income-percent`: five household income bands of 7, 9, 15, 11 and 10, out of 52. The printed 13, 17, 29, 21 and 19 percent reproduce, and the counts sum to 52.
4. `chk-t1-maternal-education-percent`: four education categories of 4, 9, 22 and 17, out of 52. The printed 8, 17, 42 and 33 percent reproduce, and the counts sum to 52.
5. `chk-t1-poverty-percent`: 9 children at or under the poverty threshold and 43 above, out of 52. The printed 17% and 83% reproduce.

6. `chk-r-screenq-maternal-education` (`nhst`, r-test): for r = -0.41 with n = 52, the t statistic is about -3.18 on 50 degrees of freedom (derived), giving a two-tailed p of about 0.0025 (derived). The printed bound is p < 0.001, so it does not follow from the printed statistic. Rounding of r does not close the gap: r = -0.415 gives p = 0.0022. The result stays significant at 0.05.

The kernel input uses the size of r, 0.41, because the source prints a space between the minus sign and the number. A two-tailed p does not depend on the sign.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a count of 52, one child moves a percentage by about 1.9 points, so the one-decimal and zero-decimal printed values fix each count uniquely in every Table 1 block. The sealed checks would therefore flag a shifted count. The correlation is more sensitive to its stated sample size. With n = 52 the p-value is about 0.0025. For p to fall below 0.001 at r = -0.41, the sample would have to be larger, at least 62 children (derived). Using all 58 children who completed MRI would still give p = 0.0014. The printed N of 52 is the value the paper reports, so the bound and the sample size do not agree.

The Table 4 and Table 5 p-FDR values depend on a correction applied across regions, and the raw p-values are not printed. The FDR-adjusted values therefore cannot be recomputed. The same applies to the Cohen's d values, which the Methods do not derive for a continuous predictor. These rows are listed as inconclusive in the inventory rather than sealed.

## Falsification Checks & Alternative Explanations

The Methods describe a two-sided FDR correction at thresholds of 0.05 and 0.10. The text labels several results as marginal at p-FDR < 0.10 and others as significant at p-FDR < 0.05. Each Table 2 to Table 5 significance label was checked against those thresholds by hand, and each label matches the printed p-FDR value. Table 4 and Table 5 asterisks are consistent with the 0.05 threshold in both hemispheres and both covariate sets.

The Methods state an eligibility range of 36 to 52 months. Table 1 places 14 children (27%) in a 60-month or older group, and the text gives an age range of 37 to 63 months with a mean of 52.7 months. A mean of 52.7 cannot arise if every value lies between 36 and 52 months, so the eligibility statement and the reported sample are inconsistent. This is a logic inconsistency and has no numeric kernel mode, so it is reported here and not sealed.

The Results text cites Fig. 1B both for the CT result with maternal education and for the SD result controlling for sex and age. Table 3 cites Figs. 2A and 2B for the SD results. This is a figure-reference inconsistency, and it does not change any printed number.

Alternative explanations for the sample counts are limited. The counts sum to the printed N in every Table 1 block, so no simple arithmetic slip explains the percentages. For the correlation bound, a one-tailed test was tried: it gives p = 0.0013 (0.0011 at r = -0.415), still above 0.001. A different test, such as a rank-based one, would not fit the text, which names Pearson r.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED at tier 2 for the printed p bound on the maternal-education correlation. It does not affect the headline: the correlation remains significant, and the cortical results do not use it. The verdict does not cover the eligibility inconsistency, the figure cross-references, the Cohen's d values or the FDR-adjusted p-values, all of which are listed as inconclusive or untested in the inventory. Patient-level data were not available, so the means and SDs (for example 10.1 plus or minus 4.5 for ScreenQ and 52.7 plus or minus 7.7 for age) could not be recomputed. Supplementary materials were not available in the cache. The audit used the cached JATS XML at the anchor above.
