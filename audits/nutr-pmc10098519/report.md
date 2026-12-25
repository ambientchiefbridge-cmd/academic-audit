# Audit report: nutr-pmc10098519

- Work ID: `nutr-pmc10098519`
- Track: `nutrition-epi`
- DOI: `10.1002/ejhf.2728`
- PMCID: `PMC10098519`
- Journal: European Journal of Heart Failure

## Target Work & Canonical Source Anchors

The target is a post hoc analysis of the EMPEROR-Reduced trial, which randomized 3,730 adults with heart failure with reduced ejection fraction to empagliflozin 10 mg daily or placebo. The paper examines body weight, grouped by baseline body mass index (BMI) into five categories, and their association with the primary outcome (cardiovascular death or hospitalization for heart failure), total heart-failure hospitalizations, a renal composite outcome and all-cause mortality. The canonical source is the PMC JATS full text cached for this audit (`pmc_pmc10098519`, SHA-256 `20c56753adce3739402ce2928cbb3d555fe2c800eb6b93b0b16ee784e74c06a6`). The supplementary appendix and the figure image files were not downloaded, and no supplementary file was retrieved. The article was received in August 2022, accepted in October 2022 and published online in November 2022. A correction notice dated 2023-06-05 was returned by the prior-scrutiny lookup. It concerns the oedema-stratified weight-change values, and it is recorded in `prior_scrutiny` in the proof.

## Audited Claims & Verbatim Quotes

Each claim below was tested against the printed numbers that support it. Quotations were taken from the cached full text with the quote tool, and en dashes in numeric ranges are restored from the source.

1. Table 1, sex, race and region rows, medical-history rows and heart-failure-treatment rows: the printed counts and percentages reproduce over the BMI-category denominators of 180, 1,038, 1,345, 774 and 393 (110 printed percentages in total).
2. Results, Effect of empagliflozin: the hazard ratios and 95% confidence intervals for the primary outcome, total heart-failure hospitalizations and the renal composite, stated for each BMI category, are reproduced as printed. The CI-containment check was used where an interval is given without a standard error.
3. Results, Weight change: the time-dependent hazard ratios per 1% weight loss or gain, with their printed P values, are reproduced as printed.
4. Results, Weight change: "Figure 2 shows weight change in patients with (n = 504, 13.5%) and without (n = 3226, 86.5%) peripheral oedema at baseline." The counts sum to the printed randomized total of 3,730, and the percentages reproduce.
5. Results, Weight change, adjusted mean changes by oedema status: the printed estimates lie at the midpoint of their confidence intervals within rounding (checked by hand). No standard error is printed, so no kernel mode tests these values.
6. Results, weight-loss counts: "313 (17.4%)" and "230 (12.8%)" for more than 5% weight loss, and "79 (4.4%)" and "69 (3.8%)" for more than 10% loss, are not checked by a kernel mode, because no denominator is printed. The implied denominators agree with each other (see the falsification section).

## Deterministic Forensic Verification

Twenty-one checks were sealed, all REPRODUCED_CLEAN. Four are contingency checks: three on Table 1 (sex, race and region; medical history; heart-failure treatment), which together cover 110 printed percentages, each bound to its count, its arm denominator and the printed percentage, and one on the oedema split. Every printed count and percentage reproduces at half-up rounding to one decimal. Seventeen checks are hazard-ratio interval checks: five for the primary outcome, five for total hospitalizations, one for the renal composite, and six time-dependent weight HRs. Each checks that the printed ratio lies at the midpoint of its log-scale interval and, where a P value is printed, that the P value agrees with the interval. The oedema split check reproduces the 504 and 3,226 counts, their sum of 3,730 and their percentages.

The interval checks use the kernel's log-ratio midpoint mode (`log_ratio_ci_midpoint`) on the printed ratio and confidence limits, at the number of decimal places the paper prints. The time-dependent weight HRs are reported with four decimal places, which is the precision the paper prints.

Table 1 also contains continuous rows (age, eGFR, HbA1c, BMI, haemoglobin, KCCQ, lipids, blood pressure and left-ventricular ejection fraction) printed as mean ± standard deviation. No overall mean is printed beside these rows in the text, so the arm-weighted conservation check could not be applied, and these rows are reported as untested. The Table 1 P values are not recomputed, because the test statistics are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The one unsealed disagreement that bears on interpretation is internal to the Results text. Under Weight change, the paper gives the adjusted mean change at week 12 for patients without baseline oedema as +0.29 kg (95% CI 0.11 to 0.47) for empagliflozin and -0.68 kg (95% CI -0.86 to -0.50) for placebo. The Discussion states that patients without oedema lost weight with empagliflozin but not with placebo, which describes the opposite arm ordering. The corrigendum published on 2023-06-05 replaces the Results sentence with -0.68 kg for empagliflozin and +0.29 kg for placebo in that group, and with -1.17 kg versus -0.90 kg in the oedema group. The cached text predates the corrigendum. Both printed sets of values have intervals whose midpoints match the printed estimates, so the disagreement is one of arm assignment in the text and not of arithmetic. A kernel mode cannot test a direction claim against a printed value, so the item is reported and not sealed.

The implied denominators for the weight-loss counts give a sensitivity range. The percentages 17.4% and 4.4% for empagliflozin, combined with the counts 313 and 79, restrict the denominator to 1,794 to 1,804. The percentages 12.8% and 3.8% for placebo, with counts 230 and 69, restrict it to 1,793 to 1,803. The two ranges overlap closely and are consistent with about 1,800 patients per arm with week-52 weight data. This is an inference, so the counts are not sealed.

## Falsification Checks & Alternative Explanations

Several benign explanations were considered for each unsealed item. For the oedema direction disagreement, a transcription error in the manuscript is the most likely cause, and the published corrigendum is consistent with that account. The alternative that the Results values are correct and the Discussion is wrong is ruled out by the corrigendum, which changes the Results text and not the Discussion. For the weight-loss counts, a different denominator (such as the number with week-52 data rather than all randomized patients) would change the implied percentages. The overlapping ranges make the denominator near 1,800 the most plausible value, but the paper does not print it, so no count is sealed.

The rounding of printed percentages was tested for each cell. Where a printed percentage falls on a rounding boundary, the half-up convention was applied, and the cell reproduced under that convention. Each hazard-ratio interval was tested for containment of the printed ratio. Every printed ratio lies inside its interval, and each interval that excludes 1 agrees with its printed P value below 0.05. The two all-cause mortality rows with printed P values of 0.25 and 0.57 have intervals that contain 1, and no contradiction was found.

Supplementary material was not retrieved, and the figure images were not examined. Values that appear only in figures, including the curves in Figures 2 to 5, were not checked. The prior correction is recorded as a published correction, and its existence does not by itself indicate an error in the sealed checks.

## Limitations & Scope of Verdict

The verdict covers the 21 sealed checks on the text and the single table in the cached full text. It does not cover the supplementary appendix, the figure images, the continuous rows of Table 1 or the Table 1 P values. The weight-loss counts and the oedema direction disagreement are reported as unsealed items. No check was run against the trial's individual participant data, which were not available. The reproduction of the printed percentages shows that the table is internally consistent at the printed precision and does not establish the accuracy of the underlying data or analysis. The REPRODUCED_CLEAN verdict is the tool's outcome for the sealed checks and is not a statement about the whole paper. The prior correction, dated 2023-06-05, was published before this audit and is recorded for context.
