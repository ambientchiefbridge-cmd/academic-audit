# Audit Report: Analysis of adherence to a healthy lifestyle among vegetarian and non-vegetarian Peruvian university students: A cross-sectional survey

- Work ID: `educ-pmc10889614`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0299317`
- PMCID: `PMC10889614`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC10889614 (`pmc_pmc10889614`, SHA-256 `8e3e90172dfb1e32ad5e3aff29f0a60bdafa911607991252742225550fee5807`). The paper reports a cross-sectional survey of university students in Peru. The group sizes in its tables sum to 6,846: 3,119 men and 3,727 women, and 2,850 non-vegetarian, 2,281 semi-vegetarian and 1,715 vegetarian students. The tables examined are Table 2 (DEVS score distribution by characteristic, with p-values), Table 3 (characteristics by dietary pattern, with chi-square p-values), Tables 4 and 5 (adjusted odds ratios with 95% intervals) and Figure 1. Every value below is either printed in the table markup or derived by the auditor from printed values, and the text states which is which. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the printed p-values and counts in Table 3, and the printed p-values in Table 2. The Table 3 marital-status row in the printed markup reads "Marital status 0.051 Single 2731 95.8 2190 96.0 1621 94.5 Married 119 4.2 91 4.0 94 5.5". The Table 2 dietary-pattern row reads "Dietary pattern <0.001 ** Omnivore 2850 41.6 6.04 1.4". The methods state that "For comparative analysis, the chi-square or ANOVA test was performed." These quotes were extracted with the repository quote tool, and each sealed check carries its own source locators and cell bindings.

## Deterministic Forensic Verification

Nine contingency checks were sealed as REPRODUCED_CLEAN, one per Table 3 variable: sex, age, location of origin, place of residence, marital status, religion, faculty of study, parental education and BMI. Each check takes the printed counts as its table, binds every count to its printed cell, recomputes the uncorrected Pearson chi-square p-value, and compares it with the printed p-value. The derived chi-square statistics and degrees of freedom are: sex 60.59 (2), age 32.09 (4), location 26.91 (6), residence 121.31 (2), marital status 5.94 (2), religion 86.12 (2), faculty 44.44 (6), parental education 100.03 (4) and BMI 67.07 (6). The marital-status p-value recomputes to 0.0513, which matches the printed 0.051. The other eight recomputed p-values are below 0.001, matching the printed "<0.001"; the smallest is sex, at 7.0e-14, and the location value is 0.00015.

Count reconciliation is derived, not sealed as a separate check. For every Table 3 variable, the counts sum to the printed column totals 2,850, 2,281 and 1,715, and the row totals equal the Table 2 group sizes for that variable. The Table 2 dietary-pattern counts (2,850, 2,281, 1,715) are the same as those column totals.

Percentages in Table 3 were derived as count divided by column total. Seventy-four of the 78 printed percentages reproduce to one decimal. Four do not: vegetarian, age 26 years and older (printed 9.8, derived 9.854); vegetarian, parental education basic (printed 61.3, derived 61.224); non-vegetarian, parental education higher (printed 30.0, derived 30.070); and vegetarian, parental education higher (printed 22.7, derived 22.799). Each differs from its one-decimal bound by less than 0.1 point, and each row reconciles exactly to its printed counts. These four are recorded here and not entered as checks.

Table 2 p-values were recomputed from printed group n, mean and SD. These are one-way ANOVA F tests for location, dietary pattern, BMI, faculty and parental education, and a Student t-test for sex. The derived F and t values have no printed token, so the kernel cannot bind them, and these rows are recorded and not entered as checks. Location gives F(3, 6842) = 4.08 and p = 0.0067 against printed 0.007; over the half-unit rounding of each printed mean and SD, the recomputed p ranges from 0.0049 to 0.0087, which contains 0.007. Dietary pattern (F = 138.12), BMI (F = 13.87) and faculty (F = 8.75) are all below 0.001 as printed. For sex, the Student t is 5.35 on 6,844 df (p = 9.0e-8) and Welch's t is 5.37 on about 6,717 df (p = 8.1e-8); both are below 0.001. Age (printed 0.015, recomputed 0.0191, rounding range 0.0093 to 0.0362), residence (printed 0.062, recomputed 0.0726, range 0.040 to 0.124), marital status (printed 0.232, recomputed 0.2434, range 0.199 to 0.294) and religion (printed 0.242, recomputed 0.1929, range 0.119 to 0.296) each contain the printed value within the rounding range. The parental-education row does not. Its printed p is 0.04; the recomputed p is F(2, 6843) = 5.54 and p = 0.0039, and the rounding range of 0.0018 to 0.0086 excludes 0.04. Both values are below 0.05, so the significance decision is unchanged. This row is recorded and not entered as a check.

Odds ratios in Tables 4 and 5 were run through the kernel's log-ratio midpoint check at two decimals. Fifty-four rows were run: 24 in Table 4 and 30 in Table 5. None was flagged by the kernel. Six rows have a printed ratio more than 0.01 away from the exponential of the midpoint of the printed log interval: Table 4, women aged 26 years and older (printed 1.27, midpoint 1.258); Table 5, men overweight (0.81, 0.794), men obese (0.55, 0.538), women with foreign origin (1.19, 1.177), women low weight (0.83, 0.816) and women obese (0.77, 0.756). None of the 54 odds-ratio rows was sealed. One row sits near the 0.05 threshold: Table 5, men, Highlands (printed 0.81, interval 0.66 to 1.00, marker *), whose Wald-implied p is 0.047 from the printed interval. Men obese in Table 5 carries the printed marker ** (p below 0.01). Under the rounding of its printed interval, the Wald-implied p ranges from 0.0089 to 0.0124, so that marker depends on rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed check the mechanism is a recomputation from printed counts. The marital-status check is the most sensitive, since its printed p of 0.051 lies just above 0.05. The recomputed value is 0.0513, a difference of 0.0003 that is inside the half-unit rounding of 0.0005 at three decimals.

For the parental-education ANOVA, a printed p of 0.04 corresponds to F of about 3.22 on (2, 6843) df. Over the rounding range of the printed means and SDs, the recomputed F lies between 4.77 and 6.35, so an F of 3.22 is outside what rounding of the printed summaries can produce.

For the four Table 3 percentages that differ from their bounds, the single-count change that reproduces the printed value is vegetarian parental-education basic at 1,051 rather than 1,050. That change gives 61.28, which rounds to 61.3. It would make the printed basic row total 3,896 rather than the printed 3,895, so the single-count explanation conflicts with a printed total. No count-sum mismatch was found, so no single-cell typo is claimed.

## Falsification Checks & Alternative Explanations

For the sex comparison, the Student and Welch t-tests both give p below 0.001, so the printed marker does not depend on the variance assumption. The Table 2 ANOVA p-values were tested against rounding of the printed means and SDs; across that range the location, dietary-pattern, BMI and faculty p-values stay below 0.05. The methods text does not mention survey weighting, so unweighted counts were used. Each Table 2 variable's group sizes sum to 6,846, and each Table 3 variable's counts sum to the column totals, so no undisclosed exclusion is visible in those rows. Table 2 prints no overall mean or SD, so no subgroup weighted-mean conservation check was run. The odds-ratio midpoint differences in Tables 4 and 5 are consistent with an interval method other than a symmetric Wald interval; the methods do not state which method was used, so those rows were not forced into a finding.

## Limitations & Scope of Verdict

This audit covers the printed tables in the JATS XML. The one supplement listed in the source was not examined, and the raw survey data are not available. The nine sealed checks support REPRODUCED_CLEAN for the Table 3 chi-square p-values and their counts. They do not cover the odds ratios in Tables 4 and 5, the abstract or Figure 1. Table 2 ANOVA and t-test values were recomputed from rounded summary statistics, so those recomputations test the consistency of printed p-values with printed summaries, not the underlying data, and none was sealed. The verdict makes no claim about the design, measurement or interpretation of the study. Every number in this report was either printed in the paper or computed by the auditor from printed values.
