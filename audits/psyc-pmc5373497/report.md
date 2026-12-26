# Audit Report: Stress, cortisol, and other appetite-related hormones: Prospective prediction of 6-month changes in food cravings and weight.

- Work ID: `psyc-pmc5373497`
- Track: `psych-behavior`
- DOI: `10.1002/oby.21790`
- PMCID: `PMC5373497`
- Journal: Obesity (Silver Spring, Md.)

## Target Work & Canonical Source Anchors

- `pmc_pmc5373497` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5373497&retmode=xml` (SHA-256: `66e926d882ef5f42ce69d4fcbc2cee2814ef0e653d66a409c47cbeb523b0ad09`)

The paper is a prospective community cohort report on stress, cortisol and other appetite-related hormones. It reports 339 adults who completed baseline and a six-month follow-up, with 146 men and 193 women. Table 1 gives baseline characteristics and six-month change scores in the total sample and by sex. Table 2 gives full and partial correlations. Table 3 gives linear mixed-effects estimates for predictors of changes in food cravings and weight. The supplement was not retrieved. The check set covers the printed Table 1 rows and race and current-smoker counts, the printed Table 3 P values for selected rows, and one Results sentence that gives a P value also printed in Table 3. The Results text reports a Bonferroni threshold of p<0.0125 for the four post-hoc craving subscales, and no missing-data statement appears in the Methods, Table 1 or Table 3 notes.

## Audited Claims & Verbatim Quotes

The Table 1 claims are the sex-specific means and standard deviations (SD) for each measured variable, the race and current-smoker counts, and the change-score rows. Each claim is anchored to the Table 1 table block in the source XML. The Methods sentence "Descriptive statistics were computed using means, standard deviations and percentages" is the methods anchor for every descriptive check. The Table 3 claims are the printed estimate, SE and P value for the chronic-stress, ghrelin and insulin rows. The Results sentence "Cortisol (p=0.09) leptin (p=0.06), insulin (p=0.85), and chronic stress (p=0.17) did not predict change in food cravings over time" is the text anchor for the insulin comparison. The Table 3 note states that estimates come from linear mixed-effects models and that footnote a adjusts for baseline demographic variables, baseline BMI and baseline food cravings. The Methods sentence "Longitudinal analyses were conducted using linear mixed-effects models" is the methods anchor for the regression checks. No degrees of freedom are printed for the Table 3 estimates.

## Deterministic Forensic Verification

Twenty-two checks were run and sealed. Seven passed and fifteen returned non-clean verdicts. The fifteen non-clean checks are listed below.

| Check | Printed values | Kernel verdict |
|---|---|---|
| Table 1 Ghrelin, Leptin, Glucose, Cortisol, Weight, Chronic stress (weighted mean, 146 male and 193 female, total 339) | printed total means 793.15, 13.15, 92.58, 17.03, 77.55, 10.17 | weighted-mean violation |
| Table 1 Change in chronic stress (total -1.02, male SD -0.60) | total mean -1.02, total SD 4.43 | weighted-mean and pooled-SD violation |
| Table 1 Race block (counts by sex) | male 108 + 28 + 9, Other 9 + 24 | row and column total mismatch |
| Table 1 Current smokers (male 46 of 146, female 47 of 193) | 33.6 and 26.6 percent | percentage mismatch |
| Table 3 Chronic stress, total cravings (-0.051, SE 0.004, P 0.174) | P above the bounds | stat-P mismatch |
| Table 3 Chronic stress, high-fat cravings (-0.643, SE 0.037, P 0.083) | P above the bounds | stat-P mismatch |
| Table 3 Ghrelin, carbohydrate and starch cravings (0.001, SE 0.001, P 0.002) | P below the bounds | stat-P mismatch |
| Table 3 Insulin, high-fat cravings (0.0001, SE 0.004, P 0.965) | P below the bounds by 0.0003 | stat-P mismatch |
| Table 2 carbohydrate and starch cravings by HOMA-IR, partial r = 0.12 marked ** (p<0.001) | derived P 0.027 | stat-P mismatch |
| Results text insulin P 0.85 against Table 3 insulin P 0.910 | gap 0.060 | claim mismatch |

The derived weighted means use the printed sex sizes (146 and 193) and total 339. Table 1 cortisol has a derived weighted mean of 17.196 against the printed 17.03 (gap 0.166, derived). Ghrelin is 793.369 against 793.15 (gap 0.219, derived). Leptin is 13.118 against 13.15 (gap -0.032, derived). Glucose is 92.551 against 92.58 (gap -0.029, derived). Weight is 77.519 against 77.55 (gap -0.031, derived). Chronic stress is 10.159 against 10.17 (gap -0.011, derived), which sits just beyond the kernel tolerance. Change in chronic stress has a derived weighted mean of -0.127 against the printed -1.02 (gap 0.893, derived), and the printed male SD of -0.60 is not a valid standard deviation. The pooled SD from the ANOVA identity for cortisol is 8.378 against the printed 8.87 (derived).

The seven other subgroup rows reproduce within the kernel tolerance: age, education, insulin, HOMA-IR, BMI, change in weight and change in BMI. Table 1 contingency checks on race and current smoking are listed above.

For the Table 3 rows, the printed P value was tested against the range produced by the rounding bounds of the estimate and SE. A P below the normal-limit range or above the range reachable at one degree of freedom is not explained by unstated df. The normal reference was used because the paper states no degrees of freedom and the sample is 339. The printed P values that fall inside the range from one degree of freedom to the normal limit are discussed under Falsification Checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from printed table values to the weighted-mean identity. Each subgroup mean is combined with its printed sex size, the total is recomputed, and the gap is compared with the half-unit rounding tolerance at two decimals, which is 0.005 per printed value. The kernel found a gap larger than that tolerance for seven rows. The chronic-stress total gap of 0.011 (derived) is the smallest of the failing rows and sits close to the threshold.

For the race block, the male column adds to 145 against a printed header of 146 (derived difference 1), and the Other row adds to 33 against a printed total of 34 (derived difference 1). The printed male percentages 74.5, 19.3 and 6.2 reproduce on 145 (derived 74.48, 19.31 and 6.21) and not on 146 (derived 73.97, 19.18 and 6.16). For current smokers, the male figure 46 of 146 gives 31.5 percent (derived) against a printed 33.6. A count of 49 would reproduce 33.6 percent (49/146 = 33.56, derived), but 49 + 47 = 96 would not match the printed total of 93. The female figure 47 of 193 gives 24.4 percent (derived) against a printed 26.6. No whole count over 193 gives 26.6 percent, since 51/193 is 26.42 and 52/193 is 26.94 (derived).

For Table 3, the printed chronic-stress total P of 0.174 lies above the largest value (0.057, derived) reachable at one degree of freedom from the printed estimate and SE. The implied t-statistics of about 11 to 15 (derived) give P values near zero at this sample size. The high-fat chronic-stress P of 0.083 lies above the largest reachable value (0.037, derived). The stated Bonferroni factor of four for the post-hoc subscales would require an uncorrected P of about 0.021 (derived), which only a df of about 1 or 2 could produce. The ghrelin carbohydrate P of 0.002 is below the smallest reachable value (0.0027, derived), and a multiple-testing correction can only raise P. The insulin high-fat P of 0.965 is 0.0008 below the smallest reachable value (0.9658, derived), which is 0.0003 more than its printed half-unit of 0.0005.

## Falsification Checks & Alternative Explanations

Each failing subgroup row was rerun with population SD (denominator n) in place of sample SD. The verdict and the anomaly kinds did not change for any of the seven rows. No missing-data statement is printed in Table 1, Table 3 or the Methods, and the header sizes 146 and 193 sum to the total 339 that the Results state. Subgroup denominators therefore could not be explained by a footnote in this paper.

Unprinted missing data was tested directly, because the smoking row suggests that some values are missing. Every combination of 2 to 146 men and 2 to 193 women was tried for each failing row, looking for one that gives both the printed total mean and the printed total SD within rounding. For ghrelin, glucose and cortisol no combination works. For leptin, weight and chronic stress a combination exists only with at most 70, 148 and 149 participants (derived), less than half of the 339 in the table header. For the change in chronic stress, the total mean lies outside both sex means, so no combination can work. Missing data therefore does not explain these rows.

The race and smoker results were tested against the alternative that the printed header sizes are denominators for a subset of participants. The smoker percentages reproduce on 137 men and 177 women (derived), and those sizes sum to 314 rather than 339, so no single consistent alternative denominator appears. The race total column reconciles to 339, which supports the reading that the total is the full sample.

Table 3 P values that lie inside the range reachable at some degree of freedom are inconclusive, because the paper prints no degrees of freedom. Two of them need very few. The total-cravings ghrelin row (0.001, SE 0.0001, P 0.038), which carries the main result, reaches a P that large only with 3 or fewer degrees of freedom (derived). The insulin row for weight (0.852, SE 0.032, P 0.008) needs fewer than 2 (derived). A study of 339 people would usually have far more, so readers may want to check these two rows, but the printed numbers alone do not settle them.

For the Table 2 star, the partial correlation of 0.12 gives P = 0.027 at N = 339 (derived), and any smaller sample gives a larger P. A value below 0.001 needs a correlation of at least 0.178 (derived). The insulin cell in the same row is also 0.12 and carries one star, which fits.

The Results sentence that gives the insulin P as 0.85 is also consistent with the same model as the Table 3 insulin row, and the gap of 0.060 against a combined tolerance of 0.0055 (derived) is the only text-table difference sealed.

## Limitations & Scope of Verdict

The verdict covers the 22 sealed checks. The Results text also gives P values for simple correlations. Nine of them are larger than the printed r gives at N = 339: BMI with ghrelin; total cravings with leptin (stated twice) and glucose; cortisol with high-fat cravings, leptin, insulin and HOMA-IR; and cravings with BMI at 6 months. For example, r = 0.16 with P = 0.008 gives 0.0031 (derived). A single sample size between 265 and 291 reproduces all nine (derived). The paper does not print a sample size for each pair, so an unstated pairwise sample size explains these values and they were not sealed. The text gives the leptin correlation with total cravings as r = 0.18 in one sentence and r = 0.19 in another; Table 2 prints 0.18.

The supplement was not retrieved. The ten Table 1 food-craving rows were recomputed by hand and reproduce on the printed group sizes. The Table 3 rows other than the four sealed P values, including the primary ghrelin estimate, were checked by hand against the range rule. The ghrelin-cravings P of 0.04 is listed as inconclusive for the reason given above. The insulin high-fat row and the ghrelin carbohydrate row sit close to their rounding bounds, and the insulin row exceeds its half-unit by 0.0003 (derived).

The findings concern descriptive table values, count denominators, Table 3 P values and one text-table P value. None of the sealed defects is the adjusted ghrelin association, so the headline is recorded as not affected. The severity tier reflects table arithmetic, not a change in the direction of any reported association.

