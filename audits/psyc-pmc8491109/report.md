# Audit Report: Gender differences in global estimates of cooking frequency prior to COVID-19.

- Work ID: `psyc-pmc8491109`
- Track: `psych-behavior`
- DOI: `10.1016/j.appet.2021.105117`
- PMCID: `PMC8491109`
- Journal: Appetite

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of the article, retrieved from the NCBI E-utilities endpoint for PMC8491109. Its SHA-256 digest is `852920c7b366e0d88745339bd6d08e20216f242baffd57571a6056360b35861f`. The article reports a cross-sectional analysis of the 2018 wave of the Gallup World Poll, with an analytic sample of 145,417 adults in 142 countries (Methods; Abstract). The paper has three printed tables: Table 1 (descriptive counts and medians by lunch and dinner frequency), Table 2 (a weighted Poisson regression of combined lunch and dinner cooking frequency), and Table 3 (a country-level linear regression with N = 123 printed in its header). The supplemental materials (Tables S1 to S5 and Appendices) were not retrieved, so no value that appears only in them is checked here. The Abstract, Methods, Results and Discussion text were read in full and compared with the tables.

## Audited Claims & Verbatim Quotes

The primary claims are that women cook lunch and dinner more often than men, that age, marital status and employment are associated with more cooking, and that a country-level gender disparity in cooking frequency is associated with a lower Positive Experience Index. The Abstract states the sample as "N = 145,417" and the country-level result as "(−0.021, p = 0.009)". Table 1 prints the analytic total as "Total 145417 (100%)", followed by the gender rows "Male 71458 (49%)" and "Female 73960 (51%)". Table 2 prints the Life Evaluation row as "Life Evaluation -9.730E-5 [0, 7.622E-5] 0.272". Table 3 prints the Social support row as "Social support 2.384 (0.807) 0.235 (0.110) -0.398** (0.095)" and the fifth Life Evaluation row as "-0.995 (0.377) 0.024 (0.052) 0.027 (0.044)". The Table 3 footnote reads "*p< 0.05, ** p< 0.01, *** p< 0.001". Methods states that the analytic sample "included all adults with complete information for the cooking frequency, subjective well-being, and demographic variables."

## Deterministic Forensic Verification

Sixteen checks are sealed. Twelve are count-sum checks on the categorical blocks of Table 1. The other four are one confidence-interval containment check in Table 2 and three star-level checks in Table 3.

Table 1 blocks were summed against the printed total of 145,417. Because Methods says every analysed adult had complete demographic information, each categorical block should partition the sample. The printed counts do not:

| Block | Sum of printed counts | Difference from 145,417 |
|---|---:|---:|
| Religion | 133,059 | -12,358 |
| Income (quintiles) | 142,806 | -2,611 |
| Access to food | 144,352 | -1,065 |
| Education | 144,419 | -998 |
| Health problems | 144,676 | -741 |
| Marital status | 145,042 | -375 |
| Living environment | 145,045 | -372 |
| Children | 145,126 | -291 |
| Age | 145,412 | -5 |
| Region | 145,416 | -1 |
| Gender | 145,418 | +1 |
| Employment | 145,418 | +1 |

These sums are derived by addition of the printed counts. The differences are exact integer differences and carry no rounding allowance. The sealed checks are `claim_consistency` flow checks in the `flow` mode, with a partition assumption and the printed total as the reported total. The Gender and Employment sums exceed the total by one; changing one digit (for example 71458 to 71457) would close the Gender gap, and the audit does not determine which digit is printed in error.

Table 1 percentages (54 printed values) were recomputed with half-up rounding on two denominators: the overall N of 145,417 and each block's own sum. Every printed percentage reproduces on at least one denominator. Forty-seven reproduce on both. Four reproduce only on N: Tertiary education (13), Access to food "Yes" (62), Christian (49) and Islam (27). Three reproduce only on their own block sum: Elementary education (38; 37.34 on N, 37.60 on the block), Poorest 20% income (20; 19.48 on N, 19.84 on the block) and Secular/Non-religious (8; 7.47 on N, 8.16 on the block). Because the printed percentages use different denominators across rows, no single row is treated as a finding. The count shortfalls above are sealed instead. The six printed religion percentages sum to 93, which is consistent with about 12,000 people in the religion categories being absent from the printed counts.

Table 2 was checked row by row. The 45 non-reference estimates with printed confidence intervals were tested for containment, and the 43 rows with two-sided intervals were tested by recomputing the midpoint and the implied z and p from the printed estimate and interval half-width. Each midpoint lies within 0.0005 of the printed estimate. The implied p values were compared with the printed p values at the rounding bounds; each printed p lies inside its range, including the marginal rows Richest 20% (printed 0.002), Second 20% (0.001), Middle 20% (0.008) and Australia-New Zealand (0.748). The Life Evaluation row fails. Its printed estimate, -9.730E-5, is below the printed lower limit of 0, so the estimate lies outside its own interval. This row is sealed as a regression consistency check.

