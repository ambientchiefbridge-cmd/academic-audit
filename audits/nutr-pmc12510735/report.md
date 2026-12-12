# Audit Report: Cumulative blood pressure exposure and global and regional cardiac structure and function: the MESA study.

- Work ID: `nutr-pmc12510735`
- Track: `nutrition-epi`
- DOI: `10.1093/eurjpc/zwaf163`
- PMCID: `PMC12510735`
- Journal: European journal of preventive cardiology

## Target Work & Canonical Source Anchors

The audited paper reports a cross-sectional analysis of 3015 Multi-Ethnic Study of Atherosclerosis (MESA) participants who underwent cardiac magnetic resonance imaging at Exam 5 (2010 to 2012). Cumulative systolic blood pressure (SBP) exposure, expressed in mmHg-years, is analysed as quartiles and per 1 SD. The quartile sizes printed in Table 1 are 754, 754, 754 and 753, which sum to 3015. Outcomes include left ventricular mass index, ejection fraction, circumferential strain, native T1, extracellular volume fraction and late gadolinium enhancement scar.

The single canonical source is the PMC JATS XML record, retrieved from the NCBI eutils endpoint with SHA-256 `089e4ad3d35397b68be2eb09a6b40e17f9853f33d9727acf901a46cfd7849dc2`, as recorded in `source_snapshot.json`. The paper contains four tables (Tables 1 to 4) and two figures. No supplementary file was opened, and no figure image was read for any value in this report.

## Audited Claims & Verbatim Quotes

Four printed table rows were selected because each one carries enough arithmetic to recompute deterministically:

1. Table 1, cumulative SBP row: total mean 1149.87 and SD 156.51, with quartile means 966.50, 1088.76, 1185.13 and 1359.35 and quartile SDs 57.50, 27.04, 30.25 and 102.81.
2. Table 1, SBP at Exam 5 row: total mean 122.74 and SD 19.93, with quartile means 105.90, 117.04, 126.27 and 141.76 and quartile SDs 11.58, 12.53, 15.02 and 19.56.
3. Table 1, race rows: printed row totals 1273 (White), 748 (Black), 379 (Chinese American) and 615 (Hispanic), with the per-quartile counts shown in the same rows, and a printed P value below 0.001.
4. Table 4, total myocardial scar row, Model 2, per 1 SD cumulative SBP: OR 1.36 with 95% CI 1.02 to 1.82. The Abstract restates the same OR and CI.

The verbatim table strings used as source locators are stored in `proof.json` and were obtained with `desk.py quote`. The Results text states that cumulative SBP quartile 4 versus quartile 1 differs for age, race and diabetes, and the same values appear in Table 1 without change.

## Deterministic Forensic Verification

Values are labelled as printed (copied from the paper), derived (computed from printed values by the kernel or by hand), or read off a figure (none used).

Check 1, `table_ratio_and_subgroup` in mode `subgroup_weighted_mean_conservation`, cumulative SBP. Printed total mean 1149.87 and printed SD 156.51. Derived weighted mean from the quartile rows is 1149.866, a difference of 0.0045, inside the 0.005 rounding allowance on the weighted mean. Derived pooled SD under the sample convention is 156.508, with a feasible range of 156.502 to 156.513 over rounding corners. The kernel returned REPRODUCED_CLEAN.

Check 2, same mode, SBP at Exam 5. Printed total mean 122.74 and SD 19.93. Derived weighted mean 122.736 and derived pooled SD 19.928 with feasible range 19.921 to 19.934. The kernel returned REPRODUCED_CLEAN. The printed total mean is consistent with the weighted mean within the rounding allowance.

Check 3, `contingency` on the 4 by 4 race by quartile counts. Printed row totals 1273, 748, 379 and 615 match the derived row sums. Derived column sums 754, 754, 754 and 753 match the quartile sizes, and the grand total is 3015. Derived uncorrected Pearson chi-square is 72.997 on 9 degrees of freedom, p = 3.9e-12, consistent with the printed P below 0.001. The kernel returned REPRODUCED_CLEAN.

