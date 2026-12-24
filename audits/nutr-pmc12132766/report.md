# Audit Report: Associations of a Composite Stress Measurement Tool With Cardiovascular Risk Factors and Outcomes

- Work ID: `nutr-pmc12132766`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.123.033752`
- PMCID: `PMC12132766`
- Journal: Journal of the American Heart Association (2025)

## Target Work & Canonical Source Anchors

The canonical source is the JATS full-text XML for PMC12132766, cached by the desk tool from the PMC efetch endpoint (`pmc_pmc12132766`, source kind `jats_xml`). The study analyses the Dallas Heart Study (DHS) phase 2 cohort. The Results and Methods state that DHS phase 2 included 3403 participants and that the final study population is 2975 participants after exclusion of prevalent cardiovascular disease and missing stress data. This stated denominator of 2975 is the one used by every Table 1 percentage that reproduces.

The paper contains three printed tables and a set of hazard ratios given in the Results text. Table 1 gives baseline characteristics as n (%). Table 2 gives standardized regression coefficients (beta, SE, p) for the composite stress score against 14 measured variables, in two models. Table 3 gives odds ratios with 95 percent CIs and p values for five cardiovascular risk factors and coronary calcium, in two models. Model 1 adjusts for age, sex, race and ethnicity. Model 2 adds income and education. The six hazard ratios in the Results text (ASCVD, global CVD and all-cause death, each in two adjustment sets) were checked against their printed CIs.

Supplementary Tables S1 to S4 and Figures S1 to S5 are referenced by the paper but are not in the cached source, so they were not examined. No value was read off a figure image. Printed values come from the JATS table cells and body text. Derived values were computed by the auditor from printed values using the desk kernel or direct arithmetic, and each derived value is labelled as derived where it appears.

## Audited Claims & Verbatim Quotes

Each quote below was extracted with `desk.py quote` and is stored as a source locator in `proof.json`.

- Denominator: "The final study population included 2975 participants" (Methods section).
- Abstract sample size: "(n=2685)".
- Table 1, Full-time job: "1659 (5)".
- Table 1, Hypertension: "151 (51)".
- Table 1, Current drinker: "868 (30)".
- Table 1, education block: "422 (14)" through "271 (9)", with the Methods sentence "Education was divided into 4 groups".
- Table 1, income block: "477 (16)" through "1017 (34)", with the Methods sentence "Household income level was categorized into 4 groups".
- Table 2, Model 1, Time in moderate to vigorous physical activity: "1.37 (0.07)" with printed p "0.07".
- Table 2, Model 1, Left ventricular mass: "0.89 (0.79)" with printed p "0.29".
- Table 2, Model 2, HOMA-IR: "0.26 (0.11)" with printed p "0.04".
- Methods: "Linear and logistic regression models were used to determine associations".
- Table 2 footnote: "Model 1: age, sex, race and ethnicity".

## Deterministic Forensic Verification

Rows run: 71. Rows sealed as FINDING_CONFIRMED: 9. The remaining 62 rows reproduced within the kernel's half-unit rounding tolerance, satisfied the printed inequality, or (for one stated category) are explained by the paper's own Methods. Those 62 rows are not sealed as individual checks.

Sample size: the Abstract states that 2685 participants were included, and the Methods state a final study population of 2975. Both sentences give the same inclusion criteria. The difference is 290 people (derived), and the row is sealed.

Table 1 percentages: 22 rows were run through the contingency kernel with reported percentages at zero decimals against the stated denominator of 2975. Nineteen reproduce within rounding (for example, 1210 gives 40.67 percent and prints 41; 1498 gives 50.35 percent and prints 50). Three do not and are sealed: Full-time job (1659 prints 5), Hypertension (151 prints 51) and Current drinker (868 prints 30).

Table 1 count sums: four rows were run through the claim-consistency flow mode with unit "people" and the stated total of 2975. Sex (1210 plus 1765 equals 2975) reproduces. Education (422, 590, 1551 and 271 sum to 2834) and income (477, 464, 754 and 1017 sum to 2712) are sealed, because the Methods define exactly four groups for each and all four groups are printed. Race (1457, 1010 and 438 sum to 2905, 70 short) is not sealed: the Methods name an "other" race category that Table 1 does not print, so the residual of 70 corresponds to a stated category.

Table 2 p values: 28 rows were run (14 per model). For the 14 rows with a printed exact p value, the regression consistency kernel was run with the printed beta and SE, a normal reference and two-decimal rounding. Eleven reproduce. Three are sealed: Model 1 Time in moderate to vigorous physical activity, Model 1 Left ventricular mass and Model 2 HOMA-IR. For the 14 rows printed as an inequality (for example, "<0.0001" or "<0.01"), the two-sided normal p was derived from beta and SE and checked against the bound. All 14 are consistent with the bound, but two sit near it. Model 1 HOMA-IR is printed as below 0.001; its derived p is 0.00097, with rounding bounds of 0.00042 to 0.00197. Model 2 HbA1c is printed as below 0.01; its derived p is 0.0124, and the bound is reached only at the upper end of the rounding range (derived p from 0.00025 to 0.0719).

Table 3 odds ratios: ten rows were run through the log-scale CI midpoint and CI-versus-p decision kernel. All ten reproduce, and no CI-based decision conflicts with its printed p. The kernel does not test the magnitude of an odds-ratio p value. Derived Wald p values from the printed CIs (not kernel-tested) lie inside the printed rounding intervals for the rows checked. Model 1 current drinker is printed as 0.11 with a derived range of 0.059 to 0.151. Model 1 coronary artery calcium is printed as 0.08 with a derived range of 0.048 to 0.095.

Text hazard ratios: six rows were run through the same kernel. All six reproduce as log-scale midpoints of their printed CIs.

Sealed checks (all FINDING_CONFIRMED, tier 2):

1. `chk_t1_fulltime_pct`, contingency, CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk_t1_hypertension_pct`, contingency, CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk_t1_drinker_pct`, contingency, CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. `chk_t1_education_flow`, claim-consistency flow, CLAIM_CONSISTENCY_MISMATCH.
5. `chk_t1_income_flow`, claim-consistency flow, CLAIM_CONSISTENCY_MISMATCH.
6. `chk_t2_mvpa_m1_p`, regression consistency, REGRESSION_CI_STAT_IMPOSSIBILITY.
7. `chk_t2_lvm_m1_p`, regression consistency, REGRESSION_CI_STAT_IMPOSSIBILITY.
8. `chk_t2_homa_m2_p`, regression consistency, REGRESSION_CI_STAT_IMPOSSIBILITY.
9. `chk_abstract_n`, claim-consistency matched values, CLAIM_CONSISTENCY_MISMATCH.

Text observation, not run through a kernel. The Abstract states P<0.01 for each listed association in models adjusted for income and education, and the list includes high-sensitivity C-reactive protein. Table 2 Model 2 prints P = 0.03 for that marker (0.07, SE 0.03). The kernel has no mode that compares an inequality with a printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how each sealed check was tested: printed values enter the kernel, and the kernel compares them with a recomputed value. All recomputed values are derived.

Table 1, Full-time job. The printed count of 1659 gives 55.76 percent of 2975. The printed 5 percent would need a count of 134 to 163 at that denominator (derived bounds 133.9 to 163.6). A single digit change in the printed percentage (5 to 56) would reproduce the count. The paper does not state which value is intended.

Table 1, Hypertension. The printed count of 151 gives 5.08 percent. The printed 51 percent would need a count of 1503 to 1532 (derived bounds 1502.4 to 1532.1). The count 1510 gives 50.76 percent, which rounds to 51, so a single dropped digit would reproduce the printed percentage. The count 151 itself gives 51 percent only at denominators from 294 to 299 (derived), which the paper does not print. The paper does not state which value is intended.

Table 1, Current drinker. The printed count of 868 gives 29.18 percent. The printed 30 percent would need a count of 878 to 907 at a denominator of 2975 (derived bounds 877.6 to 907.4). The count 868 gives 30 percent only at denominators from 2846 to 2942 (97 integers, derived). A missing-data denominator would be one such value, but the paper prints no drinking-status denominator.

Table 1, education and income. Education counts sum to 2834, which is 141 short of 2975 (derived 4.74 percent). Printed education percentages sum to 95. They reproduce at any integer denominator from 2955 to 3011 (57 values, derived), which includes the stated 2975 and excludes 2834. Income counts sum to 2712, which is 263 short (derived 8.84 percent). Printed income percentages sum to 91. They reproduce at any integer denominator from 2957 to 2993 (37 values, derived), which includes the stated 2975 and excludes 2712. The paper prints no missing-data row for either variable.

Table 2, Model 1, Time in moderate to vigorous physical activity. Beta -1.37 with SE 0.07 gives t of -19.57 (derived), a p value below 0.0001. The printed p of 0.07 would require an SE near 0.75 (derived p of 0.068 at SE 0.75). An SE of 0.70 gives p of 0.050 (derived). The two printed values cannot both be right with beta -1.37.

Table 2, Model 1, Left ventricular mass. Beta 0.89 with SE 0.79 gives t of 1.13 and a two-sided p of 0.254 to 0.266 over printed rounding bounds. The printed 0.29 matches the Model 2 value for this row (derived p 0.288 for 0.84 with SE 0.79). The conclusion of no significant association at 0.05 is the same under either value.

Table 2, Model 2, HOMA-IR. Beta 0.26 with SE 0.11 gives t of 2.36 and a two-sided p of 0.012 to 0.027 over printed rounding bounds. The printed p of 0.04 reproduces only near 10 degrees of freedom (derived p 0.040), which is implausible for 2975 participants. The conclusion of significance at 0.05 is unchanged.

Sensitivity to the Table 1 denominator is the main open question. The education and income percentages reproduce at denominators 2955 to 3011 and 2957 to 2993 respectively. Both ranges include the stated 2975 and exclude the residual totals 2834 and 2712, so a missing-data explanation would have to be a separate, undisclosed count.

## Falsification Checks & Alternative Explanations

For each sealed check the following benign alternatives were rerun or considered.

Abstract sample size. A complete-case or follow-up sample smaller than 2975 could explain 2685, but the cached text does not describe one, and 2685 appears only in the Abstract. The Table 1 percentages that reproduce do so against 2975.

Denominator alternatives. For each of the three Table 1 percentage mismatches, every integer denominator that reproduces the printed percentage was computed directly. Drinker (count 868, printed 30 percent): denominators 2846 to 2942. Hypertension (count 151, printed 51 percent): denominators 294 to 299. Full-time job (count 1659, printed 5 percent): denominators 30164 to 36866. Only the drinker range lies near the stated population of 2975, and the paper prints no drinking-status denominator. The hypertension and Full-time job ranges are not consistent with a cohort of 2975. For the education and income percentages, the reproducing denominators (2955 to 3011 and 2957 to 2993) include 2975, so the residuals of 141 and 263 are not explained by a different denominator.

Degrees of freedom. The paper reports linear regression models but does not state the residual degrees of freedom. The three regression mismatches were rerun with a t reference at 2960, 500, 100, 30, 20 and 10 degrees of freedom. The Model 1 physical activity mismatch is unchanged at every value. The Model 1 left ventricular mass p is 0.26 at all plausible values and 0.29 only near 10 degrees of freedom. The Model 2 HOMA-IR p is 0.018 at 2960 degrees of freedom and 0.040 only near 10. No benign degrees-of-freedom value reproduces the printed p values for 2975 participants.

Multiplicity and correction. The Methods describe two-sided p values with a 0.05 threshold and do not describe a multiplicity correction for Table 2. No correction was applied in the rerun, and none is stated in the paper.

Stated categories. The Methods name four groups for education, four for household income and four race and ethnicity categories including "other". Only the race residual of 70 is explained by a category that is stated but not printed. The education and income residuals are not explained by any stated category, so they are sealed.

Copy or transcription. The Model 1 left ventricular mass p matches the Model 2 value for the same row. This is consistent with a value carried between the two columns, but the paper does not say so, and no claim is made about how the value came to be printed.

Scope of the alternatives. The rerun does not reach regression models that the paper does not print, the Cox models, or the sensitivity analyses reported only in supplements. Those analyses may explain or qualify the Table 2 mismatches, but no supplementary material was available to test that.

## Limitations & Scope of Verdict

This verdict covers the printed Table 1, Table 2 and Table 3 cells, the six hazard ratios in the Results text, the stated denominator of 2975 and the Methods sentences quoted above. It does not cover the Cox models beyond the printed hazard ratios, the supplementary tables and figures, or any analysis of raw data. The DHS data are stated to be available on approved request, and no raw data were available in this audit, so no re-execution was performed.

Two sealed checks (the Model 1 physical activity p value and the Model 2 HOMA-IR p value) rely on a normal or t reference because the residual degrees of freedom are not printed. The conclusions drawn from them hold across all plausible degrees of freedom, but the exact printed p values cannot be reproduced without the model output.

The nine sealed findings are tier 2 table-arithmetic or count discrepancies. The headline impact is recorded as unclear because the paper's adjusted conclusions depend on analyses not reproduced here. The headline hazard ratios reproduce from their printed confidence intervals, and this audit makes no claim about the correctness of the underlying models.
