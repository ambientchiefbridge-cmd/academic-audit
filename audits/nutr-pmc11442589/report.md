# Audit Report: Chronic low-grade inflammation associated with higher risk and earlier onset of cardiometabolic multimorbidity in middle-aged and older adults: a population-based cohort study.

- Work ID: `nutr-pmc11442589`
- Track: `nutrition-epi`
- DOI: `10.1038/s41598-024-72988-7`
- PMCID: `PMC11442589`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The target is a population-based cohort study of an inflammation composite score (INFLA-score) and the risk of cardiometabolic multimorbidity (CMM), published in Scientific Reports on 2024-09-30 according to the editorial metadata in the cached record (received 2024-07-13, accepted 2024-09-12). The canonical source for this audit is the PMC JATS XML record, `pmc_pmc11442589` (`jats_xml`), retrieved from the efetch URL recorded in the source snapshot, with SHA-256 `2bf47240a2728a3bcf174c50934f56aee2e91d307f96f50be2c3c12a82874708`.

The precheck counted two tables, five figures and two supplement files. Table 1 reports baseline characteristics by quartile of the INFLA-score, with quartile sizes of 61,976, 59,110, 76,506 and 76,212. Table 2 reports hazard ratios (HR), 95% confidence intervals and absolute risks (AR) for cardiometabolic multimorbidity and for four component outcomes: coronary artery disease, type 2 diabetes, hypertension and stroke. The publisher HTML page, the supplement files and the figure images were not opened for this audit.

## Audited Claims & Verbatim Quotes

Claim 1, the analysis design, from the methods section: "Cox proportional hazards models. The proportional hazard assumption was evaluated using the Schoenfeld Residuals test, with no observed violations." The same section states: "Two Cox regression models were developed: Model 1 was adjusted for age, sex and race, while Model 2 was further adjusted for variables from Model 1."

Claim 2, a per-unit result from the results text: "In Cox regression model 1, a 1-point increase in INFLA-score corresponded to a 5.2% increase in HR and a 0.25% increase in AR for CMM (Table 2)." The Table 2 row for CMM reads "Per unit increase 1.052 (1.049-1.055) < 0.001 0.250 (0.249-0.251)", which agrees with the text at the stated precision.

Claim 3, the Model 1 quartile 4 rows of Table 2, which carry the paper's headline gradient. For CMM the row reads "Quartile 4 76,212 978,158.79 2.21 (2.10-2.32) < 0.001"; for type 2 diabetes "Quartile 4 76,212 106,825,4.08 3.19 (2.98-3.42) < 0.001"; for coronary artery disease "Quartile 4 76,212 105,661,3.96 1.68 (1.61-1.76) < 0.001". The person-years entries printed with a comma inside the decimal part are not used in any check.

Two further printed passages were examined and are reported without being counted. The Table 2 hypertension block reads "Quartile 3 76,506 101,865,7.63 1.38 (1.34-1.12) < 0.001". The results text reads "Compared with the lowest quartile, the HR of CMM increased sequentially by 21%, 55%, and 1.21-fold, respectively."

## Deterministic Forensic Verification

All values below are either printed in the source (hazard ratios, interval bounds, P values, sample sizes), derived by the audit (log-scale midpoints, rounding bounds, Wald standard errors and z values), or read off a figure image (none). No value was read off a figure image.

Check `chk-tab2-cmm-m1-per-unit-ci-midpoint` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, 3 decimals) tests the Model 1 per-unit HR for CMM, 1.052 (1.049 to 1.055). The log-scale midpoint of the interval differs from the log of the printed HR by 0.0000 at printed precision. Under 3-decimal rounding bounds the difference lies between -0.00095 and 0.00095, which contains zero. The implied Wald standard error is 0.00145 and the implied z is 34.84, consistent with the printed P below 0.001. An earlier draft passed a confidence level of 95 rather than 0.95 to the kernel for this check, which left the interval test inactive; the parameter was removed so the kernel uses its 0.95 default.

Check `chk-tab2-cmm-m1-q4-ci-midpoint` tests the CMM Model 1 quartile 4 HR, 2.21 (2.10 to 2.32). The geometric mean of the bounds is 2.207 (derived), the log difference is +0.00124, the implied standard error is 0.02542 and z is 31.2 (derived).

Check `chk-tab2-t2dm-m1-q4-ci-midpoint` tests the type 2 diabetes Model 1 quartile 4 HR, 3.19 (2.98 to 3.42). The geometric mean is 3.192, the log difference is -0.00076, the standard error is 0.03513 and z is 33.02 (all derived).

