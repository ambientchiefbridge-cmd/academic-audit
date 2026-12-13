# Audit Report: Dietary Lycopene Intake and Gastric Cancer Risk: Findings from a Case-Control Study

- Work ID: `nutr-pmc13074409`
- Track: `nutrition-epi`
- DOI and journal: see `proof.json` work metadata
- Verdict status: REPRODUCED_CLEAN (downgraded on review from a provisional FINDING_CONFIRMED)

## Target Work & Canonical Source Anchors

The study is a hospital-based case-control analysis of lycopene intake and gastric cancer in Vietnam, with 1,182 incident cases and 2,995 controls (N = 4,177). Intake was estimated from a semi-quantitative food frequency questionnaire. Four tables are printed: Table 1 by lycopene quintile, Table 2 by case-control status, Table 3 odds ratios by quintile overall, by sex and in subgroups, and Table 4 odds ratios by histologic type and other strata.

The canonical source is the PMC JATS full text, cached and hashed in the bundle's source snapshot. No registry record was checked for this paper. Figures were not read, and no value in this report is taken from a figure image. Printed values are reported as printed. Derived values are labelled as derived and were computed from printed counts or summary statistics with the scripts described below.

## Audited Claims & Verbatim Quotes

Table 1 reports the lycopene row as "Lycopene µg/day, mean (SD) 165.1 (98.1) 430.6 (53.8) 611.1 (76.0) 1000.9 (115) 2072.5 (1006)". Table 2 reports the overall lycopene row as "Lycopene intake µg/day, mean (SD) 4.9 (2.3) 4.3 (2.1) 5.2 (2.3)" for the total, cases and controls. Both tables use the unit label µg/day.

The Methods state that the descriptive comparisons used "t -test (or ANOVA) for continuous variables and χ 2 test for categorical variables". Table 1 prints "Men 555 (65.9) 591 (62.7)" with p = 0.004 across quintiles. Table 2 prints "Men 2580 823 (69.6) 1757 (58.7)" with p < 0.001, and "Family history of cancer No 3830 1066 (90.2) 2764 (92.3) 0.03".

Table 3 prints the quintile OR columns under two headers, both labelled "OR (95% CI) *", and the footnote states that the model was adjusted for age, sex, education, BMI and other covariates. The abstract reports "OR per-SD increment = 0.88, 95% CI: 0.81–0.95; P trend = 0.002", which matches the second OR column of Table 3.

## Deterministic Forensic Verification

Four checks are counted, and all reproduce: the age reconciliation (chk-2) and three chi-square p-values (chk-3 to chk-5). The lycopene unit conflict between Table 1 and Table 2 is described under Falsification Checks as a discrepancy that was not counted.

Age reconciliation (clean, chk-2). The same method applied to the age rows reproduces Table 2. The quintile age means weight to 55.34 (derived), against the printed 55.36, and the implied pooled SD range is 12.08 to 12.19 (derived), which contains the printed 12.13. The lycopene row is therefore the only row that fails this cross-table test.

Table sizes (derived, not a separate check). Quintile case and control counts in Table 3 (331 + 511, 231 + 711, 202 + 521, 211 + 625, 207 + 627) equal the Table 1 quintile sizes. Men and women within each quintile in the Table 3 sex strata sum to the Table 1 sex counts. The Table 4 cardia and non-cardia case and control counts sum to 37 + 1,145 = 1,182 and 2,995 controls.

Sex by quintile (clean, chk-3). The 2x5 sex table in Table 1 gives an uncorrected chi-square p of 0.00409 (derived), printed as 0.004. Sex in Table 2 gives p below 0.001 (derived 5.1e-11, clean, chk-4). Family history in Table 2 gives uncorrected p 0.0267 and Yates-corrected p 0.0312 (derived), both printed as 0.03 at two decimals (clean, chk-5).

Odds ratios (derived, not counted). The first OR column of Table 3 reproduces the crude odds ratios from the printed case and control counts: quintile 2 gives 0.5016 with Woolf 95% CI 0.4095 to 0.6144, quintile 3 gives 0.5986 (0.4836 to 0.7409), quintile 4 gives 0.5212 (0.4231 to 0.6420), and quintile 5 gives 0.5097 (0.4134 to 0.6283) (all derived). The printed values are 0.50 (0.41–0.61), 0.60 (0.48–0.74), 0.52 (0.42–0.64) and 0.51 (0.41–0.63). Table 4 cardia odds ratios reproduce the same way. The second column matches the abstract and cannot be recomputed without covariates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the counted reconciliations and the uncounted lycopene unit conflict. For the uncounted conflict, the printed Table 1 quintile means and SDs for lycopene, with quintile sizes 842, 942, 723, 836 and 834 (sum 4,177, derived, equal to the Table 2 total N), give a size-weighted mean of 850.30 (derived) and an implied pooled SD between 809.44 and 809.54 (derived). Table 2 prints 4.9 (SD 2.3) for the same total. The Table 2 cancer and control rows pool to 4.945 (derived), so Table 2 is internally consistent and the disagreement lies between the two tables. A conversion of 4.9 to an 850 scale would require a factor near 173, which does not correspond to a change between micrograms and milligrams or to a log or square-root transform of the Table 1 quintile means (derived, reference only).

Sensitivity to the choice of subgroups was checked by using the age rows, which reconcile (derived above).

## Falsification Checks & Alternative Explanations

The lycopene conflict was first sealed as a provisional finding and was downgraded on review. Rounding, missing data and an alternative denominator do not explain it, because the gap is about 845 units against a tolerance of 0.1 and the quintile sizes already sum to the Table 2 N. However, Table 2 is attributed to an earlier publication (reference 31), and the paper does not state whether its lycopene row reports a transformed, energy-adjusted or differently scaled variable. A benign scale or transform explanation therefore cannot be excluded from the text, and the subgroup conservation test assumes that both rows describe the same variable on the same scale. The conflict is recorded here as an uncounted discrepancy for author clarification, not as a finding.

Two further items were noted and not counted. Table 3 and Table 4 label both OR columns as model-adjusted, yet the first column reproduces crude odds ratios from the printed counts. The kernel has no mode that tests crude odds ratios from counts, and the column headers are not defined, so this labelling conflict is reported for reviewer attention rather than submitted as a check. The per-SD trend p-values and the adjusted second columns could not be recomputed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the four counted checks: three chi-square p-values for sex and family history, and the age reconciliation between Table 1 and Table 2. These checks use only printed values. Individual-level data were not available, so the adjusted odds ratios, the trend tests and the logistic model could not be reproduced. The verdict does not resolve the lycopene unit conflict between Table 1 and Table 2, which is left uncounted for the reasons above.

The clean checks do not establish that the lycopene estimates are valid or that the food frequency questionnaire measures intake accurately. The supplementary material was not audited, and no registry entry was checked. The verdict does not address the direction or size of the reported association.

Only printed values and derived arithmetic from them are used. No figure image was read, and no value was taken from outside the paper's text and tables.
