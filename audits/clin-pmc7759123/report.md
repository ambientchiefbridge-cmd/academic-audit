# Audit Report: Safety and immunogenicity of INO-4800 DNA vaccine against SARS-CoV-2

- Work ID: `clin-pmc7759123`
- Track: `clinical-trials`
- DOI: `10.1016/j.eclinm.2020.100689`
- PMCID: `PMC7759123`
- Journal: EClinicalMedicine

## Target Work & Canonical Source Anchors

The target is a preliminary report of an open-label, Phase 1 trial of the INO-4800 DNA vaccine against SARS-CoV-2, delivered intradermally with CELLECTRA electroporation. The paper reports 40 enrolled healthy adults aged 18 to 50 years, randomised to two groups of 20 at 1.0 mg and 2.0 mg, with two doses at Weeks 0 and 4. The source anchor is the PMC JATS full text (`pmc_pmc7759123`). The clinical registrations cited in the text are NCT03721718 and NCT04336410. The registry records were not used in any sealed check. Only the JATS text and the table and figure content inside it were examined. The paper's Table S1 to Table S5 supplement was not examined.

Two checks were run and both were sealed. Each uses one printed ratio and interval pair from the Week 6 live-virus neutralization results, and both are described in the verbatim quote section.

## Audited Claims & Verbatim Quotes

The paper states that the geometric mean fold-rise at Week 6 relative to baseline was "10.8 with a 95% CI of (4.4, 27.0)" in the 1.0 mg group and "11.5 with a 95% CI of (5.3, 24.9)" in the 2.0 mg group. These two values are the printed inputs for `chk-1` and `chk-2`. The methods state that post-hoc paired differences in neutralization responses were analysed "on the natural log-scale". That quote is the methods anchor for both checks.

Table 1 prints the response counts and percentages used in the discrepancy review. Examples are "16/19 (84%)" for the 2.0 mg neutralization responders and "18/19 (95%)" for overall seroconversion. The text reports 55% (22/40) male participants, 82.5% (33/40) white participants, 97.5% (39 of 40) completing both doses, and 15% (3/20) and 10% (2/20) related adverse events. These percentages were recomputed by hand and reproduced. They were not counted as checks.

## Deterministic Forensic Verification

Rows run: 2 (both `log_ratio_ci_midpoint` in the `table_ratio_and_subgroup` kernel). Rows sealed: 2. Both rows return no anomaly.

For `chk-1`, the printed ratio is 10.8 and the printed interval is (4.4, 27.0), with decimals set to 1. The derived log-scale midpoint is 10.9. The distance between the printed value and the derived midpoint is 0.10, which is inside the kernel tolerance of 0.324. The interval and the rounding-bounded midpoint overlap. The result is clean.

For `chk-2`, the printed ratio is 11.5 and the printed interval is (5.3, 24.9). The derived midpoint is 11.49. The distance is 0.01, inside a tolerance of 0.345. The result is clean.

Derived values that were not counted: the paired-t statistic implied by each printed interval is 5.53 (df 17) for the 1.0 mg group and 6.63 (df 18) for the 2.0 mg group. The two-sided p-values implied are 3.6e-5 and 3.2e-6. These are consistent with the printed P less than 0.0001 but they are derived from the interval, not printed, so they are not a check.

Conservation and denominator arithmetic was run on the printed counts. Enrolment is 40 (20 + 20). The text discloses one discontinuation in the 2.0 mg group and one baseline-seropositive exclusion in the 1.0 mg group, giving 38 immunogenicity subjects. Those sums reconcile. Per-subject data are not printed, so no weighted-mean or subgroup conservation was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed fold-rise and interval, through the derived log-scale midpoint, to the rounding-tolerance comparison. No counterfactual value was needed for a clean result. The tolerance rule is the one the kernel applies: a ratio is flagged only when the printed value and the derived midpoint differ by more than the larger of 2.5 half-steps and 3 percent of the ratio. Under that rule, a printed ratio of 10.8 with interval (4.4, 27.0) would have to differ from the derived midpoint by more than 0.324 to be flagged. The observed difference is 0.10.

Figure values were not used. The GMT, median and percentage values used here are printed in the text or in Table 1. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted. Each is listed here, and none was entered into the checks list.

1. Neutralization denominator for the 1.0 mg group. Table 1 and the Figure 3 legend give n = 18, and the printed 14/18 (78%) reproduces with 18. The text says one baseline-seropositive subject was excluded from 20 enrolled, which gives 19. The binding and ELISpot rows in the same group use 19. The neutralization row therefore implies one further undisclosed exclusion. Derived: 14/19 would be 73.7%, which would print as 74%, not 78%. Sibling check across the 1.0 mg group: 17/19 binding and 14/19 ELISpot reproduce at 19. Enrolment conservation 18 + 19 + 2 declared = 39, against 40 enrolled. Because the mismatch disappears under an exclusion the paper does not disclose, it is recorded here and not counted. The enrolment conservation sum was not counted as a check because the sibling split fails.

2. CD8 "any response" median change. The text gives a median change of 0.11 with 95% CI (-0.02, 0.23) and a Wilcoxon P of 0.0181. A confidence interval that contains zero alongside a P below 0.05 is a potential discordance. The CI method is not stated and per-subject data are not printed, so the Wilcoxon statistic cannot be recomputed. Not counted.

3. Dual-producing CD8 share. The Results state "nearly half (41%)" of CD8 cells in the 2.0 mg group were dual IFN-gamma and TNF-alpha producers. The Discussion gives 42.7%, described as "with or without IL-2". The two figures use different definitions. Not counted.

Alternative explanations for the clean results were considered. A fold-rise interval that is not log-t based would not be symmetric on the log scale. The methods quote states the log-scale analysis, which makes the symmetry check applicable. Table 1 GMT intervals were not checked as ratios, because a geometric mean is not a ratio of two groups.

## Limitations & Scope of Verdict

The verdict covers two printed fold-rise intervals and the arithmetic reconciliation of the printed subject counts. It does not cover the Wilcoxon and paired-t p-values for ELISpot, ICS and fold-rise comparisons, because the per-subject data are not printed and the test statistics are not reported. The supplement tables (S1 to S5) were not examined. The 2-check count meets the minimum for REPRODUCED_CLEAN and the verdict is limited to those checks. The uncounted discrepancies in the falsification section remain open for reviewer attention. This is a computational audit of printed values and does not assess the trial's clinical conclusions.
