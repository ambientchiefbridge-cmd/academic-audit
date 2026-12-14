# Audit Report: Cohort Profile: The Avon Longitudinal Study of Parents and Children: ALSPAC mothers cohort

- Work ID: `appl-pmc3600619`
- Track: `applied-econ`
- DOI: `10.1093/ije/dys066`
- PMCID: `PMC3600619`
- Journal: International Journal of Epidemiology

## Target Work & Canonical Source Anchors

- `pmc_pmc3600619` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3600619&retmode=xml` (SHA-256: `c589b1d5dbb4d6ddc550cada84f8bab2972f40a27a5a3c5953f5d5cda1909f09`)

The target is a 2012 cohort profile of the Avon Longitudinal Study of Parents and Children (ALSPAC) mothers cohort. Most of its text describes study design, questionnaire content, clinic measures and the biological sample inventory. It does not report an estimate from a defined analysis. The paper contains four tables. Table 1 compares cohort socio-demographic percentages with census percentages for Great Britain and Avon, and it prints no denominators. Table 2 compares baseline characteristics of mothers who attended the first follow-up clinic with those who were invited and did not attend. Its header prints the two group sizes, N = 6430 and N = 4834, and each row prints means with standard deviations or percentages, plus a p-value. Table 3 is a list of questionnaire measures with no counts. Table 4 lists biological sample types with aliquot counts and no percentages or totals.

Only Table 2 contains printed statistics that can be recomputed from printed values. This audit therefore restricts its checks to that table. The source was taken from the cached PMC full text, and every quoted phrase below was extracted with the desk quote tool.

## Audited Claims & Verbatim Quotes

The audited claims are the university degree row and the manual social class row of Table 2, and their printed p-values. The verbatim passages used are:

- Table 2 header: "Did not attend follow-up clinic N = 6430 Did attend follow-up clinic N = 4834"
- Table 2 footnote: "unpaired t -test for continuous variables and chi-square test for categorical variables"
- Degree row: "Had a university degree at time of index pregnancy (%) 9.7 18.7 <0.001"
- Manual social class row: "Head of household manual occupational social class (%) 23.8 11.8 <0.001"
- Age row: "Age at birth of child (years) 27.2 (5.0) 29.6 (4.5) <0.001"

Printed values are the group sizes, the one-decimal percentages and the p-value inequalities. Every integer count, chi-square statistic and rounding range below is derived.

## Deterministic Forensic Verification

Two `contingency` checks were run. Check chk-1 covers the university degree row. Check chk-2 covers the manual social class row. Each is a 2 x 2 table whose row totals equal the printed group sizes, 6430 and 4834. The paper does not print integer cell counts. Each count was derived by multiplying the printed percentage by the printed group size and taking the nearest integer. The derived counts are 624 of 6430 (9.7045 percent) and 904 of 4834 (18.7009 percent) for degree, and 1530 of 6430 (23.7947 percent) and 570 of 4834 (11.7915 percent) for manual social class. Each reproduces its printed one-decimal percentage: 9.7, 18.7, 23.8 and 11.8.

Rounding bounds were computed, not asserted. Integer counts consistent with the printed one-decimal percentages are 621 to 626 and 902 to 906 for degree, and 1528 to 1533 and 568 to 572 for manual social class. Across the corners of those ranges, the uncorrected Pearson chi-square statistic runs from 187.4 to 194.3 for degree and from 259.0 to 265.9 for manual social class. The largest two-sided p-value across those corners is 1.2e-42 for degree and 2.9e-58 for manual social class. Both are far below the printed "<0.001". At the central counts the statistics are 190.5 and 262.1. With a Yates continuity correction they are 189.7 and 261.3, and the p-values stay far below 0.001.

Values computed for the age and pre-pregnancy BMI rows were not counted as checks. A Welch t computed from the printed means, standard deviations and group sizes gives t = 26.7 for age (pooled-variance t = 26.3) and t = -9.9 for BMI (pooled t = -9.6). Both are consistent with the printed "<0.001", but the paper prints an inequality, so these rows test little.

Discrepancy not counted: the weight-gain row prints means 12.4 (SD 4.9) and 12.6 (SD 4.3) with p = 0.07. A Welch t from these printed values is 2.30, giving a two-sided p of 0.021 under a normal approximation with df of about 11,000. The printed means and SDs are rounded to one decimal place, and across the rounding corners the recomputed p ranges from 0.0005 to 0.255. The printed 0.07 lies inside that range, which corresponds to |t| = 1.81. At the central estimate the significance decision would differ from the printed value, but the rounding range does not resolve it, so this row is recorded here and left out of the checks.

Printed values, derived values and figure-read values are separated in each sentence above. No values were read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the path from the printed inputs (group sizes, one-decimal percentages and p-value inequalities) through the derived integer counts and the chi-square statistic to the consistency comparison.

Sensitivity threshold: for a percentage printed to one decimal place, the half-unit is 0.05 percentage points, so a row would be flagged only when the derived and printed values differ by more than 2 x 0.05 = 0.10 percentage points. The largest difference between a derived percentage and its printed value across the four cells is 0.0085 percentage points (manual social class, attending group), which is below that threshold.

Counterfactual comparison: a chi-square statistic of 10.83 on 1 df gives p = 0.001. The derived statistics are 187.4 to 194.3 (degree) and 259.0 to 265.9 (manual social class). The printed "<0.001" would therefore fail only if the true cell counts were far from the counts that reproduce the printed one-decimal percentages, well outside the rounding ranges above.

## Falsification Checks & Alternative Explanations

Both checks carry the required `methods_quote` field, the footnote phrase on the chi-square and t-test methods. The alternative explanations considered are these.

First, a different denominator. The table prints group sizes but the paper gives no footnote on missing data. The printed percentages reproduce on the printed denominators, so no denominator change is needed to explain them. Second, a continuity correction or a different test variant. The Yates-corrected statistics stay below 190 and 262, and the p-values remain far below 0.001. Third, whole-row duplication. The four Table 2 rows that were examined do not repeat each other's values, so no cloned tuple was found. Fourth, a printed p that matches only under another df or correction. This was not needed for the two counted checks, because the printed inequality holds under the uncorrected and corrected statistics alike.

The weight-gain discrepancy described above remains unresolved and is not a finding. The paper does not state whether the t-test used pooled or Welch variances, and the printed means and SDs are rounded, so the printed p of 0.07 cannot be confirmed or excluded from the printed values alone.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, limited to two substantive checks on Table 2. Those checks confirm that the degree and manual social class percentages reproduce from the printed group sizes and that the printed p-values below 0.001 are consistent with chi-square tests on the derived counts. The checks test consistency. They do not confirm the paper's actual cell counts, which are not printed.

Not checked: Table 1, which prints percentages without denominators; Table 3, which contains no numerical statistics; Table 4, which lists aliquot counts without totals or tests; the body text; and the supplement recorded by the precheck, which was not examined. The weight-gain p-value of 0.07 is recorded as an uncounted discrepancy, and the age and BMI rows are recomputed but not counted. No conclusion is drawn about the study's conduct or about the population beyond these printed values.
