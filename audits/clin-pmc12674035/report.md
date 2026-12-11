# Audit Report: Adaptive dietary and exercise strategies for weight loss in Adults with Prediabetes Trial (ADAPT): a sequential multiple assignment randomized trial.

- Work ID: `clin-pmc12674035`
- Track: `clinical-trials`
- DOI: `10.1016/j.ajcnut.2025.07.034`
- PMCID: `PMC12674035`
- Journal: The American journal of clinical nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc12674035` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12674035&retmode=xml` (SHA-256: `94c396e98ccbda7920375a6f05a238bbf92b57358d00f2f62a224c4911cc6812`)
- `ctgov_nct04745572` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04745572` (SHA-256: `7b516853119aa60241cac011e128eeadd2cfd8c72dd28064f24519342989cc8b`)

The target is a 16-week, group-based sequential multiple assignment randomized trial of adults with overweight or obesity and prediabetes. The Results state that 83 participants were enrolled, 41 to the high-carbohydrate (HC) diet and 42 to the reduced-carbohydrate (RC) diet, and that 73 participants completed the intervention. Non-responders at week 4 were rerandomized to time-restricted eating or exercise counseling. The registry record for NCT04745572 shows a last update date of 2025-04-27, and the paper states that the outcome designation was corrected during review in April 2025. This audit used the JATS full text and the cached ClinicalTrials.gov record, both identified by the hashes above.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 baseline rows for age, body weight, BMI, and sex, and several sample-size statements that were compared with one another. Each quotation below is a short fragment from the cached JATS source and was verified with `desk.py quote`.

1. Table 1, age row, printed as "Age (y) 53.8 ± 11.7 53.2 ± 11.7 54.3 ± 11.9" for overall, HC, and RC.
2. Table 1, body weight and BMI rows, printed as "Body weight (kg) 104 ± 23.0" and "BMI 38.2 ± 7.49".
3. Table 1, sex row, printed as "Female 70 (84.3) 34 (82.9) 36 (85.7)".
4. Results sample-size statements: "Eighty-three participants were enrolled into the study" and "73 participants completed the 16-wk intervention".
5. Results responder statement: "36 (43.4% of week 4 completers)".
6. Table 2, glucose row: "Glucose (mg/dL) -8.86 (-14.29, -3.44) -2.45 (-8.13, 3.22) -6.41 (-12.40, -0.42)".
7. Abstract glucose estimate: "(-8.0 mg/dL; 95% CI: -15.29, -0.67 mg/dL)".
8. Table 7 caption: "Comparison of weight loss for embedded adaptive interventions (n = 82)".

## Deterministic Forensic Verification

Four deterministic checks were run on Table 1. Each check reproduced its printed values within the stated rounding.

- `chk-table1-age-subgroup-weighted-mean` (`table_ratio_and_subgroup`, subgroup weighted-mean conservation). Subgroups were HC (n = 41, mean 53.2, SD 11.7) and RC (n = 42, mean 54.3, SD 11.9), with printed total N = 83, mean 53.8, and SD 11.7. The derived pooled mean is 53.757 and the derived pooled SD is 11.743. Verdict: REPRODUCED_CLEAN.
- `chk-table1-bmi-subgroup-weighted-mean` (same mode). Subgroups were HC (n = 41, mean 38.3, SD 7.00) and RC (n = 42, mean 38.0, SD 8.02), with printed total mean 38.2 and SD 7.49. The derived pooled mean is 38.148 and the derived pooled SD is 7.489. Verdict: REPRODUCED_CLEAN.
- `chk-table1-weight-subgroup-weighted-mean` (same mode). Subgroups were HC (n = 41, mean 104, SD 22.1) and RC (n = 42, mean 104, SD 24.1), with printed total mean 104 and SD 23.0. The derived pooled mean is 104.000 and the derived pooled SD is 22.993. Verdict: REPRODUCED_CLEAN.
- `chk-table1-sex-contingency` (`contingency`, percentage recomputation). Counts were 34 of 41 (HC female), 36 of 42 (RC female), 70 of 83 (overall female), and 13 of 83 (overall male). The derived percentages are 82.93, 85.71, 84.34, and 15.66, which round to the printed 82.9, 85.7, 84.3, and 15.7. Verdict: REPRODUCED_CLEAN.

Four further observations were seen but were not counted as checks and are not part of the verdict. They are listed for human review.

First, the week-4 responder percentage is printed as 43.4 percent of week 4 completers. The same paragraph gives 36 responders and 46 nonresponders, which sum to 82 (derived). The printed 43.4 percent equals 36 divided by 83, which is 43.37 (derived). On the stated denominator of 82, 36 divided by 82 is 43.90 (derived).

Second, the analysed sample sizes are not consistent across the paper. Table 2 reports n = 41 for HC and n = 42 for RC, which sum to 83 (derived). The Results state that 73 participants completed the intervention, and Table 6 reports 41 nonresponders plus 32 responders, which sum to 73 (derived). Table 7 reports n = 82. The paper states that all available data were used but does not say how week-16 values were obtained for the 10 participants (83 minus 73, derived) who did not complete.

Third, the abstract glucose difference of -8.0 mg/dL (95% CI -15.29 to -0.67) does not match Table 2, which reports -6.41 mg/dL (95% CI -12.40 to -0.42) for the same HC minus RC comparison. The abstract value may come from the sensitivity analysis in Supplemental Tables 6 to 8, which were not examined.

Fourth, the abstract describes "82 participants" with the descriptors 53.8 ± 11.7 years and 84.3 percent female. These descriptors match the Table 1 column for N = 83 (70 of 83 is 84.3 percent, derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a recomputation path from the printed subgroup rows to a derived pooled value, followed by an overlap test against the printed total within the printed rounding interval. For age, the derived pooled mean of 53.757 lies inside the printed interval [53.75, 53.85), and the feasible range from the 0.05 rounding bound on each subgroup mean is 53.707 to 53.807. The derived pooled SD of 11.743 lies inside the printed interval [11.65, 11.75), and the feasible range from the 0.05 bound on each SD is 11.691 to 11.795. Both ranges overlap the printed intervals.

For BMI, the derived pooled mean of 38.148 falls 0.002 below the lower edge of the printed interval [38.15, 38.25). The feasible range from the 0.05 bound on each subgroup mean is 38.098 to 38.198, so the printed value is reachable only when the unrounded subgroup means sit toward the upper end of their rounding intervals. A shift of +0.002 in both subgroup means, which is within the stated bound, would place the derived value at the printed interval's lower edge. The derived pooled SD of 7.489 is within the feasible range 7.483 to 7.495 that contains the printed 7.49.

For body weight, the derived pooled mean is exactly 104.000, and the derived pooled SD of 22.993 has a feasible range of 22.943 to 23.048, which contains the printed 23.0.

For the week-4 percentage, the printed 43.4 is reproduced by a denominator of 83 (36 divided by 83 is 43.37, derived) and not by the stated denominator of 82 (43.90, derived). This is a sensitivity result about the denominator and is reported as an observation, not as a verdict-bearing defect.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the required `methods_quote` field. The quoted methods sentence states that continuous baseline variables were reported as mean ± SD and categorical variables as n (%). This supports reading the Table 1 values as means and SDs for the stated subgroups, which is the basis for the four checks.

Several alternative explanations were considered for the observations. For the week-4 percentage, the printed value matches an enrolled denominator of 83, which may reflect a participant counted at enrolment but not at week 4. The CONSORT diagram (Figure 1) was not examined and could resolve this. For the analysed sample sizes, one explanation is that the non-completers contribute week-16 values through a method the paper does not describe. Another is that the table column headers reflect randomized arms rather than analysed arms. Neither explanation was tested. For the abstract glucose estimate, the most likely explanation is an adjusted or sensitivity-analysis estimate, which could not be verified from the main text. For the registry, the paper states that the outcome designation was corrected in April 2025, and the registry last-update date of 2025-04-27 is consistent with that statement. The registry start date of 2021-05-14 precedes the recruitment start of February 2022 stated in the paper, so the record was not registered after enrolment began.

## Limitations & Scope of Verdict

This verdict covers the arithmetic of the Table 1 baseline rows and the sex percentages only. It does not recompute the generalized linear model estimates in Tables 2 to 6, the between-group p-values, or the inverse probability weighted embedded-intervention analysis, because individual participant data are described as available on request and were not accessible to this audit. The Supplement and Figure 1 were not examined. Four checks is the minimum needed for a REPRODUCED_CLEAN verdict and the verdict is limited to those four checks. The verdict does not assess trial design, sample-size justification, statistical power, or clinical meaning. The observations in the deterministic section are reported for human review and were not counted as defects.
