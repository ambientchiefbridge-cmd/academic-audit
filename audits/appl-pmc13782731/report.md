# Audit Report: Gendered exposure to occupational strain, education, and incident dementia risk

- Work ID: `appl-pmc13782731`
- Track: `applied-econ`
- DOI: `10.1002/alz.71959`
- PMCID: `PMC13782731`
- Journal: Alzheimer's & Dementia (2026)

## Target Work & Canonical Source Anchors

The target is a 2026 research article that links Health and Retirement Study (HRS) respondents aged 65 and older in 2000 to occupational strain categories from O*NET. The analysis uses gender-stratified discrete-time hazard models of incident dementia from 2000 to 2020, with multinomial logistic regression, competing risks for death and attrition, and relative risk ratios (RRR) as the reported effect. The canonical source is the PMC JATS XML cached for this work, as recorded in the scaffold. The article text, Table 1, Table 2 and the Methods were read from that XML. The figure images and the appendix Table A1 were not read as data.

The sample flow is stated in the Methods: 10,738 respondents aged 65 and older in 2000, of whom 391 were dropped by listwise deletion, leaving 10,347 (women 6,014; men 4,333). The dementia-free analytic subset is 9,066 (women 5,210; men 3,856), contributing 43,569 person-periods (women 25,537; men 18,032).

## Audited Claims & Verbatim Quotes

Claim 1, the sample flow in the Methods. The quotes used are: "Of the 10,738 respondents ages 65 and older in 2000, we use listwise deletion to drop those with missing data on any variable used in our analysis ( n = 391, 3.6%)"; "focus on the remaining 10,347 respondents (women, N = 6,014; men, N = 4,333)"; "restricted to the 9,066 respondents (women N = 5,210; men N = 3,856)"; and "( N = 43,569; women, N = 25,537; men, N = 18,032)".

Claim 2, the Model 1 passive-job estimate. The Table 2 row reads "Passive (LD-LC) 0.78 * (0.62, 0.97) 0.87 (0.71, 1.06)". The Results text states "women's incident dementia risk was significantly lower for those who worked in passive (RRR = 0.78; p = 0.025)". The Methods define high strain as the reference profile.

Claim 3, the Abstract and Discussion. The Abstract states that "Risk was also elevated for women who never worked and for men in passive jobs". This is recorded below as a claim-table difference.

## Deterministic Forensic Verification

Five checks were run. All five returned REPRODUCED_CLEAN.

1. Partition, women and men at the analytic sample. 6,014 plus 4,333 equals 10,347, the printed analytic N. Discrepancy zero.
2. Partition, analytic sample and listwise-deleted respondents. 10,347 plus 391 equals 10,738, the printed starting N. Discrepancy zero. The printed 391 is 3.6% of 10,738 (3.64%).
3. Partition, person-periods by gender. 25,537 plus 18,032 equals 43,569. Discrepancy zero.
4. Partition, dementia-free analytic subset. 5,210 plus 3,856 equals 9,066. Discrepancy zero. The implied number excluded for prevalent dementia in 2000 is 10,347 minus 9,066, or 1,281 (804 women and 477 men), which is consistent with the printed weighted prevalence but is not printed by the paper.
5. Log-ratio interval check, Model 1 passive RRR. The geometric midpoint of the printed interval (0.62, 0.97) is 0.776 against a printed RRR of 0.78. The asymmetry is within the kernel tolerance. The printed interval and RRR imply a two-sided Wald p of about 0.029 at the printed values. The printed p of 0.025 is reproduced within rounding: when the RRR and both bounds are each varied across their rounding half-steps (0.005), the implied p ranges from 0.021 to 0.040, so 0.025 lies inside that range. The kernel did not flag a decision contradiction.

Derived consistency, not counted as checks: the Table 1 employment rows for women (7.82 plus 4.36 equals 12.18) and men (12.99 plus 9.17 equals 22.16) reproduce the Results figures of 12.2% and 22.2%. The Table 1 weighted profile and education percentages each sum to 100.0 within rounding.

Printed values are the counts, the RRR, its interval and the p-value. Derived values are the sums, the geometric midpoint, and the Wald p-values. The weighted Table 1 percentages were not recomputed, because their weights and design variables are not available.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the sample flow and the estimation chain: the HRS respondents aged 65 and older, the O*NET job-profile assignment with high strain as the reference, and the discrete-time hazard RRR models. No counterfactual value was computed. No check produced a discrepancy, so no sensitivity threshold was derived.

The rounding analysis for check 5 is the only sensitivity calculation. Varying the RRR over 0.775 to 0.785 and each bound over its printed half-step gives an implied Wald p from 0.021 to 0.040. Under the rounding of the printed values, the printed p of 0.025 is within reach, and so is the Model 1 significance star.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked in Table 2 and Table 1. The printed rows carry distinct values within each column and no row is copied from another, so no cloned-tuple check was run.

Discrepancies seen and not counted:

- Abstract and Discussion claims against Table 2. The Abstract and the Discussion describe risk as elevated for women who never worked and for men in passive jobs. In the printed Table 2, relative to high strain, the women never-worked RRR is 1.21 (0.93, 1.57) in Model 1 and the men passive RRR is 0.94 (0.74, 1.19) in Model 1 and 1.13 (0.90, 1.41) in Model 2. Each interval includes 1, and the Results text says these differences were not significant. The printed intervals do not show elevated risk for these two groups relative to high strain. The comparison reference may differ from the one the Abstract uses, and Table A1 was not available. This is a claim-table difference, not a numeric defect, so it is not counted.
- Age and year of birth. Subtracting the printed mean year of birth from 2000 gives 75.65 against the printed mean age of 75.06 (gap 0.59 years overall). The gap is 0.59 for women (2000 minus 1923.80 is 76.20, against 75.61) and 0.58 for men (74.86 against 74.28). A near-constant gap of this size is consistent with a fixed offset from interview timing. Not counted.
- Table 1 p-values. The paper states the p-values are design-based Pearson X2 and t-tests on weighted data. The weights and design variables are not in the cache, so these p-values could not be recomputed. Not counted.
- Weighted sample counts. The sample sizes printed in the Methods are unweighted counts, while the Table 1 percentages are weighted. The 2,250 respondents without a recorded longest-held job (10,347 minus 8,097) are consistent with the printed unknown-job and never-worked percentages, but the weighted figures cannot be tied to the counts. Not counted.

## Limitations & Scope of Verdict

The verdict covers five deterministic checks: four partitions of printed counts and one RRR interval-and-p consistency check. It does not re-estimate any hazard model, does not test the weighted Table 1 percentages or their design-based p-values, and does not test the O*NET crosswalk or the job-profile medians. The supplement, the appendix Table A1 and the figure images were not used as data, so the education-by-gender profile percentages in Section 3.3 were not checked. The claim-table difference recorded above was not evaluated as a finding. The REPRODUCED_CLEAN verdict says only that the printed counts and the printed Model 1 passive-job estimate are internally consistent at their printed precision. It makes no claim about the causal interpretation of the dementia associations.