Check 4, `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, Table 4 scar OR. Printed OR 1.36, CI 1.02 to 1.82. Derived log-scale midpoint is 1.3625 with a natural-log difference of 0.0018 from ln 1.36, within rounding tolerance. Derived Wald two-sided P from the printed CI is 0.037 (rounding range 0.033 to 0.042), consistent with the printed *** mark, which the footnote defines as P below 0.05. The kernel returned REPRODUCED_CLEAN.

Other printed values were recomputed by hand and agreed within rounding. Examples are the race and sex percentages in Table 1, the 681 of 1341 haematocrit figure in the Methods (derived 50.78 percent, printed 50.8 percent), the 146 of 1840 scar cases (derived 7.93 percent), and the Table 4 scar and T1 denominators, which sum to 1840 and 2184 and 1341 as printed. None of these were counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the verification path. Quartile summaries from Table 1 are pooled under the ANOVA identity, and the same counts are tested as a contingency table. The OR in Table 4 is tested for log-scale symmetry of its interval. No counterfactual value was needed to reproduce any printed statistic, so no counterfactual mechanism is asserted for the paper's results.

Sensitivity to the SD convention was tested. Using a population SD (divisor n) rather than a sample SD (divisor n minus 1) gives 156.482 for cumulative SBP, outside the printed rounding interval of 156.505 to 156.515, and 19.924 for Exam 5 SBP, just outside the interval of 19.925 to 19.935. The sample convention therefore reproduces both printed SDs and the population convention does not.

Sensitivity to rounding was tested by taking the corners of each printed mean and SD interval (0.005 for two-decimal values) and recomputing the pooled SD. The feasible ranges are given in the Deterministic section. The Wald P value derived from the Table 4 CI spans 0.033 to 0.042 across rounding corners and stays below 0.05 at every corner, so the printed *** mark is reproduced at every corner.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries a methods quote. Check 1 and Check 2 use the descriptive-statistics sentence in the Statistical analysis section, which states that means and SDs are reported for normally distributed variables. Check 3 uses the sentence stating that characteristics were compared using the chi-square test as appropriate. Check 4 uses the sentence stating that the logistic models provided odds ratios with 95% CIs.

Alternative explanations were considered. Imputation by last observation carried forward affected 127 participants (Methods). The subgroup means and SDs in Table 1 are reported after imputation, and the subgroup identities hold on the imputed totals, so imputation does not explain the match or the mismatch. A rounding difference between sample and population SDs was tested and ruled out as described above.

Five observations were seen and were not counted as defects:

1. Table 2, LV mass index, DBP block, Model 1, quartile 2: printed 1.21 (0.56) with the ** mark. The footnote defines ** as P below 0.01. The printed estimate and standard error give z of 2.16 and a derived two-sided P of 0.031 (rounding range 0.029 to 0.033). If the cell is a Wald test, the mark is stricter than the estimate supports.
2. Table 4, total myocardial scar, SBP block, Model 1, quartile 4: printed OR 2.15 (1.16 to 4.01) with the ** mark. The derived Wald P from the printed CI is 0.016 (rounding range 0.015 to 0.016), again above the 0.01 threshold in the footnote.
3. Table 1 gives the first quartile upper bound as below 1041.1, while Table 2 gives it as below 1041.0. The gap to the second quartile lower bound of 1041.6 is the same in both tables.
4. Table 1 prints a total mean arterial pressure at Exam 5 of 86.43. The derived weighted mean from its quartile rows is 86.422, and with 0.005 rounding on each quartile mean the weighted mean can reach at most 86.427. The printed 86.43 (interval 86.425 to 86.435) is therefore feasible only in the narrow band 86.425 to 86.427.
5. The Results sentence stating that all comparisons were significant at P below 0.05 sits after the age, race, diabetes, medication, CHF, CHD and LGE comparisons. Table 1 also prints P = 0.217 for smoking and P = 0.050 for heart rate. The sentence is not contradicted when read as limited to the named comparisons.

Observations 1 and 2 are candidates for human review; observations 3 to 5 are recorded for completeness. They depend on the assumption that the starred cells are Wald tests, which the paper does not state, and on the footnote mapping of symbols to thresholds. They were not converted to a finding verdict.

## Limitations & Scope of Verdict

The verdict covers four deterministic checks on printed summary statistics: two subgroup mean and SD conservation checks on Table 1, one contingency check on Table 1 race counts, and one log-scale CI symmetry check on one Table 4 odds ratio. It does not cover the regression coefficients in Tables 2 and 3, the GAM curves, the unreported non-hypertensive subgroup (n = 1002), the J-shaped DBP estimates reported as data not shown, or the supplementary Table S1 and Figure S1, none of which were opened or recomputed.

No individual-level data were available, so the analysis cannot test the modelling choices, the imputation, or the causal interpretation of the paper. The Wald P values are derived from printed intervals and assume symmetric intervals on the log scale. The verdict is a statement that the four printed checks reproduce within the stated rounding. It is not a statement about the study's conclusions, and the four observations above are reported for the reader to weigh.
