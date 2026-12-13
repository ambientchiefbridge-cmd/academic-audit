# Audit Report: Nurse Coaching and Mobile Health Compared With Usual Care to Improve Diabetes Self-Efficacy for Persons With Type 2 Diabetes: Randomized Controlled Trial.

- Work ID: `clin-pmc7076411`
- Track: `clinical-trials`
- DOI: `10.2196/16665`
- PMCID: `PMC7076411`
- Journal: JMIR mHealth and uHealth

## Target Work & Canonical Source Anchors

This audit covers a two-arm randomized controlled trial comparing nurse health coaching with wearable activity tracking against usual care in adults with type 2 diabetes. Two canonical sources were used: the PMC JATS full text (`pmc_pmc7076411`, SHA-256 beginning `c54e22d0`) and the ClinicalTrials.gov record for NCT02672176 (`ctgov_nct02672176`, SHA-256 beginning `9ceabdf6`). The registry record lists an actual enrollment of 319, which matches the 319 participants the article reports as analyzed. The article reports 161 usual care and 158 intervention participants.

The cached full text contains one table (Table 1, participant characteristics) and no figures. The multimedia appendices that hold the difference-in-differences tables, the mixed-model estimates, and the CONSORT diagram were not in the cached bundle, so the trial's outcome estimates are outside the checks below. Printed values are taken from the article text, the table, or the registry record. Derived values were computed in this audit from those printed values. No values were read off a figure image.

## Audited Claims & Verbatim Quotes

Claim 1 is the trial registration, stated in the Methods: the study was "registered at ClinicalTrials.gov ( NCT02672176 )". The JATS extraction inserts spaces inside the parentheses; the locator retains the extracted form.

Claim 2 is the arm-level age summary in Table 1: "Age (years), mean (SD) 59.07 (11.4) 59.18 (11.5) 58.96 (11.3) .87". The printed columns are total, usual care, and intervention.

Claim 3 is the Table 1 chi-square p-value for annual income: "Annual income, n (%) (N=276) .06".

Claim 4 is the Table 1 p-value for gender: "Gender, n (%) (N=313) .97".

Claim 5 is the Table 1 p-value for education: "Education, n (%) (N=315) .89".

The Methods name the tests used for these comparisons: "Student t test, Wilcoxon signed rank test, chi-square test, and Fisher exact test, as appropriate."

The registry record lists three primary outcomes, each a diabetes self-efficacy measure using the DES-SF at baseline, 3 months, and 9 months. The article names diabetes self-efficacy as its primary outcome.

## Deterministic Forensic Verification

Five checks were run. All five returned REPRODUCED_CLEAN.

Check 1 compared the registry record with the article (`registry_diff`). The printed registry primary outcomes are DES-SF measures at baseline, 3 months, and 9 months. The article's stated primary outcome is diabetes self-efficacy measured with the DES-SF. The derived token overlap between the article's outcome wording and the registry measures is 0.9. The printed registry enrollment is 319 and the analyzed n is 319, a derived ratio of 1.0. The printed study start is 2016-02 and the first submission is 2016-01-20; the derived registration-to-start interval is 12 days before start, so the registration is not retrospective under a 90-day threshold. No divergence was recorded.

