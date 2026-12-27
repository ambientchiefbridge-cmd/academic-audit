# Audit Report: The Interplay of Dietary Choline and Methyl Donors in Modulating Maternal Inflammation: Insights from Project Viva.

- Work ID: `nutr-pmc12264560`
- Track: `nutrition-epi`
- DOI: `10.1016/j.tjnut.2025.04.032`
- PMCID: `PMC12264560`
- Journal: The Journal of Nutrition

## Target Work & Canonical Source Anchors

The audited article is a cross-sectional analysis of 640 pregnant women in Project Viva, a cohort recruited in Eastern Massachusetts from 1999 to 2002. Mid-pregnancy dietary choline intake, from a 166-item food frequency questionnaire, is related to plasma IL-6, TNF-α and CRP measured in the third trimester. Tobit regression is used for IL-6 and TNF-α and linear regression for CRP, and the coefficients are reported on the natural-log scale with 95% confidence intervals. The checks use the full-text JATS XML of PMC12264560 (cached in the repository as the canonical source; the source identifier is `pmc_pmc12264560`). The article has no trial registration, so no registry comparison applies. Supplemental Table 1, Supplemental Figures 1 to 3 and the participant flow chart were not retrieved.

## Audited Claims & Verbatim Quotes

The audit compared the numbers in the abstract and Results text with Tables 1, 2 and 3. The Table 1 choline intake row prints a total mean of 324.5 (SD 64.6) with a range of 141.6-594.0, and the lowest quartile range as 144.6-281.6. The Results text states "Dietary choline intake was normally distributed with an estimated mean (SD) of 324.5 (64.6) mg/d (range: 145-594)". The Results also give the choline × betaine interaction for IL-6 as β −0.08 (95% CI −0.14, −0.02), which matches Table 3. The vitamin B12 interaction is given in the text as a 95% CI of −0.08 to 0.001, while Table 3 prints an upper bound of 0.002. The text states that "Nine of 10 (89.6%) women reported taking prenatal vitamins at the third-trimester timepoint"; Table 1 prints 76.7 for the prenatal vitamin row, under a second-trimester heading.

## Deterministic Forensic Verification

One check is sealed: a claim-consistency comparison of the total choline intake minimum between Table 1 (141.6) and the Results text (145). The gap of 3.4 mg/d exceeds the combined half-unit tolerance of 0.55 mg/d, so the check fails. Its verdict is FINDING_CONFIRMED on that single sound kernel failure.

The text-to-table comparisons were run as follows. Seven values were compared: the abstract IL-6 main-effect estimate, the abstract betaine interaction, the folate interaction, the mean choline intake (324.5, SD 64.6), the vitamin B12 interaction upper bound, the Discussion mean of 325 mg/d, and the range minimum. Four match exactly as printed. The vitamin B12 upper bound differs by 0.001, which equals the combined tolerance for three-decimal values, and the Discussion mean of 325 rounds 324.5 with a gap of 0.5, inside the tolerance of 0.55. Both are recorded as explained, not findings. The range minimum is the one sealed mismatch.

Table 1 was checked for internal arithmetic. The total column of each categorical block sums to the printed totals within rounding. The race and ethnicity blocks sum to 100.0, 100.0, 100.1, 100.0 and 100.2 across the total and four quartile columns, which is within the ±0.25 that five one-decimal terms allow. The quartile means for age, BMI, choline, betaine, vitamin B12 and folate average to the printed totals (vitamin B12 gives 10.25, printed 10.3 by half-up rounding), and the printed total minimum and maximum for betaine, vitamin B12 and folate equal the smallest and largest quartile values.

Percentages within the quartile columns of Table 1 were not tested by a kernel check. The quartile sizes are not printed. Quartile means average to the total only if each quartile holds 160 women, and under that assumption the pooled choline mean (324.53) and SD (64.56) reproduce, but the paper does not print 160 for any quartile, so the percentages were not counted against a denominator. This is recorded as inconclusive.

The text claim of nine of ten women taking prenatal vitamins cannot be bound to a numeric input, because the count is printed as the word "Nine" and the digit 9 appears nowhere else in the article. The printed 89.6% differs from the Table 1 total of 76.7%, but the text gives the third-trimester timepoint and Table 1 is labelled second trimester, so the two values are not compared as the same quantity. Both are recorded as inconclusive.

Tables 2 and 3 print coefficients with 95% confidence intervals but no standard errors or P values. Only CI containment and midpoint symmetry can be checked for those rows, and a regression check without a standard error or t value is not substantive. Every printed estimate lies inside its own interval, and the midpoints agree with the printed estimates within rounding. Those rows are recorded as untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the single sealed comparison. The table minimum and the text minimum are two printed values for the same quantity, and the quartile minimum of 144.6 sets a lower bound for the total minimum.

The counterfactual is derived from the printed quartile values. The total minimum cannot lie below the lowest quartile minimum, which is 144.6 mg/d. A total minimum of 141.6 would require a woman outside every quartile range, which is not possible for a partition of the same 640 women. The text value of 145 is the whole-number rounding of 144.6 and is consistent with the quartile data. The printed table value is therefore the one that does not reconcile.

The sensitivity of the other printed statistics to this value was also assessed. The mean and SD of the total do not depend on the minimum, and the maximum (594.0 and 594) agrees in both places. The regression estimates in Tables 2 and 3 use z-scored choline, so the raw minimum does not enter any coefficient. The headline impact is recorded as does not affect the headline.

For the vitamin B12 upper bound, the difference of 0.001 is one unit in the third decimal and equals the combined half-unit tolerance, so no sensitivity analysis is needed for that row.

## Falsification Checks & Alternative Explanations

Alternative explanations for the range discrepancy were considered. The Methods describe outlier removal only for the biomarker data, not for the dietary intake data, so a trimmed intake range is not stated. The table footnote gives n = 640 for every entry, and the text refers to the same 640 women. A different sample for the text is therefore not indicated. A typing error in one of the two printed values is possible, and the check does not establish which value was intended, only that the two printed values cannot both describe the same sample.

The statement that the unit of the coefficients is pg/mL is not sealed. Table 2 states that the outcomes are natural log-transformed, so the coefficients are on the log scale. Attaching pg/mL to them in the text is a labelling inconsistency with no kernel check.

The adjusted interaction estimate of β −0.07 (95% CI −0.13, −0.007) is stated in the text, and it is not printed in any table. It was not reproduced.

The Discussion's statement of an adequate intake of 425 mg/d for nonpregnant adults and of 450 mg/d for pregnancy refers to external reference values, which are not checked here.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one sealed claim-consistency failure. The rest of the article is limited by its reporting: the regression tables print no standard errors or P values, the quartile sizes are not printed, and the supplementary material was not retrieved. The percentages of Table 1 and the prenatal vitamin claim are recorded as inconclusive rather than clean. The verdict is not a statement about the study's design, its confounding control, or the interpretation of the interaction effects.

Counts for this audit: one sealed check (claim consistency, matched). Seven text-to-table comparisons: four match exactly, two agree within rounding tolerance, and one fails. Derived consistency tests on Table 1: quartile means reproduce the printed totals for six continuous rows, and the total minimum and maximum logic was checked for four rows, where only the choline minimum fails. Table 2 and Table 3 rows, all recorded as untested because no standard errors or P values are printed.
