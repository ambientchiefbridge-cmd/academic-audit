# Audit Report: Safety, pharmacokinetics, and immunological activities of multiple intravenous or subcutaneous doses of an anti-HIV monoclonal antibody, VRC01, administered to HIV-uninfected adults: Results of a phase 1 randomized trial.

- Work ID: `clin-pmc5685476`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002435`
- PMCID: `PMC5685476`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

This audit covers a 2017 phase 1 randomized trial of the broadly neutralizing antibody VRC01 given intravenously or subcutaneously to HIV-uninfected adults. The modified intent-to-treat (MITT) cohort contains 88 participants, which matches the total column of Table 1. The article contains three tables and six figures. The three tables were audited. The figures are image-based and no value was read from them.

The canonical source is the PMC JATS XML record, retrieved from the NCBI E-utilities endpoint (source `pmc_pmc5685476`, SHA-256 `93c25c5959dec1d2548c975f1ee7e52b83ac5593d36b18fe2f4a87fe91576556`). The three registrations named in the article were retrieved as ClinicalTrials.gov JSON records and recorded as source anchors: `ctgov_nct02165267`, `ctgov_nct02568215`, and `ctgov_nct02716675`. No registry comparison was run, so these records are anchors only.

## Audited Claims & Verbatim Quotes

The following printed passages were located with the quote tool and are the basis of the checks.

- Table 1 sex row, from the MITT cohort table: "Male 11 (55%) 9 (45%)". The same row continues with "6 (50%) 6 (50%) 10 (50%) 2 (50%) 44 (50%)".
- Table 1 race row, from the same table: "White–non-Hispanic 12 (60%)".
- Table 2 caption and peak row: "Shown are geometric mean, 95% CI around the mean" and "796 (615, 1,030)" for group T1.
- Methods: "Geometric means and associated 95% confidence intervals of VRC01 levels were based on a t distribution."
- Table 3 caption: "Shown are the percent of clade B ( n = 56) and clade C ( n = 200) HIV-1 Env-pseudotyped viruses neutralized at IC 50 /IC 80".

The audited claims are the printed Table 1 counts and percentages, the printed Table 2 geometric means with 95% intervals, and the printed Table 3 percent breadth values with their stated denominators.

## Deterministic Forensic Verification

Rows run: 13. Rows sealed: 13. Verdict on every sealed row: REPRODUCED_CLEAN.

Checks sealed:

- Table 1 sex, `contingency`: a 2 by 6 table of male and female counts. Column totals 20, 20, 12, 12, 20, and 4 reconcile to the printed group sizes, row totals 44 and 44 reconcile to the total column of 88, and all 14 printed group and total percentages reproduce as integers.
- Table 1 race and ethnicity, `contingency`: a 4 by 6 table. Row totals 46, 22, 10, and 10 sum to 88, and all 28 printed percentages reproduce as integers. The sex check and the race check are both conservation reconciliations of Table 1. Both pass, so no sibling-variable failure exists in that table.
- Table 2, `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode, applied to the printed geometric means with `ratio_kind` set to geometric mean. Five peak rows (T1, T2, T4, T5, T3), five week 24 trough rows (T1, T2, T4, T5, T3), and the week 32 row for T2 were run. All 11 are REPRODUCED_CLEAN. The kernel was applied to a geometric mean because the arithmetic is the same log-scale symmetry test; the kernel's label refers to ratios.

Rows not run: the Table 2 week 32 rows for T1, T5, and T3 have a lower bound printed as "<1.1", which is not a numeric endpoint, so they were not run. The T4 week 32 value is printed as "<1.1 (NA)" with no interval, and the placebo row (P3) has no numeric interval either.

Rows that sit near a threshold but reproduce:

- Table 1, Day 140 total: 35 of 44 is 79.55 percent, printed as 80. It reproduces, but the exact value lies close to the 79.5 boundary.
- Table 2, T4 week 24 trough, printed 6 (5, 9): the log-scale asymmetry statistic is 0.74, the largest asymmetry among the 11 rows. The kernel does not flag it.
- Table 2, T4 peak, printed 420 (356, 494): the geometric mean implied by the rounded endpoints ranges from 418.86 to 419.87, and the printed-value rounding interval is 419.5 to 420.5. The two overlap on 419.5 to 419.87, so the row is consistent with rounding.

