# Audit Report: Estimated pulse wave velocity, dementia risk, and vascular aging phenotypes: a <i>post-hoc</i> analysis of the SPRINT-MIND trial in the United States.

- Work ID: `nutr-pmc13488911`
- Track: `nutrition-epi`
- DOI: `10.53991/jgn.2026.00227`
- PMCID: `PMC13488911`
- Journal: Journal of geriatric neurology

## Target Work & Canonical Source Anchors

The target paper is a post-hoc analysis of the SPRINT-MIND ancillary study, which followed participants of the SPRINT randomized trial for adjudicated cognitive outcomes. The analytic cohort at baseline comprised 8,536 participants, of whom 323 had an incident probable dementia event during follow-up (Methods, Study design and population). Baseline estimated pulse wave velocity (ePWV) was split into quartiles, and Cox proportional hazards models compared Q2, Q3 and Q4 with Q1 (Table 1, Table 2). A supplementary trajectory analysis clustered 8,321 participants with at least six early visits into three phenotypes, and Table 3 reports Harrell C-indices for clinical, pulse-pressure and ePWV models.

The canonical source is one JATS XML record, `pmc_pmc13488911`, retrieved from the NCBI E-utilities efetch endpoint for PMC13488911. Its SHA-256 digest is `38ef6c7b146e2901f1a973af7c1d6647cb47b08975b503cd521f336d4542a112`, as recorded in `source_snapshot.json`. The automated precheck parsed three tables and two figures. It found no supplement files, no retracted references, no trial registration identifiers and no editors. The editorial metadata lists a published date of 2026-06-15 and a conflict-of-interest statement reporting no conflicts. The checkout lease for this paper was acquired at 2026-12-13T01:31:49Z.

## Audited Claims & Verbatim Quotes

The audit tested the printed numbers in Table 1 (baseline characteristics by ePWV quartile, with chi-square p-values), Table 2 (hazard ratios with CIs and p-values) and the prose statement of the pooled ePWV mean and SD. The verbatim anchors used by the checks are these.

- Table 1, sex: "1,403 (65.7)" in the Q1 male row.
- Table 1, race/ethnicity: "925 (43.3)" in the Q1 Black row.
- Table 1, smoking status: "934 (43.7)" in the Q1 never-smoker row.
- Table 1, treatment arm: "1,225 (57.4)" in the Q1 intensive row.
- Table 1, baseline ePWV: "8.81 ± 0.61" for Q1, together with the prose sentence "The mean±standard deviation baseline ePWV was 10.9±1.71".
- Table 2, Q4 versus Q1: "10.86 (6.88" through "17.16" with a printed p-value below 0.001.
- Table 2, Q3 versus Q1: "3.57 (2.20" through "5.78" with a printed p-value below 0.001.
- Table 2, Q2 versus Q1: "1.62 (0.94" through "2.77" with a printed p-value of 0.08.
- Table 2, sensitivity model including age, Q3 versus Q1: "0.59 (0.34" through "1.01" with a printed p-value of 0.054.

## Deterministic Forensic Verification

Nine checks were run with the repository kernels. Each returned REPRODUCED_CLEAN. Printed values come from the cached JATS tables and text. Derived values were computed by the kernel or by the arithmetic stated here. No value was read from a figure image.

- chk-1 (contingency, sex): the printed quartile counts give column totals of 2,135, 2,134, 2,133 and 2,134 (derived), which equal the printed quartile n values. All eight column percentages match at one decimal. The uncorrected Pearson chi-square is 11.938 on 3 df, p = 0.0076 (derived), which rounds to the printed 0.008.
- chk-2 (contingency, race/ethnicity): the column totals match. All twelve column percentages match at one decimal. The chi-square is 462.707 on 6 df with p = 9.0e-97 (derived), consistent with the printed p below 0.001.
- chk-3 (contingency, smoking status): the column totals match. All twelve column percentages match at one decimal. The chi-square is 465.485 on 6 df with p = 2.3e-97 (derived), consistent with the printed p below 0.001.
- chk-4 (contingency, treatment arm): the column totals match. All eight column percentages match at one decimal. The chi-square is 68.258 on 3 df with p = 1.0e-14 (derived), consistent with the printed p below 0.001.
- chk-5 (subgroup weighted mean and pooled SD, ePWV): the quartile-weighted mean of the printed means is 10.855 (derived), against the printed 10.9. The pooled SD implied by the printed quartile means and SDs, with rounding bounds, ranges from 1.6673 to 1.7531 (derived). That range contains the printed 1.71. The printed n values sum to 8,536.
- chk-6 (log-ratio CI midpoint, Q4 versus Q1): the log-scale midpoint is 10.866 (derived), and the midpoint range across the rounding box is 10.860 to 10.871 (derived). The Wald p from the printed CI is below 0.0001 across the rounding box (derived), consistent with the printed p below 0.001.
- chk-7 (log-ratio CI midpoint, Q3 versus Q1): the log-scale midpoint is 3.566 (derived), with a rounding-box range of 3.560 to 3.572 (derived). The Wald p is below 0.0001 across the box (derived).
- chk-8 (log-ratio CI midpoint, Q2 versus Q1): the log-scale midpoint is 1.614 (derived), with a rounding-box range of 1.608 to 1.619 (derived). That range overlaps the printed 1.62 with its half-step bound. The Wald p is 0.0802 (derived), with a rounding-box range of 0.0763 to 0.0841, which contains the printed 0.08.
- chk-9 (log-ratio CI midpoint, sensitivity model Q3 versus Q1): the log-scale midpoint is 0.586 (derived), with a rounding-box range of 0.580 to 0.592 (derived). The Wald p is 0.0575 (derived), with a rounding-box range of 0.0493 to 0.0664 (derived), which contains the printed 0.054.