Check `chk-tab2-cad-m1-q4-ci-midpoint` tests the coronary artery disease Model 1 quartile 4 HR, 1.68 (1.61 to 1.76). The geometric mean is 1.683, the log difference is -0.00198, the standard error is 0.02272 and z is 22.83 (all derived). All four checks return REPRODUCED_CLEAN from the kernel, and every implied z is far beyond the value needed for the printed P below 0.001.

Full sweep of Table 2 (computed outside the proof file). Of the 40 printed HR cells with intervals (five outcomes, two models, quartiles 2 to 4 and the per-unit row), 38 have a log-scale midpoint difference interval under rounding bounds that contains zero. Two cells do not. The hypertension Model 1 quartile 3 cell prints 1.38 with bounds 1.34 and 1.12: under 2-decimal rounding the smallest lower bound (1.335) exceeds the largest upper bound (1.125) by 0.210, so the printed interval is reversed and excludes its own estimate. The hypertension Model 1 per-unit cell, 1.036 (1.031 to 1.038), has a difference interval of 0.00049 to 0.00242 under 3-decimal bounds, an offset of 0.00145 on the log scale that the kernel tolerance does not flag. Neither cell is counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from a printed row through the rounding bounds and the log-scale midpoint test to the verdict. For a Cox model with a Wald interval, the log of the hazard ratio sits at the centre of the log interval, so the geometric mean of the bounds should reproduce the printed ratio within rounding. The four counted rows do so, with log differences between -0.00198 and +0.00124 (derived), and the maximum point-level difference among the 38 consistent cells is 0.006 on the log scale, in the Stroke Model 1 quartile 2 cell, which lies within its rounding interval.

For the reversed hypertension row, holding the printed lower bound 1.34 and point estimate 1.38 fixed, a symmetric log interval would need an upper bound of about 1.421 (computed as 1.38 squared divided by 1.34). This is a computed candidate only, and the cached record contains no evidence of the intended value. The printed upper bound 1.12 equals the Model 2 upper bound in the same row (1.09, 1.05 to 1.12), which is consistent with a cell carried across columns during typesetting. Because the correct value cannot be recovered and the pattern has a direct typesetting explanation, the row is disclosed rather than counted.

## Falsification Checks & Alternative Explanations

The required falsification field for each counted check is the methods quote that defines the Cox models, recorded in the proof file. The kernel reruns the interval test during sealing.

Alternative explanation 1 for the counted checks is that the intervals were produced by a method other than a Wald interval, such as a profile-likelihood or bootstrap interval, which can be asymmetric on the log scale. With samples of this size such methods give nearly symmetric intervals, and the counted rows are symmetric within rounding, so this alternative does not change any check.

Alternative explanation 2 concerns the reversed hypertension interval. A single mistyped digit in the upper bound, or a value carried from the adjacent Model 2 column, would produce this pattern without any change to the analysis. The printed P below 0.001 is compatible with the candidate upper bound of 1.421 (implied z about 21.5), so it does not identify which value is wrong. The audit cannot determine the origin and does not assume one. Because a typesetting-level explanation fits and the defect does not alter any conclusion drawn from the table, it is reported but not counted.

Alternative explanation 3 concerns the phrase "1.21-fold" for the CMM quartile 4 comparison, where Table 2 prints 2.21. A ratio of 2.21 is a 121 percent increase, so the phrase is consistent with the table if read as a 1.21-fold increase over the reference, although it is worded ambiguously next to "21%" and "55%" for the other quartiles. It is reported but not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on four counted log-scale interval checks in Table 2. It establishes that those printed hazard ratios agree with their printed intervals and P values; it does not establish that the models, adjustment sets or the inflammation composite score are appropriate. Table 1 was read but its counts and percentages were not recomputed. The two supplement files were not opened. The five figures were not used, so no value was read off an image. The source is the PMC JATS rendering, and the publisher's HTML or PDF was not compared with it.

Seen and not counted: the reversed interval in the hypertension Model 1 quartile 3 row (1.38, 1.34 to 1.12); the hypertension per-unit offset of 0.00145 on the log scale; the text phrase "1.21-fold" against the printed 2.21; and several person-years entries whose comma placement is not a decimal point, such as 106,256,6.97 for coronary artery disease quartile 3. The quartile sizes in Table 1 are unequal, which the table footnote attributes to tied integer scores.
