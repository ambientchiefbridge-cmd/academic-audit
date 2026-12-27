# Audit Report: Association Between Sleep Duration and Depressive Symptoms Among U.S. Adults

- Work ID: `nutr-pmc13570729`
- Track: `nutrition-epi`
- DOI: `10.7759/cureus.114486`
- PMCID: `PMC13570729`
- Journal: Cureus

## Target Work & Canonical Source Anchors

- `pmc_pmc13570729` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13570729&retmode=xml` (SHA-256: `da367dd5d01551e07fda4c6e125074e25d65d20f408e1c1b119321a3ae5dce0a`)

The paper is a cross-sectional analysis of 3,727 adults aged 18 or older from the redesigned NHANES August 2021 to August 2023 cycle. Depressive symptoms were defined as a PHQ-9 score of 10 or higher. Weekday or workday sleep duration was grouped into four categories, with seven to eight hours as the reference. The adjusted odds ratios come from a survey-weighted logistic regression with a design degrees-of-freedom value of 15, stated in the footnote to Table 2. The paper reports a prevalence of 13.2 percent overall and gives the participant flow: 11,933 merged records, 8,153 adults, and 3,727 analysed, which is 45.7 percent of eligible adults. The source used for every check is the JATS full-text record cited above; the NHANES public files were not downloaded.

## Audited Claims & Verbatim Quotes

The principal claims are the adjusted odds ratios for sleep of five hours or less (3.21, 95% CI 2.18-4.75, p<0.001), six hours (1.59, 95% CI 1.02-2.48, p=0.041) and nine hours or more (1.22, 95% CI 0.96-1.54, p=0.098). The Results text and the Abstract repeat these values. The verbatim anchor for the first row of Table 2 reads "6.38 <0.001" within the table, and the footnote states "Design df = 15 (30 primary sampling units, 15 strata)". The methods state "Statistical significance was defined as a two-sided p-value <0.05". Each sealed check quotes its own table row through the quotation tool, so the printed t statistic, p-value and degrees of freedom are bound to exact tokens in the source.

The text and the Abstract agree with Table 2 for the three sleep rows, the female sex row (1.44, 1.09-1.90, p=0.014), the BMI row (1.02, 1.01-1.04, p=0.013) and the poverty-income ratio row (0.77, 0.71-0.84, p<0.001). The predicted-margin values in the text (26.7, 16.0, 11.0 and 12.9 percent) are model-based quantities. They are not the same quantity as the descriptive prevalences in Table 1 (28.2, 17.6, 10.2 and 14.4 percent), so the two sets were not compared with each other.

## Deterministic Forensic Verification

Table 2 prints 20 rows with a t statistic and a p-value. Nineteen of them are testable. The age row (0.98, 0.97-0.98, t -7.34) is untested, because its odds ratio is printed to two decimals and no precision finer than that can reproduce its t statistic. Each testable row was recomputed as a two-sided t test with 15 degrees of freedom. Ten were sealed as the nhst check type, which is the cap of passing rows per check type: the three sleep-duration rows, the female, other Hispanic, non-Hispanic Asian, former smoking, current smoking, BMI and poverty-income ratio rows. Nine were recomputed by hand and not sealed for that reason.

Every printed p-value reproduces from its printed t statistic and 15 degrees of freedom once the t statistic is allowed its half-unit rounding interval. Values derived from the printed t were computed as follows. For t = 6.38, 2.24, 2.78, -1.95, -2.10, -0.51, 1.83, 2.80 and -6.55, the two-sided p-values are below 0.001, 0.0407, 0.0140, 0.0701, 0.0531, 0.6175, 0.0872, 0.0135 and below 0.001 respectively. The sealed rows show these values with the printed t and p-value.

Two rows sit near their rounding thresholds. For the 9-hour row, t = 1.77 gives p = 0.0970 at the printed value. Across the t rounding interval of 1.765 to 1.775, p runs from 0.0962 to 0.0979, which contains the printed 0.098 at its upper end. For the current-smoking row, t = 1.83 gives p = 0.0872, and the interval 1.825 to 1.835 gives p from 0.0864 to 0.0880, which overlaps the printed 0.088 at its lower end. Both rows are inside the rounding tolerance, so they are not findings. Both were sealed.

The remaining nine testable rows were checked by hand over their t rounding intervals, and each printed p-value falls inside the derived range: mexican American 0.283 (derived range 0.2824 to 0.2866); non-Hispanic Black 0.119 (0.1167 to 0.1187); other or multiracial 0.822 (0.8174 to 0.8250); less than ninth grade 0.519 (0.5161 to 0.5224); ninth to eleventh grade 0.952 (0.9490 to 0.9569); some college 0.954 (0.9490 to 0.9569); college graduate 0.970 (0.9647 to 0.9725); former alcohol use 0.275 (0.2742 to 0.2783); current drinker 1.000 (t = 0.00). The design degrees of freedom of 15 is stated in the footnote, so no unstated degrees of freedom are assumed.

The printed confidence intervals are consistent with the same t distribution. Using the 97.5th percentile of the t distribution with 15 degrees of freedom (2.1314) rather than 1.96, the standard error implied by each interval reproduces the printed t statistic within rounding. For example, the sleep-of-five-hours-or-less interval implies t = 6.38, the same as the printed value. The linear trend (OR 0.73 per category, 95% CI 0.64-0.84, p<0.001) has no printed t statistic. Its interval implies a z statistic of about -4.5 under the normal reference, and a t-based value of about -4.9 with 15 degrees of freedom, so p<0.001 holds under either reference. This row is untested rather than sealed.

The predicted margins from the same model have interval midpoints of 26.65, 16.0, 11.0 and 12.95 percent. These match the printed 26.7, 16.0, 11.0 and 12.9 within rounding. The last value sits at the rounding boundary, so it is consistent but not separately sealed.

Table 1 counts were summed. In each variable block, the unweighted counts add to the column totals: 299, 308, 2,163 and 957, which total 3,727. These sums reconcile, but the printed percentages are survey-weighted and cannot be reproduced from unweighted counts. The Table 1 sums are therefore count-only arithmetic and are not substantive checks. The weighted percentages in each block sum to 100 within rounding, for example 52.8 plus 47.2 for sex in the first column. The weighted overall prevalence of 13.2 percent needs the weighted group shares, which are not printed, so it is untested.

The participant flow reconciles arithmetically. 8,153 eligible adults minus 2,698 with missing PHQ-9 and 1,728 with other missing data gives 3,727, and 2,698 divided by 4,426 total exclusions is 61.0 percent, as the text states. These are arithmetic checks and are not kernel checks.

Counts: Table 2 rows run, 19 testable rows, of which 10 were sealed and 9 recomputed by hand. One row (age) was untested. Sealed checks: 10. Checks reported as substantive for the verdict: 10 nhst checks, all passing.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the chain from the JATS source to the sealed t-based recomputation. Each printed t statistic and p-value was bound to a quoted table row, and the design degrees of freedom were bound to the footnote. Rounding sensitivity was derived for every row from the half-unit interval of its printed t statistic. For the 9-hour row, the printed p-value is reproduced only at the upper edge of that interval (t of about 1.765 to 1.767), and for the current-smoking row only at the lower edge (t of about 1.825 to 1.828). Neither row would cross a printed threshold under a t value outside its printed rounding interval. Degrees of freedom other than the stated 15 were not used as an alternative, because the footnote states 15. Sensitivity of the adjusted odds ratios to the choice of covariates was not tested, because the model specification is printed in full.

## Falsification Checks & Alternative Explanations

The methods quote on tailedness was used for each nhst check, and every check was run as two-sided. The paper states that significance was defined as a two-sided p-value below 0.05. No alternative one-sided p-value reproduces any printed value, and the one-sided values would be about half the printed values, which none of the printed values match.

Alternative denominators were considered for the Table 1 percentages. The paper states that the percentages are survey-weighted, so the unweighted counts were not used to test them. For the trend row, the interval yields a z of about -4.5 under a normal reference and a t-based value of about -4.9 with 15 degrees of freedom. Both give p<0.001, so the printed p-value does not depend on which reference is used. For the testable Table 2 rows, the stated t reference with 15 degrees of freedom reproduces the printed p-values within rounding, which is the stated basis of the model.

The complete-case exclusion of 1,728 participants with other missing data and 2,698 with missing PHQ-9 is disclosed. Selection bias from these exclusions is a limitation named by the paper. It is not a recomputation issue and was not tested.

## Limitations & Scope of Verdict

The verdict covers the internal consistency of Table 2, the Abstract and the Results text with the JATS full-text record. It does not cover the NHANES public files, which were not downloaded, so the underlying survey weights, design variables and recoded covariates were not recomputed. The Table 1 percentages are survey-weighted and cannot be reproduced from the printed counts. The age row and the linear trend row were not sealed, for the reasons stated above. The sealed checks show that the printed statistics agree with one another. They do not show that the model specification or the survey analysis is correct. The paper describes its design as cross-sectional, and the audit makes no causal claim about sleep duration.