Check 2 reconciled the age summary across the two arms (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`). The printed values are usual care n = 161, mean 59.18, SD 11.5; intervention n = 158, mean 58.96, SD 11.3; and total n = 319, mean 59.07, SD 11.4. The arm n values sum to 319, which equals the printed total. The derived weighted mean is 59.071, inside the rounding band of the printed 59.07. The derived feasible range for the total SD is 11.334 to 11.434, which contains the printed 11.4.

Check 3 recomputed the income p-value (`contingency`). The table has the usual care counts 29, 29, 29, 17, and 32 across five income bands and the intervention counts 15, 37, 27, 30, and 31. The derived row totals are 136 and 140, and the derived column totals are 44, 66, 56, 47, and 63, matching the printed total column. The derived uncorrected Pearson chi-square is 9.0512 on 4 degrees of freedom, with p = 0.0598, which rounds to the printed .06.

Check 4 recomputed the gender p-value (`contingency`). The counts are 75 female and 84 male for usual care, and 73 female and 81 male for intervention. The derived column totals are 148 and 165, matching the printed totals. The derived uncorrected chi-square is 0.0017 on 1 degree of freedom, with p = 0.9671, which rounds to the printed .97. The Yates-corrected and Fisher values were both 1.0 in this audit; the printed value agrees with the uncorrected test only.

Check 5 recomputed the education p-value (`contingency`). The usual care counts are 20, 56, 19, 29, and 35 and the intervention counts are 16, 53, 21, 34, and 32 across the five education categories. The derived column totals are 36, 109, 40, 63, and 67, matching the printed totals. The derived uncorrected chi-square is 1.1297 on 4 degrees of freedom, with p = 0.8895, which rounds to the printed .89.

The bundle contains five substantive checks, all clean.

![Mechanism diagram of the five verified checks](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No check in this bundle is a defect, so no counterfactual is claimed. The sensitivity observations below concern how the printed numbers depend on the denominator and the test chosen.

The gender row shows a denominator pattern. Its printed percentages use the non-missing arm totals of 159 and 154 (derived: 75/159 = 47.2 percent). Using the full arm sizes of 161 would give 75/161 = 46.6 percent (derived), which does not match the printed 47.2. The comorbidity row uses the full arm sizes instead (derived: 55/161 = 34.2 percent). Each row is internally consistent with one stated denominator, so this is recorded as a presentation pattern and not counted.

The printed p-values depend on the test. The gender value matches only the uncorrected Pearson chi-square (derived 0.9671), not the Yates-corrected value (1.0). The income and education values match the uncorrected test as well. Because the Methods list the tests without saying which one was used for each row, the checks assume the uncorrected Pearson test, and that assumption is stated here.

The registry check is sensitive to the outcome wording. The article's outcome is matched to the registry by token overlap (0.9, derived), not by a verbatim comparison, and the token threshold in the verifier is 0.25. The result would change only if the article had named a different outcome.

## Falsification Checks & Alternative Explanations

Several printed values differ from their own counts or from the text. None was counted as a finding. Each is listed with the reason.

The comorbidity p-value is printed as .88. The derived uncorrected chi-square p is 0.8358 (.84) on 3 degrees of freedom. Both values are above .05, so the significance decision is the same. A different test, not named in the Methods, could produce .88; this was not pursued.

The p-values for the four current health tracking rows are printed as .31 (blood glucose), .25 (physical activity), .46 (nutrition), and .42 (sleep). The derived uncorrected chi-square p-values are 0.98, 0.10, 0.96, and 0.82. The rows are not mutually exclusive categories and the printed test is not named. All printed and derived values are above .05, so no decision changes.

The age p-value is printed as .87. The derived pooled t-test gives t = 0.1723 and p = 0.8633 (.86), and the Welch test gives the same value. The difference is 0.007 on the p scale and does not change the decision.

The education, race, ethnicity, and experience p-values were checked in part. The printed experience p-value .74 compares with a derived 0.7349 (.73), a miss of 0.0001 below the rounding bound and so not counted.

The intervention arm's physical activity share is printed as 29.8 percent. The derived share is 47/158 = 29.747 percent, a miss of less than 0.2 point. The race row's "Other" share for the total is printed as 9.7 percent, and the derived share is 30/311 = 9.646 percent, a miss of less than 0.2 point.

The experience row header reads N = 317, but its counts sum to 319 (63 + 256). The printed total share of 19.8 percent compares with a derived 63/319 = 19.749 percent. The miss is under 0.2 point, and the header N is recorded as a discrepancy only.

The 3-month difference in diabetes self-efficacy is printed as 0.34 (95% CI -0.15 to 0.53) and described as a significant improvement. A confidence interval centred on 0.34 would have a lower bound of 0.15, since the midpoint of 0.15 and 0.53 is exactly 0.34 (derived). The printed minus sign is therefore inconsistent with both the point estimate and the stated significance. This is a single-cell discrepancy that the other numbers and the text contradict, so it is not counted.

The 3-month mixed-model estimate for the same outcome is printed as 0.50 (95% CI 0.07 to 1.1). The derived half-widths are 0.43 below and 0.60 above the estimate. The confidence-interval method is not named, and the appendix containing the model output was not fetched, so this asymmetry is recorded and not counted.

The text describes perceived stress (0.59, 95% CI 0.03 to 1.16) as a "trend," although the interval excludes zero. This is a wording question, not a numeric one, and is not counted.

The smart-goal shares for the intervention arm are printed as 70.7 percent for physical activity (103 of 147). The derived share is 103/147 = 70.07 percent. The other printed shares (25.2 and 4.8 percent) and the count total are consistent with 70.1, and the printed three shares sum to 100.7 rather than 100. This single-cell discrepancy is not counted.

Retention is printed as 89.9 percent. The derived share is 287/319 = 89.97 percent, a miss of 0.07 point. Not counted.

The baseline mean steps are 23,770 in the Results and 23,700 in the Discussion. Both values round to 11.9 miles under the average stride implied by the article's own figures (derived: 19.6 miles divided by 39,167 steps, about 0.0005 miles per step). The 70-step difference is recorded and not counted.

The registry record was last updated on 2019-10-23, which is 664 days after the printed primary completion date of 2017-12-31 (derived). The verifier computed a flag for the post-completion update but recorded no divergence. The results section was first posted on 2019-09-16. Recorded for the reader; not counted.

Alternative explanations for these items include transcription error, a test not named in the Methods, and a denominator convention that the article does not state. The bundle does not decide among them.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers five checks: the registry comparison, the age subgroup reconciliation, and the chi-square p-values for income, gender, and education. It does not cover the difference-in-differences estimates, the mixed-model estimates, the PHQ-9, perceived stress, or PROMIS outcomes, the step counts, or the sample-size power calculation. Those values appear in the multimedia appendices, which were not in the cached bundle, or require an effect size that the article does not print.

The chi-square checks assume the uncorrected Pearson test, which matched every printed p-value that was reproduced. The verdict does not establish which test the authors ran for each row. The registry check uses the article's stated outcome wording and the registry's printed measures, so it does not test whether the analysis itself followed the registered protocol. The discrepancies listed above are recorded as observations and are not characterized further.