The kernel checks the printed HR and CI for arithmetic consistency. They do not recompute the Cox models, which require individual-level data.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The arithmetic checks have no counterfactual change to report, because every printed value fell inside its rounding bounds. Three further findings are recorded here, and none was counted as a defect.

First, the MAP column in Table 1 does not follow the conventional formula. The conventional formula is DBP plus one third of pulse pressure. Applying it to the printed quartile means gives 88.38, 93.92, 93.41 and 93.44 mmHg (derived), against printed MAP means of 91.62, 97.55, 97.41 and 97.90 mmHg. The gaps are 3.24, 3.63, 4.00 and 4.46 mmHg (derived). Solving for the weight on systolic pressure in each quartile gives 0.4000, 0.4001, 0.4000 and 0.4000 (derived), with rounding bounds of 0.3999 to 0.4003. The printed MAP is therefore consistent with MAP equal to 0.6 times diastolic plus 0.4 times systolic pressure. The Methods do not state a MAP formula, so the column may reflect a definition that the paper does not print. ePWV is derived from MAP, so the choice would change ePWV values. Those values cannot be recomputed here because the ePWV equation coefficients are not printed in the paper.

Second, the paper's own sensitivity model adds age. In that model the Q4 versus Q1 HR falls from 10.86 to 0.92, with CI 0.49 to 1.72 (printed, Table 2). The paper attributes this attenuation to ePWV being derived from age and blood pressure. The arithmetic checks confirm only the printed numbers, not that interpretation.

Third, the threshold near 10.7 m/s and the risk nadir near 8.6 are stated in the Results text (paragraph 19). They are printed in prose and were not recomputed. Figure 1, from which they are described, was not read.

## Falsification Checks & Alternative Explanations

Each check carries a methods quote. For the Table 1 chi-square checks the quote is the table footnote: "p-values are from Kruskal-Wallis tests for continuous variables and Pearson χ2 tests for categorical variables." For the Table 2 checks it is the sentence stating the quartile model: "To facilitate risk stratification, multivariable Cox models were then fit comparing quartiles of baseline ePWV, with the lowest quartile (Q1) serving as the reference group." For the sensitivity check it is the sentence explaining why age was excluded from the primary models: "Because ePWV is derived from age and MAP, age was not included in the primary multivariable models."

Alternative explanations were tested as follows. Rounding was tested by carrying the half-step bounds through every calculation. The kernel's own asymmetry test uses a 3 percent tolerance, so the Q2 versus Q1 midpoint difference of 0.006 would not be flagged by that test alone. It was therefore checked separately against the rounding box, as reported above. The MAP column has an alternative explanation: the paper may use a 0.4 weighting that its text does not print. Because the paper does not define MAP, this audit treats the column as internally consistent with an undefined formula and does not count it as a defect.

## Limitations & Scope of Verdict

The verdict covers nine checks: four Table 1 chi-square sets, one pooled ePWV mean and SD, and four Table 2 hazard-ratio rows. The Cox models, Table 3 C-indices and their standard errors, the trajectory clustering, the spline threshold, and Figures 1 and 2 were not recomputed or read. The ePWV equation coefficients are not printed, so the ePWV values cannot be checked against age and MAP.

The verdict is limited to internal arithmetic. It does not assess the trial population, the post-hoc status of the analysis, the choice of the age-free specification, or the interpretation of a threshold. The MAP weighting, the attenuation under age adjustment, and the difference between the Table 3 C-indices are recorded here for the reviewer and are not counted.
