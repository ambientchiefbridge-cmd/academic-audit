# Audit Report: Which Students With Disabilities are Placed Primarily Outside of U.S. Elementary School General Education Classrooms?

- Work ID: `educ-pmc10090523`
- Track: `education-policy`
- DOI: `10.1177/00222194221094019`
- PMCID: `PMC10090523`
- Journal: Journal of learning disabilities

## Target Work & Canonical Source Anchors

This audit covers the 2023 article by Morgan, Woods, Wang, Farkas, Hillemeier, and Mitchell in the Journal of Learning Disabilities, which reports longitudinal analyses of whether racial or ethnic disparities in placement outside general education classrooms remain after kindergarten covariates are controlled. The canonical source is the PMC JATS full-text XML for PMC10090523, retrieved from the NCBI efetch endpoint and recorded in `source_snapshot.json` with SHA-256 `7205dba6a9ba01538581ce37ff3c770caea1a375b94dd30881735c5cda4c6787`.

The audit reads two printed tables. Table 1 covers the ECLS-K 1998 sample with first, third, and fifth grade sample sizes printed as n = 590, n = 780, and n = 910. Table 2 covers the ECLS-K 2011 sample with printed sample sizes of n = 740, n = 1,050, and n = 1,130. Each table reports odds ratios, effect sizes (ES), and 95% confidence intervals for kindergarten predictors, first without covariates and then with covariates. The table notes state that analyses include state fixed effects, that ES values follow Chinn (2000), and that a marked "a" denotes a p value that is nonsignificant after Benjamini-Hochberg correction across three timepoints.

No figure images were used. Every value discussed below is either printed in the table cells of the XML (cell values, sample sizes, and stars), or derived by the audit from those printed values (log-scale midpoints, effect sizes, approximate p values, rounding bounds, and counts).

## Audited Claims & Verbatim Quotes

The abstract makes a counting claim about the twelve Black or Hispanic tests. The verbatim phrase is "Of the resulting 12 Black or Hispanic grade-year-specific tests, 11 (i.e., 92%) indicated that controls for kindergarten explanatory factors". The twelve tests are two tables, two racial or ethnic groups, and three grades (2 x 2 x 3 = 12), which matches the printed structure.

The three odds-ratio rows that carry the checks are quoted from the table cells:

- Table 1, no covariates, Black, fifth grade: printed odds ratio 2.01, printed ES 0.39, printed 95% CI [1.22, 3.32], marker "**".
- Table 2, with covariates, Low K Math, fifth grade: printed odds ratio 4.53, printed ES 0.83, printed 95% CI [2.86, 7.17], marker "***".
- Table 2, with covariates, more than 20% Hispanic school, fifth grade: printed odds ratio 2.62, printed ES 0.53, printed 95% CI [1.50, 4.57], marker "***".

The table note reads "Analyses include state fixed effects", which is the methods statement used for the falsification field.

## Deterministic Forensic Verification

Three checks were run with the `table_ratio_and_subgroup` check type in its `log_ratio_ci_midpoint` mode, at two-decimal precision. For each row, the printed odds ratio is compared with the geometric mean of the printed interval bounds, allowing each printed value to vary by plus or minus 0.005.

- chk-1 (Table 1, Black, fifth grade, no covariates): the recomputed geometric-mean range is 2.0069 to 2.0182, and the printed odds ratio window is 2.005 to 2.015. The two ranges overlap, so the midpoint is consistent. The derived two-sided p value from the interval is about 0.0063, with a range of 0.0058 to 0.0068 under rounding of the bounds. This is consistent with the printed double marker, which denotes p below .01.
- chk-2 (Table 2, Low K Math, fifth grade, with covariates): the recomputed geometric-mean range is 4.5228 to 4.5339, and the printed window is 4.525 to 4.535. The ranges overlap. The derived p value is below 0.0001 under all rounding combinations, consistent with the printed triple marker.
- chk-3 (Table 2, more than 20% Hispanic school, fifth grade, with covariates): the recomputed geometric-mean range is 2.6124 to 2.6240, and the printed window is 2.615 to 2.625. The ranges overlap. The derived p value is about 0.0007, with a range of 0.00067 to 0.00074, consistent with the printed triple marker.