Table 3 was checked by recomputing t = estimate / SE for all 21 printed rows. The sealed decision checks use a normal (z) reference, because the residual degrees of freedom are not printed; the t reference with 115 degrees of freedom (123 countries less an intercept and seven predictors) gives values within 0.0007 of the z values for these rows. Three rows that carry no star have two-sided p values below 0.05: Life Evaluation, Social support (t = 2.954, p = 0.0038), the fifth Life Evaluation row (estimate -0.995, t = -2.639, p = 0.0095), and Positive experience, Social support (t = 2.136, p = 0.0348). Each is sealed as a decision check against the footnote threshold of 0.05. The other 18 rows are consistent with their stars or have p values of 0.06 or more. The Gender disparity row in the Positive experience column carries two stars; its two-sided p ranges from 0.005 to 0.017 at the rounding bounds, so the two-star level is neither confirmed nor refuted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows each Table 1 block sum as a proportion of 145,417. The shortfalls are largest in the religion and income blocks.

For the Life Evaluation row, the printed upper limit of 7.622E-5 and the printed estimate imply a half-width of 1.7352E-4. A symmetric interval would have a lower limit of about -2.708E-4, and the implied standard error of 8.853E-5 gives z = -1.10 and a two-sided p of 0.2717, which rounds to the printed 0.272. The printed lower limit of 0 therefore appears to be the mismatched value, and no other printed number needs to change to reproduce the p value. These values are derived.

For the three Table 3 star rows, the rounding bounds on the printed estimate and SE (half a unit in the third decimal) give a two-sided p range that rounds to 0.0038 for Social support in Life Evaluation (t = 2.954), 0.0093 to 0.0096 for the fifth Life Evaluation row (t = -2.639), and 0.0336 to 0.0360 for Social support in Positive experience (t = 2.136). One-sided p values are 0.0019, 0.0047 and 0.0174 at the central values. All of these remain below 0.05 under either tailedness, so the absence of a star is inconsistent with the paper's own footnote under both readings.

The sensitivity to the reference distribution is larger than the rounding effect. With a normal reference the two-sided p values are 0.0031, 0.0083 and 0.0327 for the three rows, and with 134 degrees of freedom (the 142-country count) they are 0.0037, 0.0093 and 0.0345. Every version stays below 0.05, so the star-level conclusion does not depend on the choice.

## Falsification Checks & Alternative Explanations

The Table 1 shortfalls could in principle be explained by unanswered items that the table leaves out of each block. Methods rules this out by stating that the analytic sample had complete information for the demographic variables, and no table note prints a missing or unknown count. The percentage pattern is mixed, as described above, so the shortfalls are sealed as sums that do not match the stated completeness rather than as percentage errors. For religion, Methods lists the variable as the same six categories Table 1 prints and names no other category. People of an unlisted faith may make up part of that gap, but the paper does not say so. The Gender, Employment and Region sums miss by one person. Survey-weighted counts rounded to whole numbers can do that, and the paper states weights for the Table 2 model only, so these three are sealed as minor misses.

The Table 3 star checks depend on two assumptions that the paper does not state: the reference distribution (normal here, t with 115 df as the alternative) and the tails. Under 123 countries and eight estimated parameters the df is 115; under 142 countries the df would be 134, and each two-sided p value changes by at most 0.0003. The one-sided alternative also leaves each conclusion unchanged, as shown above. The footnote threshold of 0.05 is the only printed significance criterion used.

Several claims in the text were compared with the tables and were not sealed because no kernel mode tests them. The text says that having children in the home, having health problems and higher income are associated with more or less frequent cooking. In Table 2, the reference-coded rows are No children (+0.066 against Yes), No health problems (+0.018 against Yes) and Richest 20% (+0.013 against Poorest 20%). These point in the opposite direction from the text for the first two and for the income comparison. The text also states that the gender effect is "≥3 times greater" than every other coefficient. The ratio 0.902 / 0.301 is 2.997 at the printed values and between 2.990 and 3.003 at the rounding bounds, so the claim holds inside the rounding tolerance and is unsealed for that reason.

Table 2 is described in the text as adding "0.902 more times/week" for women. The table note states that the estimates come from a Poisson model. Under a log link, a coefficient of 0.902 corresponds to a multiplicative rate ratio of about 2.46 (exp(0.902)), not an additive number of meals. This reading affects interpretation only and was not sealed.

Table 3 reports N = 123 for the country-level regression, while Methods reports 142 countries in the analysis. The paper does not say which countries are excluded from the regression or why, so the difference is reported and not sealed. The Abstract's median values for women (5 meals per week) and men (0) combine lunch and dinner, which Table 1 does not print, so those values are untested.

## Limitations & Scope of Verdict

This verdict covers the tables, Methods, Results, Abstract and Discussion text of the JATS full text. The supplemental tables were not retrieved, and no value that appears only in them is tested. The country disparity values quoted in the text for individual countries (for example Poland at 6.3 and Denmark at 1.7) could not be checked. No individual-level data were available, so the Poisson and linear models were not refitted and the checks use only printed statistics and counts.

The sealed findings are arithmetic and internal-consistency defects: count sums that do not reach the printed total, one confidence interval that does not contain its own estimate, and three coefficients whose printed significance stars do not match their printed statistics. Each sealed check reproduces from printed values, and the derived values in this report state their assumptions. The audit does not establish how the discrepancies arose, and it does not judge the substantive conclusions of the study. The Table 1 and Table 3 findings are rated as not affecting the headline claims, because the headline gender coefficient and the country-level Positive experience coefficient are reproduced from their own rows.

The verdict is FINDING_CONFIRMED with three verdict codes. Overall, 16 checks are sealed: 12 Table 1 count sums, one Table 2 containment check and three Table 3 decision checks.
