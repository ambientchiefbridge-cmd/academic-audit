# Audit Report: Dancing on the inside: A qualitative study on online dance learning with teacher-AI cooperation

- Work ID: `educ-pmc9985079`
- Track: `education-policy`
- DOI: `10.1007/s10639-023-11649-0`
- PMCID: `PMC9985079`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc9985079` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9985079&retmode=xml` (SHA-256: `b1582334f5d9387776d696e778a6c33e2ff643d06706db4d235e43ff011b9ae2`)

The paper describes DancingInside, an online dance learning system that pairs a 2D pose-estimation AI tutor with teacher feedback. The user study ran for 14 days in February 2021 with 11 college students and four teachers. The outcome analysis is qualitative (interview coding), with a small set of printed inferential statistics on the average similarity score across three learning chapters. The source is the JATS full text. The precheck found six tables, six figures and no supplement files in the cache. The audit covers only the printed test statistics and the printed completion-ratio figures. Figures 5 and 6 were not used as a source of numbers.

## Audited Claims & Verbatim Quotes

The audited printed statistics are these. Repeated-measures ANOVA on the 0 to 30 second sequences: F(2, 16) = 4.220, p < .05 (the JATS text spaces the digits, so the verbatim anchor reads "F (2 , 16) = 4 . 220 , p < . 05"). Paired t test on the 30 to 60 second sequences, second to third chapter: t(9) = -2.547, p < .05, with effect size d = 0.805. Post hoc comparisons with Bonferroni correction on the 0 to 30 second sequences: t(10) = -3.718 with adjusted p < .05 (d = 0.695); t(10) = -2.036 with adjusted p = .207 (d = 0.613); t(10) = 0.484 with adjusted p > .999 (d = 0.175). The completion ratios for the 11 students are printed in Table 3 with n = 17 assignments, and the printed average completion ratio is 75.94%.

## Deterministic Forensic Verification

Values are labelled as follows. Printed values are the statistics and percentages as they appear in the source. Derived values are p values, Bonferroni products and ratios I computed. No value was read off a figure image.

Two printed tests were sealed as substantive nhst checks, using the unadjusted two-tailed p value from the reported statistic and its degrees of freedom:

- F(2, 16) = 4.220. Derived p = 0.0337, which is below .05 as printed (p < .05).
- t(9) = -2.547. Derived two-tailed p = 0.0314, which is below .05 as printed (p < .05).

Both reproduce the printed decision. Sealed rows: 2 of 2 printed tests that carry a direct p statement.

The three post hoc tests and the Bonferroni-adjusted p values were computed by me, outside the sealed checks, because the check kernel does not model a multiplicity correction. With a family of three comparisons:

- t(10) = -3.718: raw two-tailed p = 0.0040; Bonferroni-adjusted 0.012, below .05 as printed.
- t(10) = -2.036: raw two-tailed p = 0.0691; adjusted 0.2073, which rounds to .207 as printed. This matches exactly.
- t(10) = 0.484: raw two-tailed p = 0.6388; adjusted value is capped at 1.000, consistent with the printed "> .999".

These three rows reproduce the printed adjusted values, and they are not counted as sealed checks.

Completion ratios. The eleven individual ratios in Table 3 are counts out of 17 assignments: 17, 11, 16, 10, 17, 12, 17, 17, 8, 10 and 7 completed, a total of 142. The derived mean is 142 / (11 x 17) = 187 slots, giving 75.94 percent, which matches the printed average. The chapter averages of 80.00, 75.76 and 69.70 percent cannot be reconciled from the printed data, because the number of assignments per chapter is not stated. A 5, 6, 6 partition gives 140 completions, while a 5, 9, 3 partition gives 142; the source does not say which applies. Not counted.

Interview code frequencies with n = 11 (for example 7 of 11 = 63.6 percent, 3 of 11 = 27.3 percent, 6 of 11 = 54.5 percent) reproduce to one decimal place. These are descriptive counts and were not counted as substantive checks.

Rows that miss or sit near a threshold, each stated in the source's own terms:

- Effect size for t(10) = -3.718, printed d = 0.695. A paired-test effect size d_z = t / sqrt(n) with n = 11 gives 1.121. The same formula reproduces the printed d for t(9) = -2.547 (0.805) and for t(10) = -2.036 (0.614 derived, 0.613 printed). Not counted: the effect-size formula is not stated, and d cannot be recomputed without the standard deviations.
- Effect size for t(10) = 0.484, printed d = 0.175. The same formula gives 0.146. Not counted, for the same reason.
- Degrees of freedom. The repeated-measures F test with error df = 16 implies 9 complete cases (df = (k - 1)(n - 1) with k = 3), while the post hoc paired tests report df = 10, which implies 11 pairs. The source does not state how missing chapter submissions were handled. Both F-test p values, F(2, 16) = 0.0337 and F(2, 20) = 0.0296, fall below .05, so the printed decision does not depend on the df choice. Not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The paper's main claim is that learners' similarity scores rose across chapters. The sealed checks test only whether the printed significance tests recompute from their reported statistics. They do not test the causal reading of the system's effect. The sensitivity of the F-test decision to the degrees of freedom is shown above: p is 0.0337 at df 16 and 0.0296 at df 20, so the printed "p < .05" holds under either df. For the paired t test, a sensitivity check on the adjustment is shown by the Bonferroni figures: the adjusted p for the 0 to 30 second 1 versus 2 comparison (0.012) remains below .05, while the 1 versus 3 comparison (0.207) does not.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the adjusted p values were computed with a different family size or method. The printed 0.207 matches a Bonferroni family of three exactly, so the stated correction reproduces. I did not test other corrections.

Alternative explanation two: the F-test degrees of freedom reflect a different sample than the post hoc tests. This is a plausible reading of the mismatch, since the figure note says participants with no submission for a chapter are not shown. I did not count this as a finding.

Alternative explanation three: the effect sizes use a different standardiser than d_z. For the 0 to 30 second 1 versus 2 comparison this cannot be tested without standard deviations, which are not printed.

Whole-row duplication. I checked the printed test rows for duplicated values and found no cloned tuples.

Not verified. The average similarity scores in the Results, the per-chapter means shown in Figure 6, the usage-log count of 206, and the thematic counts in Table 4 beyond the one-decimal check above.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for two sealed nhst checks: the repeated-measures F test on the 0 to 30 second sequences and the paired t test on the 30 to 60 second sequences from chapter 2 to chapter 3. The verdict is limited to the arithmetic of those two printed p values. It does not verify the qualitative findings, the sample composition, the design of the AI tutor, or the causal interpretation of the learning gains.

The post hoc adjusted values were checked by hand and reproduced, but they are not sealed because the kernel does not model multiplicity correction. The degrees-of-freedom inconsistency and the effect-size inconsistencies are reported as discrepancies, not as findings. The figures were not used as a numeric source, and the supplementary material is absent from the cached source.