Beyond the three checks, the same arithmetic was applied to all 114 odds-ratio rows across the two tables (57 per table, covering both covariate blocks). Two further tests were applied to each row. First, the printed ES was compared with the conversion ES = ln(OR) x sqrt(3) / pi, using the rounding bounds on the odds ratio. All 114 printed ES values fall within those bounds. Second, the printed marker was compared with the derived p value from the interval. Every row agrees with its marker except one, described under discrepancies below. All seven rows marked "a" have derived unadjusted p values below .05, which is the expected pattern for values the table notes describe as nonsignificant after the disclosed Benjamini-Hochberg correction; they are not counted.

The abstract count of 11 is a derived count from the printed markers. Among the twelve Black or Hispanic rows with covariates, eleven carry no significance marker when the "a" rows are treated as nonsignificant under the disclosed correction. The one remaining row is Table 2, Black, first grade, marked "*". If the "a" row for Table 2, Hispanic, first grade (printed 95% CI [1.05, 4.68]) is read on unadjusted intervals alone, the count becomes ten of twelve. The eleven figure therefore depends on the correction convention that the table notes disclose.

Discrepancies seen but not counted:

- Table 1, with covariates, Low K Read, third grade: the printed odds ratio is 2.78 with marker "***", and the printed interval is [1.49, 5.18]. The derived p value is about 0.0012 to 0.0014, which corresponds to the "**" band rather than the "***" band. The significance decision is unchanged, so this is not counted.
- The Table 1 and Table 2 notes define "Low K Self-Reg" and cite its threshold, but neither table contains a row with that label. Not counted; it may be a note carried over from a longer model.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three-step path used here: the printed table cells are the canonical source, the log-ratio midpoint and ES conversion are the deterministic checks, and the verdict rests on whether each printed value sits inside its rounding bounds. No counterfactual value was needed, because no check produced an impossibility. For the three checked rows, the printed odds ratio would need to differ from its present value by more than 0.005 to fail the midpoint test, and the geometric-mean range does not move far enough to produce that. The sensitivity of the significance markers was examined through the p-value ranges given above: the chk-1 p value ranges from 0.0058 to 0.0068, which stays below .01, and the chk-3 range of 0.00067 to 0.00074 stays below .001. The chk-2 range is far below .001 under all rounding combinations.

The sensitivity of the twelve-test count to the correction convention is the only sensitivity that changes a reported number. The eleven count holds under the disclosed Benjamini-Hochberg convention and gives ten under unadjusted intervals. Neither convention changes the qualitative reading that the covariate-controlled estimates are mostly nonsignificant.

## Falsification Checks & Alternative Explanations

The REPRODUCED_CLEAN verdict requires two substantive verified checks, and three were run. Each check passed its midpoint test, and the required methods falsification field is supported by the table note quoted above. The check results are therefore consistent with the printed table values, and they are not evidence of an arithmetic defect.

Alternative explanations for the printed values are not tested here. A different covariate set, a different standard-error estimator, or a different treatment of the state fixed effects could produce different odds ratios and intervals, and none of those alternatives can be recomputed from the printed tables alone. The restricted-use ECLS-K data files that the table sources name are not available to this audit, so the model cannot be refitted. The internal consistency of the printed values is what this audit can establish; the choice of model is outside its reach.

The ratio check does not test whether the regression terms are correctly specified. It also does not test whether the sample sizes printed in the table headers match the analytic samples, since the analytic sample sizes are not printed separately from the headers.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the printed values of Tables 1 and 2 at the stated rounding precision. It covers the arithmetic of the odds ratios, intervals, effect sizes, and significance markers, and it covers the counting claim in the abstract under the disclosed correction convention. It does not cover the underlying data, the choice of covariates, the causal reading of placement effects, or the policy conclusions drawn from them.

The derived quantities in this report are the geometric means, rounding windows, effect sizes, approximate p values, and counts. The printed quantities are the odds ratios, intervals, effect sizes, sample sizes, and markers as they appear in the table cells. No values were read from figure images. The one marker discrepancy and the missing "Low K Self-Reg" row are reported above and were not counted as findings.
