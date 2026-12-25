# Exploring Changes in Caregiver Burden and Caregiving Intensity due to COVID-19

## Target Work & Canonical Source Anchors

The audited article is a 2021 brief report in Gerontology and Geriatric Medicine (DOI 10.1177/2333721421999279, PMC7919204) by Cohen, Kunicki, Drohan and Greaney. The canonical source is the JATS full text cached for PMC7919204. The article reports a cross-sectional online survey of 834 informal caregivers recruited through Amazon Mechanical Turk in June 2020. Its two numerical tables are Table 1 (descriptive statistics by change in caregiving intensity (CI) and change in caregiver burden (CB)) and Table 2 (multinomial odds ratios with 95% confidence intervals, overall and by gender). Figure 1 is a figure image and was not retrieved; no value in this bundle is read from it. No supplement is present in the cached source.

![Mechanism of the checked numbers](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covers the Table 1 counts and percentages, the Table 1 mean and SD sibling splits, the Table 1 cross-tabulation of CB change by CI change, and the Table 2 odds ratios. It also covers the numbers in the Abstract and Results that restate Table 2 cells.

The Abstract states the sample as n = 835 and gives the overall odds ratio for increased CB given increased CI as 5.67 with a 95% confidence interval of 3.92 to 8.00. The Results paragraph repeats that interval ("OR 5.67, 95% CI 3.92, 8.00"). Table 2 prints the same estimate as 5.67 (3.92, 8.20). The Results also state that female caregivers with increased CI were more likely to have a significant reduction in CB ("OR 2.76, 95% CI 1.34, 5.69"). Table 2 prints 3.08 (1.03, 9.25) for that cell, and prints 2.76 (1.34, 5.69) for the female COVID-19 diagnosis row, increased CB column.

Table 1 overall row prints N = 834. Its CI-change groups are 124, 245 and 465, and its CB-change groups are 111, 281 and 442. Each group's percentages are printed beside its counts.

## Deterministic Forensic Verification

Precheck reported two tables, one figure, no supplement and no retraction or prior scrutiny. The Table 1 check set was run on every printed count row and percentage in the overall row and the six group rows, with the printed group size as the denominator. Percentages were recomputed as exact quotients and compared with the printed value at the printed precision. In total, 28 checks were run: 11 reproduce (seven contingency rows and four weighted-mean checks) and 17 do not. The failing percentage rows are the overall White and CI-stayed-same cells; the female, White and COVID diagnosis cells for increased CI; the three CI cells of the decreased-CB row; the White cell for unchanged CB; and the female and White cells for increased CB. The Results text figure of 53.1% for increased CB also fails against 442 of 834. The failing totals are the CB-by-CI cross-tabulation, the female count across CI groups, the residence count across CB groups, and the Abstract's n = 835 against CI groups that total 834. The remaining failures are the upper confidence limit of the overall odds ratio in the text and the female odds ratio in the Results.

Table 2 was checked by computing the geometric midpoint of each odds ratio's confidence limits and comparing it with the printed odds ratio within rounding. Of the 60 odds ratio cells, 59 are consistent with the printed interval within rounding. The one exception is the overall Asian decreased-CB cell, 0.36 (0.18, 0.80), whose geometric midpoint is 0.380 and falls outside the rounding range. The gap is within the tolerance of the interval test used here, and the paper does not state the interval method, so this cell is noted and not counted as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

The Table 1 failures are of two kinds. Some percentages fail at the printed denominator and reproduce at a different denominator (for example, the CB-stayed-same White cell reproduces at 280 and the CB-increased female cell at 441). The paper states no per-variable missing data, so each failing row is sealed. One simple pattern would account for part of the list: if race was missing for three respondents, all four White cells reproduce together (455/831, 243/462, 156/280 and 230/440), and one missing gender value would restore the two female percentages. The paper does not report either. Missing answers cannot explain the COVID diagnosis cell (267 of 465, printed 57.2), which would need a denominator above the group size. A second group is the count margins. The CB-by-CI cross-tabulation sums to 833 against N = 834 and misses the printed row total for the decreased-CB row (110 against 111) and the printed column total for the stayed-same CI column (244 against 245). Changing one cell from 24 to 25 would close both margins, but that cell's printed percentage (21.8) reproduces only from 24 over 110, so the change would not reconcile the printed percentage.

The CB-decreased CI-increased cell prints 28.4. Over its own row sum of 110 the value is 26.4, and over the printed 111 it is 26.1. The other two CI cells of that row (57 printed as 51.8 and 24 printed as 21.8) reproduce at 110 and not at the printed 111, so they are sealed as well.

For the odds ratio claims, the midpoint of the Abstract and Results interval (3.92 and 8.00) is 5.600, against the printed 5.67; the midpoint of the Table 2 interval (3.92 and 8.20) is 5.670. Changing the upper limit from 8.00 to 8.20 therefore restores the printed estimate. For the female claim, the midpoint of the Table 2 interval for that cell (1.03 and 9.25) is 3.087, consistent with the printed 3.08. Both corrected values keep the confidence interval above 1, so the stated significance is unchanged.

The weighted-mean checks compare the n-weighted means of the printed group means with the overall row. The CI-change baseline CBI mean is 38.035 against 38.1; the CI-change age mean is 33.932 against 34.0; the CB-change baseline CBI mean is 38.076 against 38.1; and the CB-change age mean is 33.962 against 34.0. Each gap is inside the two-half-unit tolerance for one decimal (0.10). These are raw descriptive means and are substantive.

## Falsification Checks & Alternative Explanations

For each sealed contingency finding, the printed denominator was rerun against the block sum and the overall N. The paper states no missing-data note for Table 1, and the table footnote defines only significance letters, so no benign alternative denominator is stated. The reruns are listed in the counterfactual summary of each check. The margin findings were tested for a footnote that explains a missing-data gap and none was found.

The Abstract's sample size (n = 835) differs from Table 1's N (834) by one, and no exclusion is described. The Abstract's 55.7% for increased CI reproduces at 835 (465/835 = 55.69), while Table 1's 55.8 reproduces at 834. The 53.1% for increased CB reproduces at neither (442/834 = 53.00; 442/835 = 52.93). The male share (68.5%) and the mean age (34 years, SD 9.8) agree with Table 1.

The Results report that the mean CBI for caregivers with increased CB is 38.9 (SD 14.4) against 36.1 (SD 12.8) for those with no change, with p = .002. The test is not named. Welch and Student t tests recomputed from the printed means and SDs give t of 2.73 and 2.66, with two-tailed p of about .0065 and .008. The printed p = .002 does not reproduce under either test, but no t statistic is printed and the test is unstated, so the comparison is reported and not sealed.

The COVID-19 diagnosis comparison by CI change (p < .001) and the gender comparison of model-adjusted probabilities (56.0% against 52%, p = .02) depend on a test that is not named and, for the second, on Figure 1, which was not retrieved. Neither is sealed.

The Results text gives 53%, 40% and 6% for the care recipient residence categories, and the Limitations give 91% as the share not institutionalised. The printed categories sum to 99, and 91% matches neither 93 (53 + 40) nor 94 (100 - 6). These printed figures have no printed denominator and no partition statement, so no kernel check is sealed.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 values and the Abstract and Results numbers that restate them. It does not cover Figure 1, the Table 2 significance markers (no p values are printed), or any analysis that depends on an unnamed test. The paper is a cross-sectional convenience sample, and this audit makes no statement about the representativeness of the sample. The estimation method for the Table 2 intervals is not stated; the midpoint comparison assumes log-symmetric intervals. The judgement that the headline result is unaffected rests on the unchanged direction and significance of the main odds ratios, which the corrected values keep. The Table 1 findings are descriptive arithmetic defects; their effect on the main analyses is limited to the descriptive numbers.
