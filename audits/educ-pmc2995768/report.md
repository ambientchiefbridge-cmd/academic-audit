# Audit Report: Using invention to change how students tackle problems

- Work ID: `educ-pmc2995768`
- Track: `education-policy`
- DOI: `10.1187/cbe.10-02-0012`
- PMCID: `PMC2995768`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc2995768` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2995768&retmode=xml` (SHA-256: `2a3d17efa0ad66a512ebbdb23eb51ceb4e27458efda54d0e4965b44943e0985e`)

The target is a 2010 CBE Life Sciences Education report on a first-year biology course at the University of British Columbia (Biology 112). Students in the January 2009 semester were randomly assigned to invention activities (IA), structured problem-solving activities (SPSA), or a control group. The Methods report 170 IA students, 170 SPSA students and 91 control students across the semester. A subset of 10 IA, 10 SPSA and 7 control students completed individual think-aloud interviews, and the interview analysis uses one-way ANOVA with group contrasts. The record has two tables. Table 1 is the second interview question and its scoring rubric, which contains no statistics. Table 2 gives the ANOVA and contrast statistics for the number of solution threads, the time to the first thread, and the time per thread. The Results text also prints three further tests: an independent t-test on off-task time, and two Pearson chi-square tests on categories of student comments. Figures were not read for numeric values.

## Audited Claims & Verbatim Quotes

The audit tested the printed test statistics, their degrees of freedom, and their printed p-value bounds. Ten statistics come from Table 2. The ANOVA rows print F(2,24) = 10.21 with p < 0.05, F(2,24) = 11.95 with p < 0.01, and F(2,24) = 8.85 with p < 0.01. The contrast rows print, for example, "t (10.0) = 2.69" with p < 0.05 for IA to control on solution threads, and "t (24) = 4.88" with p < 0.01 for IA to control on time to first thread. The Results text prints "independent t test with nonequal variances, t (85.0) = 4.61, p < 0.01" for off-task time, and "Pearson Chi-square, χ 2 (1) = 9.28, p < 0.01" and "Pearson Chi-square, χ 2 (1) = 9.29, p < 0.01" for the two comment categories.

The Table 2 footnote states that "The solution thread contrast tests assumed nonequal variances." The Results text states that "ANOVA comparison of the mean values and group contrasts showed" the group differences. The Methods state the interview group sizes of 10, 10 and 7 students.

## Deterministic Forensic Verification

Thirteen nhst checks were run. Each recomputes a two-sided p-value from the printed statistic and its printed degrees of freedom, using the exact distribution, and compares it with the printed bound. All thirteen reproduce.

For the three ANOVA rows, the recomputed p-values are 0.0006 for F(2,24) = 10.21, 0.0003 for F(2,24) = 11.95, and 0.0013 for F(2,24) = 8.85. The degrees of freedom of 24 for the error term equal N - k with N = 27 and k = 3. The check for the first row also records the stated total of 27, which is the sum of the 10, 10 and 7 interview students in the Methods. The ANOVA therefore has the error degrees of freedom the interview sample implies.

For the contrast rows, the recomputed two-sided p-values are 0.0227 for t = 2.69 with df 10.0, 0.00006 for t = 4.88 with df 24, 0.0004 for t = 4.13 with df 24, 0.0149 for t = 2.96 with df 9.6, 0.0224 for t = 2.44 with df 24, 0.0157 for t = 2.60 with df 24, and 0.0134 for t = 2.67 with df 24. Each is below its printed bound. The printed degrees of freedom show a pattern. The three solution-thread contrasts carry fractional Welch-type degrees of freedom (10.0, 9.6 and 15.0), which fits the footnote stating that the solution-thread contrasts assumed unequal variances. The time-based contrasts carry integer pooled degrees of freedom of 24. This pattern is consistent with the stated method.

For the off-task t-test, the recomputed two-sided p-value for t = 4.61 with df 85.0 is 0.00001. For the two chi-square tests with one degree of freedom, the recomputed p-values are 0.0023 for 9.28 and 0.0023 for 9.29. Both are below the printed bound of 0.01.

Several values were derived by this audit but were not entered as checks because they rest on an assumption the paper does not state. For the quality scores, the text reports 2.7 +/- 0.3, 2.5 +/- 0.4 and 2.3 +/- 0.3 with group sizes 10, 10 and 7. If the dispersion values are standard deviations, the derived one-way F is 2.87 with df (2, 24) and p = 0.076, which agrees with the statement of no significant difference. If they are standard errors, the derived F is 0.30 and p = 0.74, which also agrees. The statement holds under either reading.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual that matters for a mismatch is a p-value that crosses the printed bound under a different degrees-of-freedom choice. The audit computed each p-value at the printed degrees of freedom only, and it did not recompute any row under an alternative df. The largest derived p-values among the ten Table 2 rows are 0.0227 (t = 2.69, df 10.0) and 0.0224 (t = 2.44, df 24), both below 0.05. No sensitivity threshold is asserted for either row.

For the off-task test, the printed degrees of freedom of 85.0 cannot be checked against a group size, because the text does not state the unit of analysis. Six sessions were monitored, and the text gives group means with a plus-or-minus value whose type is not defined. Under the reading that the plus-or-minus values are standard errors, the derived statistic is 2.3 divided by the square root of 0.5 squared plus 0.1 squared, or 4.51. Accounting for the rounding of the means and dispersions, the derived range is 3.86 to 5.30, which contains the printed 4.61. This derivation is reported only as a consistency range and is not counted.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that a printed bound is looser than the statistic supports. For each row the recomputed p-value was compared with the printed bound, and the bound holds for all thirteen rows. The second is a different test variant. The printed Welch and pooled degrees of freedom both appear in the record, so each check used the printed df rather than a substitute.

The third alternative explanation concerns the group sizes. A one-way ANOVA with df (2, 24) requires 27 observations if k = 3. The Methods report 10, 10 and 7 interviewees, which sum to 27, so the error degrees of freedom match the stated interview sample. The paper does not state the number of observations for the off-task measure or for the chi-square tables, so those values could not be reconstructed.

Two categories of discrepancy were seen but not counted. The first is that the off-task times are printed as 2.0 +/- 0.1 and 4.3 +/- 0.5 minutes without a definition of the plus-or-minus statistic, and the group of observations behind t(85.0) is not stated. The second is that the chi-square statistics are printed without the 2 by 2 cell counts, so the tests cannot be reproduced from the table. Neither point changes the significance decision for any printed test.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on thirteen nhst checks. The checks confirm that each printed p-value is consistent with its printed test statistic and degrees of freedom. They do not test the randomization, the coding of the think-aloud transcripts, the inter-rater reliability of the comment coding, or the validity of the rubric. The raw interview transcripts, the exam data, and the chi-square cell counts were not available, and the audit did not attempt to obtain them. The off-task and quality-score dispersion values were treated as unstated and used only in derived consistency ranges. The figures were not read for numeric values. The verdict applies to the printed numbers in this PMC record.
