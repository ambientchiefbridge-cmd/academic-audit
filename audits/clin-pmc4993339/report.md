# Audit Report: Long-term moderate calorie restriction inhibits inflammation without impairing cell-mediated immunity: a randomized controlled trial in non-obese humans.

- Work ID: `clin-pmc4993339`
- Track: `clinical-trials`
- DOI: `10.18632/aging.100994`
- PMCID: `PMC4993339`
- Journal: Aging

## Target Work & Canonical Source Anchors

The target article reports the immune and inflammatory outcomes of the CALERIE Phase 2 trial, a two-year, multi-center, randomized, single-blind trial of a 25 percent calorie restriction (CR) prescription compared with an ad libitum (AL) control. The article states that 218 adults were in the intention-to-treat cohort, with 143 in the CR arm and 75 in the AL arm (printed). It states that 220 were randomized, that 238 began baseline testing, and that 30 participants withdrew, 26 in the CR arm and 4 in the AL arm (printed).

Two canonical sources were used. The first is the PMC JATS XML record for PMC4993339, retrieved from the NCBI eutils efetch endpoint, with SHA-256 c8110f712b3cbeae6309ed387c24dd2872e90f2c266e2abc89b43b3621da596d. The second is the ClinicalTrials.gov record NCT00427193, retrieved from the v2 API, with SHA-256 8e74a14c291e69b97193eb947fa032936e5b3ff38a5ae3c56abbed1f3976070d. The registry record lists an actual enrollment of 238 (printed in the registry record).

The article has two tables and three figures in the main text, plus supplemental tables. Figure content was not used for any recomputation, and no value in this report was read off a figure image. The supplemental tables were not retrieved, so the Table 3A infection and allergy counts could not be examined. Each value below is labelled as printed (stated in the article or registry), derived (computed by this audit from printed values), or not used.

## Audited Claims & Verbatim Quotes

The Results section reports that 4 of 75 AL participants (5.3 percent) and 26 of 143 CR participants (18.2 percent) withdrew, and that the difference is p = 0.01. The test that produced this p-value is not named in the statistical methods. The verbatim source locators are recorded in the proof bundle and were produced with `desk.py quote`.

The second audited material is Table 1, the baseline race breakdown. For the CR arm, the printed counts are 111 White, 15 African American and 17 other, with printed percentages of 77.6, 10.5 and 11.9. For the AL arm, the printed counts are 57, 11 and 7, with printed percentages of 76, 14.7 and 9.3. The table also gives sex counts of 99 female and 44 male for CR, and 53 female and 22 male for AL. The sex counts sum to the arm sizes (derived), but the table gives no percentages for sex, so they were not used as a separate substantive check.

## Deterministic Forensic Verification

Withdrawal comparison (one check, chk-1). The 2 by 2 table was built from the printed counts: CR 26 withdrawn and 117 completed (143 total), AL 4 withdrawn and 71 completed (75 total). The derived p-values are 0.00890 for the uncorrected Pearson chi-square, 0.01181 for the two-sided Fisher exact test, and 0.01599 for the continuity-corrected chi-square. The printed p of 0.01 matches the uncorrected chi-square and the Fisher exact test at two decimals. The continuity-corrected value would print as 0.02 and does not match. The article does not name the test, so the match is reported under two standard schemes and not attributed to a specific method.

Printed percentages for the withdrawal counts were also checked. Derived values are 5.33 for 4 of 75 and 18.18 for 26 of 143, which print as 5.3 and 18.2, matching the text.

Race breakdown in the CR arm (chk-2). The printed counts 111, 15 and 17 sum to 143, the CR arm size (derived, and printed as n = 143 in the table header). The derived percentages are 77.62, 10.49 and 11.89, which print as 77.6, 10.5 and 11.9. The three printed percentages sum to 100.0.

Race breakdown in the AL arm (chk-3). The printed counts 57, 11 and 7 sum to 75, the AL arm size (derived). The derived percentages are 76.00, 14.67 and 9.33, which print as 76 (zero decimals), 14.7 and 9.3. The three printed percentages sum to 100.0.

Mean and SD entries in Table 2 and Table 1 were not used. The article gives p-values for between-group comparisons from mixed models adjusted for site, sex and BMI stratum, and the adjusted model estimates are not printed, so a deterministic recomputation was not possible from the printed summaries.

