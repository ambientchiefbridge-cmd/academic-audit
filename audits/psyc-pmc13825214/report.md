# Audit Report: Daily anxiety and depressive symptoms are associated with greater same-day cannabis-alcohol co-use than single-substance use among Black sexual and gender minority people.

- Work ID: `psyc-pmc13825214`
- Track: `psych-behavior`
- DOI: `10.1016/j.drugpo.2026.105273`
- PMCID: `PMC13825214`
- Journal: The International journal on drug policy

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13825214 (`pmc_pmc13825214`, SHA-256 `eafd42e508fb345150ee7b1c26ae52ddbfb90b4efe7b3e9dbcb2f8471f537916`). The study is a 14-day ecological momentary assessment (EMA) in the N2P2 cohort of Black sexual and gender minority people in Chicago. The analysed sample is 521 participants and 5729 participant-days, with random-intercept multinomial logistic models adjusted for age and gender identity. Precheck found four tables, no supplement, no retracted references and no figures recorded. The JATS metadata carries no received, accepted or published dates. No figure image was read, so no value in this report comes from a figure.

## Audited Claims & Verbatim Quotes

The abstract and Results report adjusted relative risk ratios (aRR) for same-day co-use against no use on mild and moderate symptom days, and for co-use against single-substance use on moderate symptom days. These correspond to Table 3 (mild co-use 1.48, 95% CI 1.18 to 1.86; moderate co-use 1.88, 95% CI 1.41 to 2.50) and Table 4 (adjusted moderate 1.63, 95% CI 1.25 to 2.11). The Methods state that random-intercept multinomial logistic models were fitted. They do not state how confidence intervals were computed. The Methods do not name an asymmetric interval method. All ratio values in this report are printed values taken from the JATS tables.

## Deterministic Forensic Verification

Rows run: 42. Rows sealed: 41. Rows released: 0. Rows failed: 0. One kernel-passing interval cell was withheld from the sealed set on review (see below).

1. Four contingency checks. (a) Table 1 day-level cannabis and alcohol categories: the printed counts 2000, 360, 2090 and 1133 reproduce the printed percentages 34.9, 6.3, 36.5 and 19.8 against the printed total of 5729 days. (b) Table 2 anxiety block: all eight printed percentages reproduce using the two-term column sums 1995, 359, 2077 and 1102. (c) Table 2 depression block: all eight reproduce using the two-term column sums 1993, 358, 2075 and 1100. (d) Table 1 anxiety row: 90.3 and 9.7 reproduce using the sum 5675. Result: all four REPRODUCED_CLEAN.
2. Thirty-seven sealed table_ratio_and_subgroup checks on log-scale confidence interval midpoints (38 run): 29 cells of Table 3 (unadjusted and adjusted, anxiety, depression, and the three symptom levels; 28 sealed) and 9 cells of Table 4. The adjusted anxiety cell of Table 4 repeats the unadjusted printed tuple, so it was sealed once. Each check tests whether the printed ratio sits at the geometric midpoint of its printed interval within half a unit of the printed decimal. No p-values are printed, so these checks test interval geometry only and do not test the models. Result: all 38 pass the kernel; 37 are sealed as REPRODUCED_CLEAN.

Hand-recomputed rows, not sealed. Table 2 anxiety-or-depression block: 15 of 16 printed percentages reproduce. Each column denominator there is a four-term sum, which the kernel binder does not accept, so this block is reported from hand arithmetic. Table 1 anxiety-or-depression row (sum 5676): the four printed percentages reproduce, also by hand. In every Table 2 block the printed column headers (2000, 360, 2090, 1133) differ from the column sums used here.

