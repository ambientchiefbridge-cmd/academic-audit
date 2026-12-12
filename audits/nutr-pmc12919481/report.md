# Audit Report: Alterations in Cardiac Structure and Function Associated With Sub-Severe Aortic Stenosis Progression: The ARIC Study.

- Work ID: `nutr-pmc12919481`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.125.045047`
- PMCID: `PMC12919481`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

The audited paper analyzes participants of the Atherosclerosis Risk in Communities (ARIC) study who had a protocol echocardiogram at Visit 5 (2011 to 2013) and, for a subset, at Visit 7 (2018 to 2019). It relates aortic stenosis (AS) stage to cardiac structure and function and reports AS stage progression between the two visits. The canonical source is the PMC JATS XML anchor `pmc_pmc12919481` listed above. All quotes and table values below were taken from the cached full text of that anchor.

Printed sample-flow values: 6538 participants attended Visit 5, 5206 were included, 1991 (38%) had other valvular heart disease, and 264 (5%) had atrial fibrillation. Table 1 prints stage sizes of 2249, 617, 172 and 34. The progression analysis reports 1562 participants free of other valvular heart disease and atrial fibrillation with Visit 7 echocardiography, of whom 370 (24%) progressed. The sum of the printed Table 1 stage sizes (3072) and the sum of the Table 4 group sizes (1562) are derived values.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 1, study-center counts by stage). The printed block reads: "Study center Forsyth County 464 (21%) 119 (19%) 26 (15%) 11 (32%) <0.001 Jackson 541 (24%) 123 (20%) 23 (13%) 6 (18%)". The Minneapolis and Washington County rows in the same table give 726, 168, 63, 6 and 518, 207, 60, 11.

Claim 2 (adjusted odds ratio). The Results text reads: "presence of both LV and LA abnormalities demonstrated higher odds of AS stage progression (1.7; [95% CI, 1.2-2.6], P =0.009)". The printed values are OR 1.7, 95% CI 1.2 to 2.6, and P = 0.009.

Claim 3 (model specification). The Methods text reads: "Multivariable logistic regression models were used adjusting for age, sex, race, hypertension, diabetes, BMI, estimated glomerular filtration rate, CHD, and study".

Claim 4 (sample flow). The Methods text reads: "Of 6538 participants attending Visit 5, 5206 were included, among whom 1991 (38%) had other valvular heart disease (VHD)".

## Deterministic Forensic Verification

Check 1 (`contingency`, check_table1_center_by_stage_margins). Inputs were the four printed study-center rows and the printed stage sizes 2249, 617, 172 and 34. The column sums of the four rows equal the printed stage sizes exactly (derived). Derived row sums are 620, 693, 963 and 796, totaling 3072. All 16 printed cell percentages reproduce at zero decimals from the printed count and stage size (derived). For example, Washington County stage A is 207 of 617, or 33.5 percent (derived), printed as 34%. Verdict: REPRODUCED_CLEAN.

Check 2 (`table_ratio_and_subgroup`, log_ratio_ci_midpoint, check_or_1_7_ci_and_p_consistency). Inputs were the printed OR 1.7, CI 1.2 to 2.6, and P = 0.009. The geometric midpoint of the printed CI is 1.766 (derived). A Wald test on the log scale from the printed CI gives P = 0.0071 (derived). Varying each printed value within its rounding bounds (OR 1.65 to 1.75, lower bound 1.15 to 1.25, upper bound 2.55 to 2.65) gives a derived P range of 0.0021 to 0.0187, which contains the printed 0.009. Across the same corners the difference between ln(OR) and the log-scale CI midpoint ranges from -0.098 to 0.022 (derived), which contains zero. Verdict: REPRODUCED_CLEAN.

Not counted. (a) The Methods do not name the test behind the Table 1 P values. A Pearson chi-square across the four stage groups (derived) gives P = 0.69 for men (printed 0.30), P = 0.02 for smoking (printed 0.38), and P = 0.29 for diabetes (printed 0.19). Because the test is unstated, these were not treated as a discrepancy. (b) Table 3 stage sizes at Visit 5 (1206, 287 and 67) sum to 1560 (derived), while Table 4 and the text give 1562 for the same population. The printed text does not explain the two-participant difference. (c) The precheck baseline-distribution lead on Table 3 is not counted. That table reports adjusted outcomes in an observational cohort, not a randomized baseline. The lead's p-value inputs also do not match the printed Table 3 values: for example, the lead uses p = 0.0 for the Visit 7 LVEDV row, where Table 3 prints =0.22, and p = 0.1889 for LVESV, which is not printed in Table 3. The lead therefore could not be reproduced from the printed table.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two checks and the printed values each one reads. For check 1, changing any single center-by-stage count by one subject would break the printed stage total, so the margin check is sensitive at the unit level. For check 2, holding the printed CI fixed, an OR of about 1.674 (derived) would give P = 0.009 exactly. That value lies inside the printed rounding bounds of 1.65 to 1.75, so the printed P is reproduced without any value outside the printed rounding. The P range under rounding (0.0021 to 0.0187) is wide, so this check constrains the P value only loosely. No figure values were read; every number above is printed in the text or table, or derived as stated.

## Falsification Checks & Alternative Explanations

Alternative 1: the CI might come from a profile-likelihood or other method rather than a Wald interval. The Methods name the model class but not the interval method. Under a non-Wald method the rounding-bound ranges above could shift, so the check treats the Wald form as an approximation.

Alternative 2: the Table 1 P values may come from a trend test or another procedure not described in the Methods. This is why the Table 1 P values were excluded from the verdict. The percentage and margin checks do not depend on the test choice.

Alternative 3: the 1560 versus 1562 difference could reflect a subset with missing stage data. The cached text does not state this, so the difference is reported and not counted.

Falsification of check 1: offsetting errors in two cells would keep the column sum unchanged. The 16 cell percentages constrain each count to a narrow range, which reduces this possibility but does not remove it. Falsification of check 2: a Firth or profile-likelihood interval would be asymmetric on the log scale, which the rounding-bound midpoint test would accept only if the asymmetry is small. The asymmetry here is small in absolute terms.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers two checks: the center-by-stage counts and percentages in Table 1, and the odds ratio 1.7 with its interval and P value in the Results text. It does not cover Tables 2 to 4, which report adjusted means with standard errors and no printed confidence intervals. It does not cover Supplementary Tables S2 to S5, the inverse-probability-of-attrition sensitivity analyses, the interaction P value of 0.40, or the figure images. The supplement was not read. The verdict is limited to the stated checks and is not a statement about the analysis as a whole.
