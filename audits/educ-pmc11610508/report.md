# Audit Report: Exploring the impact of physical exercise on mental health among female college students: the chain mediating role of coping styles and psychological resilience

- Work ID: `educ-pmc11610508`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1466327`
- PMCID: `PMC11610508`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC11610508, cached from the NCBI efetch endpoint and recorded in `source_snapshot.json`. The paper is a 2024 cross-sectional study of 659 Chinese undergraduate women, recruited in the second half of the 2023 to 2024 academic year. Participants completed the Physical Activity Rating Scale, the College Mental Health Scale, the Brief Coping Styles Questionnaire and the Psychological Resilience Scale. The analysis used SPSS 26.0 with the PROCESS 3.5 plug-in, Model 6, with 5,000 bootstrap resamples and 95% bias-corrected confidence intervals.

Table 1 gives correlations among nine variables, and Table 2 gives the mediation decomposition for three outcome columns: the total sample, the positive-coping subgroup and the negative-coping subgroup. Each column lists a total mediating effect, a direct effect, a total indirect effect and three indirect paths. The supplement and the three path figures were not read.

## Audited Claims & Verbatim Quotes

The audited claim is the internal consistency of the printed mediation estimates in Table 2. Each reported effect is printed with a standard error and a 95% interval, and a reader can check whether each point estimate lies inside its own interval. The paper's Results state that "all three paths exhibited noteworthy mediating effects", and Table 2 is the only place the three paths are quantified. The Methods describe the interval as "a 95% bias-corrected confidence interval (CI)" from "5,000 samples".

The audit also considered the identities that a mediation decomposition implies. In each column the total effect should equal the direct effect plus the total indirect effect, and the total indirect effect should equal the sum of the three indirect paths. The printed numbers satisfy both identities in the total-sample and positive-coping columns. They satisfy the second identity in the negative-coping column, but not the first, which is sealed as a discrepancy.

The Table 1 matrix of nine Pearson correlations was also tested. Correlations computed on one complete sample must form a positive semidefinite matrix. The automated precheck had not scanned this table, so the 36 printed coefficients were entered by hand. The correlation markers are printed without test statistics, so no p-value could be recomputed from the cells.

## Deterministic Forensic Verification

Eighteen checks were sealed in `proof.json`: sixteen containment checks on Table 2, one matrix check on Table 1 and one sum check on Table 2. Ten of the eighteen found a discrepancy. The containment checks cover the eighteen estimates in Table 2 (six rows by three columns). The total mediating effect row is printed with identical values in all three columns, so those three cells form one comparison, and the two duplicates were dropped because identical comparisons are not accepted twice. The kernel `regression_consistency` was run with the printed point estimate and its 95% interval, on a normal reference. No standard error was supplied, so the algebraic interval-from-standard-error test was not run. The only test is whether the point estimate lies inside its interval, which is the appropriate test for a bootstrap interval.

Of the eighteen printed cells, ten reproduced, including the three cells of the total mediating effect row, and eight did not. Among the sixteen containment checks, eight reproduced and eight did not. The kernel returned `REGRESSION_CI_STAT_IMPOSSIBILITY` with the anomaly `point_estimate_outside_ci`:

| Row | Column | Printed estimate | Printed 95% CI |
|---|---|---|---|
| Direct effect | Total | -0.0089 | -0.0083 to -0.0064 |
| Direct effect | Positive coping | -0.0069 | -0.0063 to -0.0044 |
| Direct effect | Negative coping | -0.0079 | -0.0073 to -0.0054 |
| Total indirect effect | Positive coping | -0.0085 | -0.0098 to -0.0086 |
| Total indirect effect | Negative coping | -0.0064 | -0.0087 to -0.0076 |
| Indirect 1 | Positive coping | -0.0055 | -0.0065 to -0.0062 |
| Indirect 2 | Positive coping | -0.0009 | -0.0007 to -0.0003 |
| Indirect 2 | Negative coping | -0.0033 | -0.0028 to -0.0009 |

The Total-column total indirect effect (-0.0065) sits exactly on the upper bound of its interval and reproduced.

The Table 1 matrix fails. The kernel `correlation_matrix_forensics` finds a smallest eigenvalue of about -0.238 (derived), where a valid matrix has none below zero. Coefficients printed to two decimals can move an eigenvalue of this matrix by at most 0.04, so rounding does not explain it.

The effect decomposition was checked in all three columns. In the negative-coping column, the direct effect (-0.0079) and the total indirect effect (-0.0064) sum to -0.0143, not the printed total mediating effect of -0.0154. The gap of 0.0011 is about seven times the largest gap that rounding three values allows (0.00015). It is sealed with `claim_consistency`, which compares the printed total with the sum of its two printed parts. The total-sample and positive-coping columns satisfy the same identity exactly. The three indirect paths sum to the total indirect effect within rounding in every column; that was checked by hand.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing cell, the counterfactual question is what printed interval would have contained the estimate. The gap between the estimate and the nearest bound is 0.0001 in the positive-coping total indirect effect, 0.0002 in the positive-coping Indirect 2 path, and between 0.0005 and 0.0012 in the other six failing cells. The 0.0001 gap sits at the edge of the printed rounding. It could be a rounding artefact if the estimate and the bound were both printed at the rounding boundary. The other seven gaps exceed the largest rounding discrepancy that printed values with half a unit of error in the fourth decimal can produce.

A bias-corrected bootstrap interval would exclude its own estimate only if the estimate sat in the extreme 2.5 percent tail of its own bootstrap distribution. The paper does not print that distribution, so this cannot be recomputed. It is a reasoned bound, and it makes the eight failures hard to explain by the bias correction alone. A mismatch of this size points to a transcription or table-construction error, not to the resampling scheme.

The effect on the headline is recorded as unclear. Every interval in Table 2 excludes zero, so each indirect path is still reported as significant in the same direction. The affected quantities are the printed effect sizes and the correlations. The mediation model is built on the same variables as Table 1, and the raw data are not printed, so it cannot be shown which coefficients are wrong or whether the paths would change. Because the sealed checks concern table arithmetic rather than the underlying data, the verdict does not say which printed cell is wrong.

## Falsification Checks & Alternative Explanations

Each failing cell was considered under the benign alternatives the paper does not rule out. The first is rounding. Each printed estimate and bound carries at most half a unit in the fourth decimal, so a rounding explanation requires a gap under about 0.0001. Seven of the eight failing cells have gaps above that limit. The positive-coping total indirect effect, with a gap of 0.0001, is the one cell where rounding could account for the discrepancy.

The second alternative is a bias-corrected bootstrap, which the Methods name. Such an interval is not centred on the estimate, so a mismatch is not automatically an error. The check was therefore run with the point estimate and bounds as printed, and the bootstrap explanation was bounded as described above. It does not account for the sizes of the gaps.

A third alternative is that the "Total mediating effect" row is not the total effect but some other quantity. The row is identical across the three columns, and in the total-sample and positive-coping columns it equals the direct effect plus the total indirect effect. Under that reading the row is the total effect, and the negative-coping column breaks the identity. Under any other reading the containment checks are unaffected, and those cells all reproduced.

A fourth alternative is that the three columns describe different samples. The Results say the columns cover the overall sample and samples divided by coping style, and the subgroup sizes are not printed. That does not change the interval test, which is internal to each cell, but it means the identity test in the negative-coping column compares values that may come from a different subgroup.

For the Table 1 matrix, the alternatives are rounding and pairwise deletion, where each correlation uses a different set of people. Rounding is too small, as shown above. The Methods say the final 659 were reached after excluding missing data, and no per-pair sample size is printed, so pairwise deletion is not indicated.

The identity failure in the negative-coping column was checked with the printed values only. No alternative reading of the rows produces -0.0154 from -0.0079 and -0.0064.

## Limitations & Scope of Verdict

The verdict covers the internal consistency of the printed Table 2 estimates and intervals, one effect decomposition, and the joint feasibility of the Table 1 correlations. It does not assess the validity of the mediation model, the choice of coping and resilience as mediators, the cross-sectional design, the measurement instruments, or the causal reading of the paths. It does not test the significance claims beyond reading that each printed interval excludes zero, because the bootstrap distribution is not printed.

The supplementary material and the three path figures were not available or not read, so any coefficients shown only there were not checked. The Table 1 correlations were not tested for significance because no test statistic is printed. The indirect-path sums agree and were verified by hand only, so they are recorded as inconclusive in the examination inventory.

The ten findings are deterministic statements about printed cells in this cached text. They do not establish which printed value is wrong, whether the error lies in the text or the table, or whether a corrected version of the paper exists. Any erratum would need to be checked against the journal record, which was not retrieved.