Near the threshold. The adjusted cannabis-only mild cell, printed 1.26 (1.08, 1.56), has a geometric midpoint of 1.298, so it sits 0.04 below its midpoint. The kernel's asymmetry statistic for this cell is 0.317, under its 0.35 trigger, and the containment gap is 0.038 against a tolerance of 0.038. The kernel passes it, but its midpoint gap is several times the two-decimal rounding band and its unadjusted sibling, 1.30 (1.12, 1.50), is centred, so on review it was withheld from the sealed checks. A transcription slip in one bound (for example 1.46 printed as 1.56, whose midpoint with 1.08 is 1.256) is a plausible benign reading, so the cell is not treated as a finding either. The Results text reports this cell as 1.3, which matches both the printed value and the midpoint at one decimal.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the adjusted cannabis-only mild cell, the interval bounds 1.08 and 1.56 imply a geometric midpoint of 1.298. Rounded to two decimals this is 1.30, the value that would reproduce the interval as printed. The printed 1.26 would need the interval to be centred near 1.26, which would require one bound to differ by about 0.04 from the printed value. This is a derived bound, not a read-off.

For the Table 3 and Table 4 cells that were sealed, every printed ratio lies within about 0.015 of its geometric midpoint; the 0.04 gap of the withheld cell above is the largest among the cells run.

Derived denominators imply undisclosed missing days. Table 2 column sums are 1995, 359, 2077 and 1102 for anxiety (printed headers 2000, 360, 2090, 1133), and 1993, 358, 2075 and 1100 for depression. Table 1 day-level categories (2000, 360, 2090, 1133) sum to 5583 of 5729 days, leaving 146 days unassigned. Table 1 anxiety and anxiety-or-depression rows sum to 5675 and 5676. None of these differences is explained in the paper. Sensitivity to these denominators is reported, not counted.

## Falsification Checks & Alternative Explanations

Benign alternatives. The midpoint checks assume symmetric log-scale intervals, the usual Wald form. If the intervals came from a bootstrap or profile-likelihood method, the midpoint test would not apply. The Methods do not say which method was used, so the cannabis-only mild cell is listed as a discrepancy that the kernel tolerance does not flag. The undisclosed-missing explanation covers the Table 2 and Table 1 denominator differences, because the printed percentages reproduce only under the derived sums.

Discrepancies found and not counted (single-cell or text-level, below threshold, or explained by undisclosed exclusions):

- Table 1 depression normal row prints 91.8 percent. The count 5145 over the row total 5667 gives 90.8 percent, and the sibling cell (522, 9.2 percent) implies the same. The row label reads "Anxiety (3 or more)" for the depression block.
- Table 1 other-drug row prints 2.6 percent. The count 146 over 5729 gives 2.5 percent, a miss of 0.05 point.
- Table 2 co-use mild cell prints 14.3 percent. The count 157 over 1102 gives 14.25 before rounding, which rounds to 14.2. The miss is 0.05 point.
- Table 3 adjusted severe alcohol-only cell is malformed in the source ("1.47, 0.60, 3.62)"). No interval could be read with certainty, so this cell was not sealed.
- Table 4 anxiety row prints the same tuple, 1.34 (1.04, 1.73), in both the unadjusted and adjusted columns. The test values are not duplicated across different rows, so this is not a duplicated-row finding.
- Results text gives heroin use as 0.5 percent of days; Table 1 prints 17 of 5729 days, or 0.3 percent.
- Discussion gives about 25 percent of co-use days and about 20 percent of cannabis-only days with elevated symptoms. Table 2 gives 25.8 percent and 20.8 percent (derived); Results gives 26 and 21 percent.

Alternative explanations for the associations are outside this audit's scope. The paper states that the design is cross-sectional and that causality is not inferred. The verdict here concerns arithmetic consistency only.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the 41 sealed checks. It covers internal arithmetic of the printed Tables 1 to 4 and the ratio values in the abstract and Results. It does not assess the sampling frame, the EMA measures, the PHQ-4 scoring, the choice of random-intercept specification, or the causal reading. No raw EMA data or supplement were available. The 37 sealed interval checks test geometry only. Four count-based checks are sealed; the remaining anxiety-or-depression block and row were recomputed by hand and are not part of the sealed verdict. Every number in this report is either printed in the source or derived from printed values by the arithmetic stated above.