Weight-change percentages were compared with printed baseline means. The printed 7.6 kg net change at two years divided by the printed CR baseline mean of 71.8 kg gives 10.6 percent (derived), against a printed 10.4 percent. Because the article's percentage is likely a mean of individual percentage changes and not a ratio of means, this comparison is not a deterministic check and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two derivation paths used for the substantive checks: the withdrawal contingency test, and the arm-level race denominator reconciliations.

For the withdrawal p-value, the sensitivity to the choice of test is large relative to the printed precision. The uncorrected chi-square (0.00890) and the Fisher exact test (0.01181) both fall within the printed rounding interval for p = 0.01 (0.005 to 0.015), while the continuity-corrected value (0.01599) falls outside it. Under the kernel tolerance for two-decimal p-values, a row would be flagged only when the derived and printed values differ by more than 2 times the half-unit, that is, by more than 0.01. The uncorrected and Fisher values differ from 0.01 by 0.0011 and 0.0018, so neither would be flagged. The continuity-corrected value differs by 0.0060, which is below the 0.01 flag threshold and so would not be flagged by the tolerance, but it does not fall within the printed rounding interval.

For the race reconciliations, a one-person change in any printed count would move the sum away from the printed arm size. The printed counts sum exactly to the arm sizes, so no reconciling adjustment is needed. The percentages match at one decimal, and each percentage would have to move by more than 0.1 point (twice the 0.05 half-unit) to flag.

## Falsification Checks & Alternative Explanations

Registry outcomes. The ClinicalTrials.gov record for NCT00427193 lists four primary outcomes, which are core body temperature at 12 and 24 months and resting metabolic rate at 12 and 24 months. Its secondary outcome list includes TNF-alpha at 12 months, and its other outcomes list includes fat mass. The record does not list the white blood cell, CRP, ICAM-1, leptin, delayed-type hypersensitivity or vaccine-antibody outcomes that the article reports as its main findings. The record shows a post-completion update more than 30 days after the primary completion date, so it is not established whether the current outcome list reflects the original protocol. This mismatch was noted and not counted as a finding.

Enrollment wording. The registry lists an actual enrollment of 238. The article states that 238 began baseline testing and 220 were randomized. The Figure 1 caption describes 238 individuals as eligible. The article's wording of the 238 figure differs between the text and the caption, and the figure was not used for any count.

Conclusion wording. The Discussion and conclusion list neutrophils among the cell counts reduced by CR. The Results report the neutrophil difference at month 24 as a trend with p = 0.067, and the Results do not describe it as significant. The conclusion wording is not counted as a finding.

Table 1 footnote. The footnote states that there were no significant between-group differences for any listed variable. No test statistics or p-values are printed for those variables, so the claim could not be recomputed.

Infection rate direction. The Results describe lower respiratory infection as lower in CR (0.046 versus 0.015) and eye infection as higher in CR (0.00 versus 0.019). These directions are consistent only if the first value in each pair is the AL group. The article does not state the order. Because the supplemental table was not examined, the ordering could not be confirmed, and the comparison was not counted.

Alternative explanations were considered for the withdrawal result. Because the test is not named, a different test or a stratified analysis could also produce a p near 0.01. The reproduction under two standard schemes shows that the printed value is consistent with the printed counts, but it does not identify the method the authors used.

## Limitations & Scope of Verdict

The verdict covers three checks: one contingency reproduction of the withdrawal p-value and two arm-level race denominator reconciliations in Table 1. It does not cover the mixed-model analyses of CBC, inflammatory markers, DTH or vaccine responses, because adjusted estimates and standard errors needed to recompute them are not printed. It does not cover the figures, the supplemental tables, or the infection and allergy analyses, which were not examined in full. The verdict also does not cover the adequacy of the randomization, blinding, or outcome selection, which are outside deterministic checks.

The verdict is a statement that the printed counts and p-value in the examined text and tables are internally consistent under the checks listed. It is not a statement about the correctness of the trial's conclusions. The discrepancies in the falsification section are reported as observed, and none is counted as a finding under the rounding, alternative-denominator and test-scheme rules in the audit contract.
