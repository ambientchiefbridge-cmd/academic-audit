# Audit Report: Heterogeneous effects of Medicaid coverage on cardiovascular risk factors: secondary analysis of randomized controlled trial.

- Work ID: `appl-pmc11417663`
- Track: `applied-econ`
- DOI: `10.1136/bmj-2024-079377`
- PMCID: `PMC11417663`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The target is a secondary analysis of a randomized lottery trial of Medicaid coverage, published in BMJ in 2024. Its canonical source is the PMC JATS XML, pinned in the snapshot as `pmc_pmc11417663` (SHA-256 `0752e01a6303e7f5424bbe4f112250ca1cafdb3012a4a3d6ce2d25c708e50ba2`). No registry source was pinned for this work.

The paper contains three tables and one figure. Precheck recorded one supplement and one S3 figure scan entry; the figure was not used, and no value in this audit was read from a figure image. The printed counts that can be recomputed are in Table 1 (control group n = 5,796 and lottery group n = 6,338) and Table 2 (overall population n = 12,134, high benefit group for systolic blood pressure n = 8,593, and high benefit group for HbA1c n = 6,937). Table 3 reports local average treatment effects with bootstrap intervals; those estimates depend on microdata that were not available, so they were not recomputed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed sex and education percentages in Table 1 and Table 2, the printed overall age mean in Table 2, and the group sizes stated in the table headers. Each quote below was extracted with the verification tool.

Table 1, age and sex rows: "Age, mean (SD), years 40.56 (11.68) 40.96 (11.71)" and "Sex Female 3296 (56.9) 3564 (56.2) Male 2500 (43.1) 2774 (43.8)"

Table 1, education rows: "Less than high school 1193 (20.6) 1297 (20.5) High school or GED 2674 (46.1) 2834 (44.7) College or above 1929 (33.3) 2205 (34.8)"

Table 2, overall age and sex rows: "Age, mean (SD), years 40.8 (11.7)" and "Sex: Female 6860 (56.5) 4186 (48.7) 4097 (59.1) Male 5274 (43.5) 4407 (51.3) 2840 (40.9)"

Table 1 footnote: "Data are numbers (%) unless stated otherwise. The self-reported race and ethnicity categories were not exclusive because participants reported as many races and ethnic groups as they wished."

Table 2 footnote: "The high benefit group was defined by the estimated conditional local average treatment effect"

## Deterministic Forensic Verification

Five checks were run, and all five returned REPRODUCED_CLEAN.

1. Control-group sex (`chk-t1-control-sex-pct`, contingency): counts 3,296 and 2,500 with row total 5,796 and the printed percentages 56.9 and 43.1.
2. Control-group education (`chk-t1-control-education-pct`, contingency): counts 1,193, 2,674 and 1,929 with row total 5,796 and printed percentages 20.6, 46.1 and 33.3.
3. High benefit group for systolic blood pressure, sex (`chk-t2-sbp-group-sex-pct`, contingency): counts 4,186 and 4,407 with row total 8,593 and printed percentages 48.7 and 51.3.
4. Overall population, sex (`chk-t2-overall-sex-pct`, contingency): counts 6,860 and 5,274 with row total 12,134 and printed percentages 56.5 and 43.5.
5. Overall age mean (`chk-t1-age-mean-groups-to-overall`, table_ratio_and_subgroup, subgroup mode): control and lottery means of 40.56 and 40.96, weighted by 5,796 and 6,338, compared with the printed overall mean of 40.8.

Printed values are the counts, percentages, means and sample sizes in the tables. Derived values were computed by the verification code from those printed values, for example 3,296/5,796 = 56.867% and (5,796 x 40.56 + 6,338 x 40.96)/12,134 = 40.769. Each recomputed percentage matches its printed value at one decimal, and each set of counts sums to the stated denominator.

A wider scan was also run across all 82 printed percentages in Tables 1 and 2 that have a stated count and denominator. Zero were inconsistent with their printed counts at the printed precision. This scan is supporting context and is not counted as a separate check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each contingency check, a printed value would have been a mismatch if it differed from the derived value rounded to one decimal. The derived values are 56.867 and 43.133 for control sex, 20.583, 46.135 and 33.282 for control education, 48.714 and 51.286 for the systolic blood pressure high benefit group, and 56.535 and 43.465 for overall sex (all computed). The printed values agree with these derived roundings. The printed percentages in each set also sum to 100.0 (derived: 56.9 + 43.1, 20.6 + 46.1 + 33.3, 48.7 + 51.3 and 56.5 + 43.5), so no printed set departs from the expected total.

For the age mean, the weighted mean of the printed group means is 40.769 (derived). The printed overall mean is 40.8, whose rounding interval is 40.75 to 40.85. The weighted mean lies inside this interval, with a margin of 0.019 from the lower edge and 0.081 from the upper edge (derived). Rounding of the two group means, each to two decimals, moves the weighted mean by at most 0.005, giving a range of 40.764 to 40.774 (derived). That range is also inside the interval. The verifier was run with a one-decimal tolerance for all values, which is wider than the subgroup rounding requires. The result is the same under the narrower tolerance.

Sensitivity to the denominator is limited to the stated sizes, which are internally consistent. Table 1 control counts sum to 5,796 for sex and education, and the lottery education counts sum to 6,336, two fewer than the stated 6,338. The footnote reports that education status was missing for two lottery participants, which accounts for the difference exactly (derived). Table 2 race counts sum to more than the population because categories were not exclusive, as the footnote states, so no race row was used as a contingency check.

## Falsification Checks & Alternative Explanations

Race rows sum to more than the group sizes (derived 13,534 against 12,134 in Table 2, and 6,473 against 5,796 for the control group in Table 1). The Table 1 footnote states that these categories were not exclusive, which accounts for the excess. Those rows were not used in any check.

The age mean check used the printed group means and sizes. A printed overall mean that was inconsistent with the group means would have been flagged, and none was. An alternative explanation for a mismatch would be a different weighting, for example a trial-weighted or cluster-weighted mean; the table does not state the weighting, so the check assumes weighting by individual counts, as the tables imply.

The sex and education checks assume the printed counts are the complete denominators. The lottery education footnote discloses two missing responses, and the control education counts sum exactly to the control group size, so no missing response is undisclosed in the control arm.

Not counted: the Table 3 difference rows and the bootstrap intervals. Their derivation depends on the analysis model, which the tables do not specify in enough detail to recompute. Reading the Table 3 difference row for the systolic blood pressure high benefit group as its local average treatment effect minus the overall local average treatment effect (-2.93 minus -0.62) gives -2.31 (derived), and the printed difference is -2.30. Given two-decimal rounding of both inputs, the derived range is -2.32 to -2.30, which contains the printed value. This reading is not counted, because the table does not define the difference and the verifier did not check it.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic in Tables 1 and 2 and the age mean in Table 2. It does not recompute the local average treatment effects, the take-up rates, the bootstrap confidence intervals, or the high benefit group definitions in Table 3, because the microdata were not available to this audit. The one supplement file recorded by precheck was not retrieved. The figure was not used.

The REPRODUCED_CLEAN verdict rests on five checks that each passed. It is not a statement about the trial's conclusions, the causal interpretation of the effects, or the quality of the analysis beyond the printed table arithmetic. No discrepancy was found that required a finding verdict.
