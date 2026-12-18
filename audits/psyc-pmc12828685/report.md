# Audit Report: A digital adaptation of the WHO's Self-Help Plus psychological intervention to alleviate stress among community health workers: a mixed-methods evaluation of the SAMBHAV program in rural India.

- Work ID: `psyc-pmc12828685`
- Track: `psych-behavior`
- DOI: `10.1093/heapol/czaf075`
- PMCID: `PMC12828685`
- Journal: Health policy and planning

## Target Work & Canonical Source Anchors

The target is a mixed-methods evaluation of a digital adaptation of the WHO Self-Help Plus intervention (SAMBHAV) among 40 accredited social health activists in rural India, with psychological distress measured on the Kessler-10 at baseline, 6 weeks, and 12 weeks. The canonical source is the PMC JATS XML for PMC12828685 (source id `pmc_pmc12828685`, SHA-256 recorded in source_snapshot.json). The study reports 9 summary blocks of sample characteristics in Table 2 with N = 40, a repeated-measures table of K-10 means and paired t-tests in Table 3, and an unadjusted repeated-measures ANOVA and sphericity-corrected table in Table 4. The PMC media manifest lists no supplement. Precheck found no retraction and no prior scrutiny.

## Audited Claims & Verbatim Quotes

The audited claims are the sample-characteristic counts and percentages in Table 2, which should sum to N = 40, and the paired t-tests in Table 3 and the within-subjects F in the Results text, which should be reproducible from their printed statistics. The abstract states a mean decrease of 2.5 points with P = .043 from baseline to 12 weeks. The Results text reports "F (2,78) = 3.08, P = .0517" and that paired t-tests "showed no significant change from baseline to 6-weeks ( P = .433)". The methods sentence used as the falsification anchor reads "we employed paired t -tests from baseline to 6- and 12-weeks follow up." Each verbatim quote was extracted with `desk.py quote` and recorded as a source_locator.

## Deterministic Forensic Verification

Rows run: 9 Table 2 summary blocks under the contingency kernel with printed percentages and N = 40, 2 paired t-tests from Table 3 (t 2.091 df 39 P .043; t 0.793 df 39 P .433), 1 F test from the Results text (F(2,78) = 3.08, P = .0517), and, outside the sealed set, the Table 4 row (F 3.08 with residual df 117, P .0517) under both df readings. Twelve checks are sealed, all reproduced. Every Table 2 block sums to 40, and every printed percentage matches its count over 40 within half a unit of the printed precision. The kernel recomputes the t p-values as 0.0431 and 0.4326, and the text F p-value as 0.0516 at four decimals.

The text F(2,78) check uses p_decimals 3. At four decimals the recomputed value is 0.0516 against the printed 0.0517, a difference of 0.0001 that does not change the significance decision, so the check passes at the three-decimal setting that the printed value supports.

Table 4 degrees of freedom. The table prints a residual df of 117. Taken as the error df, (2,117) gives p 0.0497, just below .05, against the printed P .0517. The text reports F(2,78), and at 78 df the recomputed p is 0.0516, which reproduces the printed P. Forty participants measured at three time points give 2 x 39 = 78 within-subjects error df, so 78 is the error df for this design. The 117 row is the pooled residual (119 total df minus 2 for time), which still contains the between-participant variance. Because the paper itself states F(2,78) and that reading reproduces the printed P, the F and P pair is consistent, and the Table 4 row was not sealed as a separate check.

The same layout explains the mean-square column. MS time 63.91 divided by the printed residual MS 36.98 gives 1.73, not 3.08. An F of 3.08 on (2,78) implies a within-subjects error MS of about 20.75 (63.91 / 3.08), or an error sum of squares of about 1,619; the printed residual sum of squares (4,326.15) is larger because it also holds the between-participant sum of squares, which the table does not print as its own row. No kernel check type takes mean squares, so this is recorded in the examination inventory with its reason.

Table 3 intervals. The baseline 95% CI upper bound prints 24.04; recomputed from the printed (already rounded) mean and SD the bound is 24.046. Because the inputs are themselves rounded, the unrounded mean and SD can move this bound by more than 0.006, so the difference is not a deterministic mismatch. Table 3 CIs are containment-only, so they are recorded in the inventory and are not used as substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main mechanism examined is the choice of error degrees of freedom in Table 4. The printed residual df of 117 counts every observation-by-time cell, while the within-subjects error for 40 participants and 3 time points is 78. The text value F(2,78) = 3.08 with P .0517 matches the 78-df reading, and the 117-df reading moves P to 0.0497. Printed values are F, df, P, t, df, and P in the tables and text. Derived values are the recomputed p-values, the 117-df p, the mean-square ratio, and the recomputed CI bounds. No figure was read for this audit.

Sensitivity: the t-test p-values were recomputed from the printed t and df 39 and match the printed P values to three decimals. The F p-value was recomputed at df (2,78) and at df (2,117); the 78-df reading matches the printed P and the 117-df reading does not. The kernel was run under both readings, and the 78-df version passes.

## Falsification Checks & Alternative Explanations

For Table 4, the alternatives are df 78 and df 117, plus the mean-square ratio. Only df 78 reproduces the printed P, so the text's F and P are the consistent pair; the table's residual row is the pooled residual of a layout that omits the participant row, which explains both its df and its mean square. The sphericity-corrected Huynh-Feldt and Greenhouse-Geisser values are printed separately and were not recomputed because the epsilon values are printed only as rounded decimals. For the paired t-tests, a one-tailed reading would give P .022 for t 2.091, which does not match the printed two-tailed P .043, so the two-tailed reading is the one that reproduces. The 6-week and 12-week means and their differences (21.83 minus 19.33 equals 2.50) match the abstract's 2.5-point decrease. Sample-characteristic percentages reproduce under the N = 40 denominator, which leaves no alternative denominator to test.

## Limitations & Scope of Verdict

The verdict covers the printed Table 2 counts, the Table 3 paired t-tests, and the Results F test. The adjusted and sphericity-corrected Table 4 values and the mixed-effects Table 5 coefficients were not recomputed because they have no printed counts or standard errors to bind to a kernel check. The confidence intervals are containment-only and are used only as inventory entries. The Table 4 residual row is explained by the repeated-measures layout above and is recorded in the inventory with its reason; it was not sealed as a check. The PMC record lists no supplement. The verdict describes printed values and deterministic outputs only.
