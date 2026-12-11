# Audit Report: The Early Food Insecurity Impacts of COVID-19.

- Work ID: `psyc-pmc7400862`
- Track: `psych-behavior`
- DOI: `10.3390/nu12072096`
- PMCID: `PMC7400862`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc7400862` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7400862&retmode=xml` (SHA-256: `5ef07cf96f17d08f6cd273f5c7cc58e920e878ccef9fba5174a9cf0e37f58da8`)

The target is a 2020 Nutrients report of an online survey of Vermont adults about food insecurity during the early COVID-19 period. The survey ran from 29 March to 12 April 2020 and used convenience sampling with paid advertising and partner listservs. The paper states that the survey had 3953 respondents including a pilot, that 59 respondents with out-of-state ZIP codes and 675 empty responses were removed, and that 3219 eligible responses remained. Those three printed values were checked and reproduce exactly (3953 - 59 - 675 = 3219, derived). Food insecurity status was assigned with the USDA six-item short-form module. The audit used only the canonical PMC JATS XML; no supplement or external registry source applies to this article.

## Audited Claims & Verbatim Quotes

The audit recomputed five checks from printed tables. The quoted table rows are reproduced from the canonical XML. Table A3 reports "Food Insecure in Previous 12 months 3086 0.188 0.007 0.390 0.174 0.197" and "Food Insecure Since COVID-19 3028 0.248 0.008 0.432 0.233 0.259". Table A5 reports "Job Loss 1.423 0.249 0.000 0.935 1.910" and "College Degree -0.567 0.200 0.005 -0.958 -0.176" for the newly food insecure model. Table A2 reports "Female 2274 (79.4) 1607 (78.0) 199 (85.4) 333 (81.6)" and "Male 539 (18.8) 424 (20.6) 28 (12.0)". The table footnote states that percentages use the number of respondents for each question and exclude missing data.

## Deterministic Forensic Verification

Check chk-1 and chk-2 (GRIMMER feasibility, Table A3). Printed values are n, mean and SD. For a binary 0/1 variable the mean is k/n for an integer count k. For row 1 (n = 3086, printed mean 0.188), the integer counts that round to 0.188 are k = 579, 580 and 581. The sample SD for k = 579 is 0.390473 (rounds to 0.390, matching the printed value). The sample SD for k = 580 is 0.390732 and for k = 581 is 0.390991, and both round to 0.391. Only k = 579 is therefore consistent with the printed SD. For row 2 (n = 3028, printed mean 0.248), the counts k = 750, 751 and 752 all give sample SDs that round to 0.432 (0.431741, 0.431934, 0.432127). Both rows are feasible, so both are recorded as REPRODUCED_CLEAN.

Derived standard errors (SD divided by the square root of n) are 0.007029 for row 1 and 0.007846 for row 2. These round to the printed 0.007 and 0.008.

Check chk-3 and chk-4 (regression consistency, Table A5, newly food insecure model). For Job Loss, the printed coefficient is 1.423 and the printed interval is 0.935 to 1.910. The derived centre is 1.4225, and the derived standard error from the interval half-width is 0.2487, which rounds to the printed 0.249. The derived z-statistic is 1.423 / 0.249 = 5.715, giving a two-sided p of about 1.1 x 10^-8, consistent with the printed 0.000. For College Degree, the printed coefficient is -0.567 with interval -0.958 to -0.176. The derived centre is -0.5670 and the derived standard error is 0.1995 (printed 0.200). The derived z-statistic is -2.835, giving p = 0.0046, which rounds to the printed 0.005.

Check chk-5 (contingency and column percentages, Table A2). The food secure column sums to 2060 across the five gender categories, the newly food insecure column to 233, and the consistently food insecure column to 408. The derived female percentages are 78.01, 85.41 and 81.62, against printed values of 78.0, 85.4 and 81.6. The derived male percentages are 20.58, 12.02 and 14.46, against printed values of 20.6, 12.0 and 14.5. Every derived value lies within 0.05 percentage points of its printed value. The rounding bound on each printed percentage is +/- 0.05, so these values are consistent with the printed counts. No values in this section were read from figure images.

Discrepancy not counted. For Table A3, a symmetric 95 percent interval built from the printed standard errors (1.96 x SE) gives an upper bound of 0.2014 for row 1 and 0.2634 for row 2, against printed upper bounds of 0.197 and 0.259. Both differ by 0.0044. The lower bounds agree with the printed values to rounding. The paper does not state a different interval method, and a survey-weighted or bootstrap interval could explain an asymmetry, so this was recorded as a discrepancy and not as a defect.

Other printed inconsistencies were noted and not counted. Table A4 repeats the column heading "Consistently Food Insecure" over the first data column, which the text describes as the prior-year distribution. Table A6 contains "1.89 = 1.96" and Table A11 contains "1.64-19.6", which appear to be transcription errors. Table A2 lists the ethnicity percentage for one column as "97.8 (0.02)". The pilot is described as included in the 3953 respondents, yet the exclusion arithmetic removes no separate pilot count.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed values to derived values for each check. The GRIMMER result for row 1 is sensitive to the integer count: only k = 579 reproduces the printed SD of 0.390, so a single count determines feasibility. For row 2 all three candidate counts (750, 751, 752) reproduce the printed SD, so that check does not depend on the count. For the Table A3 interval, the printed lower bound 0.174 implies a half-width of 0.01362 about the derived mean 0.187622, which corresponds to a standard error of 0.00695 under 1.96. The derived standard error is 0.00703, so the lower bound is consistent with the printed SE. The printed upper bound 0.197 implies a half-width of 0.00938, which corresponds to a standard error of 0.00479. No single standard error reproduces both printed bounds, which is why the upper-bound gap was recorded as a discrepancy and not as a reproduced value. The regression checks are sensitive to rounding only at the level of the printed decimals, and the printed Table A5 values fall inside the derived rounding bounds.

## Falsification Checks & Alternative Explanations

For each reproduced check the methods statement was located and cited. The t-test label in Table A3 describes the test family but does not state the interval method. The multinomial logit model is named in the text for Table A5. The percentage denominators are stated in the Table A2 footnote. Alternative explanations for the Table A3 upper-bound gap include survey weighting, a bootstrap interval, or a different variance estimator; none is stated in the paper, so the gap was not counted. The regression checks have no alternative explanation that would change the verdict, because the printed p-values and intervals agree with the printed coefficients and standard errors within rounding.

## Limitations & Scope of Verdict

The audit covers five deterministic checks on printed tables: two proportion-feasibility checks, two regression coefficient checks and one percentage check. It does not recompute the Table 2 odds ratios, the Table A4 chi-square, the Table A6 to A11 mean comparisons, or the non-parametric p-values, because the underlying respondent-level data are not in the canonical source. The verdict is REPRODUCED_CLEAN for the checked values only. It makes no claim about the survey design, sampling representativeness, or the Table A3 upper-bound discrepancy, which remains open for reviewer judgment.