Table 1 SPA frequencies (Day 0 to Day 154) were recomputed by hand, not sealed. Each printed percentage reproduces as an integer from its count and denominator, for example 40 of 44 at Day 28 gives 91 percent and 76 of 88 at Day 56 gives 86 percent. The Table 1 SPA values were not entered as kernel rows.

Discrepancies seen but not counted:

- Table 3, clade B (n = 56), IC 50 column. Three cells print 94 (High dose midpoint, High dose trough, and Low dose midpoint). With n = 56, the feasible counts are 52 (92.86 percent) and 53 (94.64 percent). A printed 94 needs a value in the interval 93.5 to 94.5, so 53 of 56 misses the upper edge by 0.14 percentage points. That is below the 0.2 point threshold, so it is not counted. The clade B cells printed 93 reproduce with 52 of 56 under round-half-up. A truncation convention would make 53 of 56 print as 94, but it would make the printed 93 cells impossible, so no single convention reproduces every clade B cell. The same column also contains an identical four-value tuple on two rows: the High dose trough row and the Low dose midpoint row both print 94, 93, 80, and 73. The two rows differ in their labels and dose values, so the tuple is recorded and not counted.
- Table 3, clade C (n = 200): all printed percentages reproduce exactly, for example 168 of 200 gives 84 percent.

Rows that miss or sit near a threshold across all sealed checks: none missed. The near-threshold rows are listed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The check tests whether a printed geometric mean sits at the log-scale midpoint of its printed 95 percent interval. For a symmetric log-scale interval, the geometric mean equals the square root of the product of the two endpoints. The rounded endpoints therefore define a range for that midpoint. The printed mean is consistent when its own rounding interval overlaps that range.

Derived values, computed for this audit:

- T4 peak: endpoints 356 and 494 give a derived midpoint of 418.86 to 419.87. The printed 420 has the rounding interval 419.5 to 420.5. The overlap is non-empty.
- T4 week 24: endpoints 5 and 9 give 6.19 to 7.23 against a printed 6 with rounding interval 5.5 to 6.5. The overlap is 6.19 to 6.5.
- T2 week 32: endpoints 1.5 and 3.9 give 2.363 to 2.474 against a printed 2.4 with rounding interval 2.35 to 2.45. The overlap is non-empty.

The kernel flags a row only when the printed value and the derived value differ by more than 2 times the half unit of the printed precision. For integer printed percentages that threshold is 1.0 percentage point. The Table 3 clade B value of 94 differs from the nearest feasible 94.64 by 0.64 points, so it would not be flagged under that threshold either. No counterfactual summary is sealed because no finding was sealed.

## Falsification Checks & Alternative Explanations

The methods statement that the geometric means and intervals were based on a t distribution supports the log-scale symmetry test used for Table 2. The modified intent-to-treat definition in the methods supports the Table 1 denominators, which sum to 88 and match the stated MITT cohort. Both methods quotes were carried in each sealed check.

Alternative explanations for the Table 3 clade B cell:

- A truncation convention. Truncation of 53 of 56 gives 94, but it does not reproduce the printed 93 cells in the same column, so it is not a single explanation for the table.
- A different denominator. The table footnote states n = 56, and no alternative denominator is disclosed. Without one, no alternative count can be assigned to the cell.
- An undisclosed exclusion. No exclusion is stated for clade B in the table or the caption, so none was applied.

The contingency checks were run without a reported chi-square or Fisher p-value because the tables print counts and percentages only. No p-value decision check was run on Table 1 or Table 2.

## Limitations & Scope of Verdict

The audit covers the three tables in the JATS XML record and the methods sentences quoted above. The six figures were not read, and no value was taken from an image. The ten supplementary tables listed by the precheck were not retrieved, so the supplements are outside the scope of this verdict. The three ClinicalTrials.gov records were retrieved but not compared with the article, so no registry check was run.

Table 2 rows whose lower bound is printed as "<1.1" were not run, and the placebo row was not run. The verdict REPRODUCED_CLEAN means that the 13 sealed checks reproduced within rounding tolerance. It does not evaluate the trial's safety or efficacy conclusions, the statistical model used by the authors, or the individual-level data. The Table 3 cell described above is reported as a discrepancy that was not counted, and the verdict does not depend on it.
