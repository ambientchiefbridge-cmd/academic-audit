# Audit Report: Trends in prevalence, health disparities, and early detection of dementia: A 10-year nationally representative serial cross-sectional and cohort study

- Work ID: `nutr-pmc9846104`
- Track: `nutrition-epi`
- DOI: `10.3389/fpubh.2022.1021010`
- PMCID: `PMC9846104`
- Journal: Frontiers in Public Health

## Target Work & Canonical Source Anchors

- `pmc_pmc9846104` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9846104&retmode=xml` (cached full text, JATS XML)

The paper uses 10 waves of the Health and Retirement Study (2006 to 2016) through the RAND HRS longitudinal file. Two analyses are reported. The first estimates the prevalence of mild cognitive impairment (MCI) and dementia in adults aged 55 and older in each wave, using survey weights. The second compares participants who moved from normal cognition to MCI and then to dementia early (early detection) with those who developed dementia directly (late detection), using 3,729 analytic participants, of whom 3,072 (82.4%) were early and 657 (17.6%) late. The paper names SAS 9.4 and the survey procedures PROC SURVEYFREQ and PROC SURVEYLOGISTIC.

The cached source has no supplementary file. The three figures (Figures 1 to 3) are images and were not read; their printed legends were. The prevalence trends and the race and sex odds ratios for MCI and dementia cannot be recomputed from printed data. The gender P value for MCI is printed in both the text and the Figure 2 legend, so those two values were read side by side.

## Audited Claims & Verbatim Quotes

The audit covered the Table 1 counts and percentages for all 15 printed sections, including the chronic condition and physical activity rows; the 35 odds ratios with confidence intervals in Table 2 and their significance markers; the p values named in the Table 1 narrative; the sample-size statements in the abstract and results; and the derived numbers in the abstract.

The Table 1 narrative states that early detectors were more likely to be younger (p < 0.001), male (p < 0.001), non-Hispanic white (p = 0.020), married or partnered (p = 0.015), more educated (p < 0.001), higher income (p < 0.001), without stroke (p = 0.002), drinkers (p = 0.002), without public insurance (p < 0.001) and with private insurance (p = 0.027). Each p value the narrative cites matches the printed Table 1 value, and the direction of each weighted percentage difference matches the text.

The Table 2 narrative and abstract name the associated factors: age 75 to 84 and 85 and older, female sex, non-Hispanic Black race, the two education levels, arthritis, heart problems, stroke and pension. Each named factor is starred in Table 2, and each starred row has an interval that excludes 1.

The Abstract states that the sample size for the prevalence analysis "ranged from 14,935 to 16,115 in the six survey years". The Results list the six waves, including "16,245 in the 11th wave".

The Results state "Although there was no difference in MCI, men had a lower prevalence of MCI (OR = 0.94, P = 0.035)", and the Abstract repeats the odds ratio and P value. The Figure 2 legend prints "P = 0.448" for gender and says the values are "for the type 3 test for the difference in the prevalence among race and gender".

## Deterministic Forensic Verification

Table 1 partitions. There are 15 printed sections. Each section's weighted counts sum exactly to the printed column N in both columns: 2,394,022 for late detection and 12,200,793 for early detection. Every printed column percentage equals its weighted count divided by the column N, rounded to one decimal (half-up). The race block's printed percentages sum to 99.9 and the census region block's late column sums to 100.1; both are rounding sums and each cell reproduces. Six sections were sealed as `contingency` checks: age, gender, marital status, health status, public health insurance and educational attainment. The other nine sections (census region, race and ethnicity, household income, BMI, preventive health behaviours, alcohol consumption, current smoking, private insurance and pension) were recomputed by hand with the same arithmetic and reproduced; they were not sealed.

Non-partition rows. The 10 chronic condition and physical activity rows, which are not mutually exclusive, were each recomputed against the column N. Zero mismatches.

Table 2. The 35 odds ratio rows with intervals (excluding the reference rows) were run through the log-scale midpoint kernel (`table_ratio_and_subgroup`, two decimals). All 35 pass. The printed interval midpoints match the odds ratios to two decimals. The significance markers agree with the Wald p values derived from each interval: the rows starred with one asterisk have derived p values from 0.015 to 0.045, the two double-starred education rows have p below 0.001, and the unstarred rows have derived p values from 0.08 to 0.92. Two of these passing rows were sealed as checks: the pension row (0.80, 0.65 to 0.98) and the higher-than-high-school education row (1.74, 1.35 to 2.24). The remaining passing rows were not sealed. Table 2 prints no counts, so no conservation check applies to it.

Sample flow. 3,072 + 657 = 3,729. The stated shares 82.4% and 17.6% recompute from these counts to one decimal.

Text claims. One matched-claim check fails and is sealed as a finding. It (chk-wave-size-maximum) compares the largest wave size: 16,115 in the Abstract against 16,245 in the Results, a gap of 130 participants.

Unsealed: the P value for the gender difference in MCI prevalence is 0.035 in the Results and Abstract and 0.448 in the Figure 2 legend. The legend does not state its model or adjustment, so the paper does not show that the two are the same quantity.

No kernel-failing row was found in the Table 1 or Table 2 values that the audit could test.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

One text statement does not match the printed tables and is not sealed. It concerns the sample-level shares. The results state that among the 3,729 analytic participants, 77.9% were aged 65 or older and 37.2% were male. Those two figures equal the late-detection column of Table 1 exactly (34.5 + 33.3 + 10.1 = 77.9; 37.2 in the late male row). The early-detection column is a larger weighted group in Table 1 (12,200,793 against 2,394,022). Using the weighted Table 1 columns together, the combined shares would be 66.7% aged 65 or older and 43.1% male (derived). These are not the unweighted analytic-sample shares, which the paper does not print, so they are a sensitivity value only and do not decide which figure the authors intended.

The sealed wave-size finding works as follows. The abstract gives the range of prevalence-analysis sample sizes as 14,935 to 16,115. The results list six wave sizes: 15,178 (wave 8), 14,935 (wave 9), 16,115 (wave 10), 16,245 (wave 11), 15,941 (wave 12) and 15,929 (wave 13). The minimum of the listed values is 14,935, and the maximum is 16,245, not 16,115 (derived). The abstract's upper bound equals the 10th wave and understates the largest printed wave by 130. The prevalence estimates do not depend on this sentence.

The unsealed MCI P values would bear on a decision if they came from one model. The paper tests at 0.05. With P = 0.035 men have a lower prevalence of MCI; with P = 0.448 no difference is shown. The odds ratio of 0.94 is printed without an interval, so it cannot settle the question.

## Falsification Checks & Alternative Explanations

Methods quote. The Methods state: "Survey sampling weights were used to generate national estimates for both prevalence and regression." They also state: "two-tailed Chi-square tests for categorical variables" were used in the baseline comparison.

Benign explanations for the Table 1 p values. The printed p values in Table 1 cannot be reproduced from the printed weighted counts with an ordinary Pearson chi-square: the four blocks tested (age, region, marital status and health status) give p values that are numerically zero on the weighted counts, while the printed values are below 0.001, 0.321, 0.015 and 0.065. A design-based Rao-Scott chi-square, which the survey procedures use, requires the strata and PSU variables, which are not printed. Since the paper names survey procedures and does not report the design variables, these p values are not deterministic here and are not sealed. No p value in Table 1 is sealed as a finding.

Benign explanations for the sample-level shares. The paper may have described the late-detection column as if it were the analytic sample. It may also have used a different sample for these percentages. The cached source does not state either, so this is listed without a verdict.

Benign explanations for the wave sizes. The abstract's range may refer to a different set of waves or to the sample used for the MCI trend figure. The abstract says it covers "the six survey years", and the results list six waves for the same analysis, so no other wave set is stated and the check is sealed.

Benign explanations for the two MCI P values. The legend could come from a different model than the text. The Methods name one method for gender differences in prevalence, logistic regression controlling for survey year, and neither the legend nor the text describes another. The legend does not repeat the adjustment, so a match would rest on an inference the paper does not state. The pair is therefore not sealed. The first clause of the results sentence, "no difference in MCI", agrees with 0.448, and the second clause agrees with 0.035.

Other text items, not sealed. The Table 2 narrative says "non-Hispanic participants were less likely", where the table row is non-Hispanic Black. This is a wording point. The results also give other racial participants' odds ratios (1.63 and 1.77) with p values from the figures; these are not tested.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED with nine sealed checks: one matched-claim finding on the largest wave size, and eight passing checks (six Table 1 contingency checks and two Table 2 ratio checks). The finding concerns printed text; the Table 1 and Table 2 values that were tested reproduce. The verdict does not cover the figure images, which were not read, or the prevalence estimates, which cannot be recomputed from the printed data. The Table 1 p values and the design-based tests are not verified. The sample-level shares and the two MCI gender P values are reported here as unresolved. The audit assumes the cached full text reproduces the published tables.
