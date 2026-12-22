# Audit Report: A sequential integrating virtual simulation and authentic video for preschool teacher candidates' observational skills training: A design-based intervention study

- Work ID: `educ-pmc13592612`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0358951`
- PMCID: `PMC13592612`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc13592612` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13592612&retmode=xml` (SHA-256: `0be6471be2779110c30bd654b135980146afc458b6d43ca2b00eff951f44f5d1`)

The paper reports a design-based intervention in which one intact class of 46 early-childhood students (38 female, 8 male) completed four sequential workshops: workshop 1 used virtual simulation (VS), and workshops 2 to 4 used authentic video (AV). Group observation assignments were scored on observation, analysis and support dimensions. The text states that nine groups submitted assignments, one group was excluded, and 32 valid texts remained, described as 8 groups by 4 workshops. Thirty-four students completed all three questionnaire waves (30 female, 4 male). Those stated counts are used here to set degrees of freedom: 8 groups give paired df = 7, and 34 students give paired df = 33. The degrees of freedom are derived, not printed. The paper states that raw data are restricted for ethics reasons, so no recomputation from raw data was possible. Only the JATS text and its five tables were read. Figures were not used, and no values were read off a figure image.

## Audited Claims & Verbatim Quotes

The five sealed claims are the Wilcoxon signed-rank z results printed next to each paired comparison. Each is quoted from the JATS source:

- Total score, VS versus AV, group assignments: "z = -2.375, p = 0.018 < 0.05" (Results, group observation assignments; Table 2).
- Analysis dimension, VS versus AV: "z = -2.328, p = 0.020 < 0.05" (Table 2).
- Purposefulness, questionnaire: "z = -2.668, p = 0.008 < 0.01" (Table 3).
- Analysis dimension, workshop 2 versus workshop 3: "z = -2.524, p = 0.012 < 0.05" (Results, longitudinal analysis dimension; Table 4, labels T22 and T32).
- Support dimension, workshop 2 versus workshop 4: "z = -2.226, p = 0.026 < 0.05" (Table 4).

The paired t statistics printed beside the same comparisons are recomputed below but are not sealed.

## Deterministic Forensic Verification

Rows run: 50 printed p-values were recomputed. These are the 25 paired t-test rows and the 25 Wilcoxon signed-rank z rows across Tables 2 to 5. The t-test p-values use a two-sided Student t survival function at the stated df. The Wilcoxon p-values use a two-sided normal approximation from the printed z. Rounding bounds were taken as plus or minus 0.0005 on each printed statistic, and the resulting p-range was compared with the rounding interval of the printed p. All 50 rows reproduce at printed precision. Rows sealed: 5 (the five Wilcoxon z rows named above). The paired t-test rows were recomputed but not sealed. The kernel's t-test branch requires a printed degrees-of-freedom value, and the df here is derived as n - 1 from the stated group or student count, so no printed binding exists. The Wilcoxon z rows need no df and were sealed. Their normal-approximation p-values are two-sided, and the rounding range is plus or minus 0.0005 on the printed z.

Printed versus recomputed values for the sealed rows:

- Total score, VS/AV: printed z = -2.375, p = 0.018. Recomputed p = 0.01755 (rounding range 0.01753 to 0.01757).
- Analysis dimension, VS/AV: printed z = -2.328, p = 0.020. Recomputed p = 0.01991 (0.01989 to 0.01994).
- Purposefulness: printed z = -2.668, p = 0.008. Recomputed p = 0.00763 (0.00762 to 0.00764).
- Analysis, workshop 2 versus workshop 3 (Table 4 labels T22 and T32): printed z = -2.524, p = 0.012. Recomputed p = 0.01161 (0.01159 to 0.01162).
- Support, workshop 2/4: printed z = -2.226, p = 0.026. Recomputed p = 0.02601 (0.02598 to 0.02605).

Paired t-test rows recomputed but not sealed. For the t-test rows, the printed t and the df from the stated counts (7 for 8 groups, 33 for 34 students) give two-sided Student-t p-values. All 25 t rows in Tables 2 to 5 reproduce at printed precision. Examples: total score t = 3.439 (df 7) gives p = 0.01085 (range 0.01084 to 0.01086) against printed 0.011; purposefulness t = 2.956 (df 33) gives p = 0.00572 against printed 0.006; Table 4 analysis t = 6.093 (df 7) gives p = 0.00049 against printed "< 0.001"; Table 5 total t = 2.550 (df 33) gives p = 0.01560 (0.01558 to 0.01562) against printed 0.016.

The printed Cohen's d values agree with t divided by the square root of n for the rows checked. For n = 8 the derived values are 1.2159, 1.2304, 0.9001 and 2.1542, against printed values of 1.216, 1.231, 0.900 and 2.154. For n = 34 the derived values are 0.5069 and 0.4373, against printed values of 0.507 and 0.437. Effect size is a re-expression of the same t statistic, so it was not entered as a separate check.

Sibling conservation was run on Table 2 and on the Table 5 total. The Table 2 total should equal the sum of the three dimension means for each condition. For AV, 35.38 + 24.75 + 24.88 = 85.01 against a printed total of 85.00, which is consistent within rounding. For VS, 34.50 + 23.69 + 23.63 = 81.82 against a printed total of 81.75, which is not consistent within rounding (derived sum range 81.805 to 81.835; printed total range 81.745 to 81.755). This is listed in the discrepancies below. For Table 5, the item-weighted mean (3 disciplinary items and 6 methodological items, as stated in the text) gives 3.7733, 3.9967 and 4.0233 at T1, T2 and T3. These round to the printed totals 3.77, 4.00 and 4.02, so that conservation holds. It is not entered as a check.

Discrepancies found and not entered in the checks list. They are recorded here only:

1. Table 2, VS total. The printed total of 81.75 does not equal the sum of the printed VS dimension means, which is 81.82. The gap is 0.07 point. Changing the analysis-dimension cell from 23.69 to 23.62 (one digit) gives exactly 81.75. The text also prints 23.69 for that cell, so the one-digit explanation is not confirmed, and the cell was not altered in any check.
2. Total observational knowledge. One passage of the text gives p = 0.735 for the change from 4.00 to 4.02. Table 5 and the Results paragraph on Table 5 print p = 0.736 for the same paired comparison (t = -0.340, df = 33). The recomputed p is 0.73601, with rounding range 0.73564 to 0.73638. The text value lies outside that range by 0.001 and does not change the decision (not significant).
3. Interval labels. The text describes each bracketed interval as a 95% CI for the mean difference. The printed intervals match, to 0.001, the 95% confidence interval for Cohen's d obtained by inverting the noncentral t distribution for the same t and n. Examples: Table 2 total, printed [-2.126, -0.261] against derived d-interval [-2.126, -0.261] in magnitude; Table 4 workshop 2/3, printed [-3.439, -0.833] against derived [-3.439, -0.833]; Table 5 T1/T2, printed [-0.787, -0.082] against derived [-0.787, -0.082]. The 95% CI for the raw mean difference, derived from the printed means and t, is wider and differs. For Table 2 total the derived interval is [-5.485, -1.015]. For Table 4 workshop 2/3 it is [-1.513, -0.667]. For Table 5 T1/T2 it is [-0.414, -0.046]. Under the assumption that the bracketed values are d-scale intervals, the printed values reproduce, so this item is recorded with that assumption stated.
4. Robustness-test description. The text (Table 5 discussion) says non-parametric Friedman tests were conducted and "the results were consistent with the parametric tests." Table 5 reports Wilcoxon signed-rank tests, not Friedman tests. For the T1/T3 disciplinary-knowledge pair, the parametric p is 0.063 (not significant) and the Wilcoxon p is 0.040 (significant at 0.05), so the decision differs for that pair. Both printed p-values reproduce. The consistency statement is not supported for that pair.

Rows that miss or sit near the 0.05 threshold, with recomputed p-values: Table 2 support t, p = 0.038 (0.03830 to 0.03835); Table 2 support Wilcoxon z = -1.983, p = 0.047 (0.04731 to 0.04742); Table 3 acuity t, p = 0.048 (0.04781 to 0.04792); Table 3 acuity Wilcoxon z = -1.937, p = 0.053 (0.05268 to 0.05281); Table 4 workshop 2/4 analysis t, p = 0.038 (0.03808 to 0.03813) and Wilcoxon z = -1.904, p = 0.057 (0.05685 to 0.05698); Table 5 T1/T2 disciplinary-knowledge Wilcoxon z = -1.915, p = 0.055 (0.05543 to 0.05556); Table 5 T1/T3 disciplinary knowledge, t p = 0.063 (0.06256 to 0.06269). The Table 3 comprehensibility Wilcoxon p = 0.489 reproduces only at the upper end of its z rounding range (derived range 0.48801 to 0.48861 against printed interval 0.4885 to 0.4895). It is noted here and is not a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the chain used for each sealed check: printed Wilcoxon z, recomputed two-sided normal p, and printed p. It also marks the VS total conservation gap and the other listed discrepancies.

The sealed Wilcoxon z rows do not depend on df. For the paired t rows, which were recomputed but not sealed, sensitivity to the df assumption is large for some rows and small for others. For the Table 2 total, df = 31, which would treat all 32 texts as independent pairs, gives p = 0.00169. That does not reproduce the printed 0.011, so of these two readings only the 8-group pairing (df = 7) reproduces. For Table 5 total, df = 7 would give p = 0.0381 against a printed 0.016, so the 34-student reading (df = 33) is the one that reproduces. For Table 3 purposefulness, df = 31 gives p = 0.00591, which rounds to the same printed 0.006, so that row cannot separate df 31 from df 33 at three decimals.

Sensitivity to the t rounding bound is small. Across plus or minus 0.0005 on t, the total-score p stays between 0.01084 and 0.01086, which does not cross any printed rounding boundary or the 0.05 threshold. For the VS total, the counterfactual that would close the gap is one of two alternatives: the total is 81.82 (derived sum), or one dimension mean is 0.07 lower. The one-digit change 23.69 to 23.62 is the only single-digit cell change that closes the gap exactly. No value was asserted as the true one.

For the interval labels, the counterfactual is the mean-difference reading. Under that reading the Table 2 total interval would be [-5.485, -1.015], which differs from the printed interval. The printed intervals reproduce exactly under the d-scale reading.

## Falsification Checks & Alternative Explanations

Three benign alternatives were run. First, the df alternatives above for the recomputed t rows. Second, the d-scale reading of the bracketed intervals, which reproduces the printed values to 0.001 for every bracket tested (after the sign convention for negative t), so those rows pass under that stated assumption. Third, the 25 Wilcoxon robustness rows, all of which reproduce; five of them are the sealed checks.

The alternative explanation that the VS total is correct and one dimension mean is wrong was not resolved. Dimension means and the total each appear in the text and in the table, and the text repeats 23.69 for the analysis dimension. A transcription error in the text and table together is possible, but no printed source resolves it.

Two numerical coincidences were checked and are not duplication errors. The t value -2.550 appears in Table 4 (df 7, p = 0.038) and in Table 5 (df 33, p = 0.016). The different p-values follow from the different df, so the two rows are not copies of each other. The lower bound of the Table 4 interval, -3.439, equals the Table 2 t value. The Table 4 interval reproduces as a d-scale interval independently, so it is not a copied value. The Table 3 persistence rows are identical (both 3.26 with SD 1.05, t = 0.000, p = 1.000). Other rows differ, so this is not a whole-row duplication.

## Limitations & Scope of Verdict

The verdict covers only the five Wilcoxon z rows that were sealed. The 50 printed p-values were recomputed, but the other 45 are reported and not sealed. It does not assess the design, the rubric, the rater reliability, the questionnaire validity, or the interpretation of the results. The inter-rater ICC of 0.753 (95% CI 0.494 to 0.880) and the Cronbach alpha range of 0.608 to 0.899 were printed in the text and were not recomputed. GRIM and GRIMMER were not run, because the item-level data needed to test integer feasibility of the dimension means are not printed. The supplementary S1 Table and the other supplements were not examined. Raw data are restricted by the paper's ethics statement, so the analysis used printed values only.

The REPRODUCED_CLEAN verdict is given on the five sealed Wilcoxon z checks, which meet the minimum of two substantive checks. The t rows that reproduce were not sealed, so the verdict does not depend on them. The four discrepancies listed above are not entered in the checks list. Items 1 and 2 are a possible single-cell typo and a p-value difference that does not change a decision. Items 3 and 4 are labeling and description issues with no kernel check attached. Each is stated here so the reader can weigh it. This verdict does not rule out those discrepancies.
