# Audit Report: A National Snapshot of Introductory Chemistry Instructors and Their Instructional Practices

- Work ID: `educ-pmc11008091`
- Track: `education-policy`
- DOI: `10.1021/acs.jchemed.4c00040`
- PMCID: `PMC11008091`
- Journal: Journal of chemical education

## Target Work & Canonical Source Anchors

- `pmc_pmc11008091` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11008091&retmode=xml` (SHA-256: `03b827d3eed97e8c6ecfc50fe531e47d0d007e2499011b6d0bda1bea80bb3a68`)

The paper reports a national survey of introductory chemistry instructors fielded in spring 2019 (survey data from 18,337 identified postsecondary instructors, per the paper). The analytic sample is 1,232 instructors who taught in-person introductory chemistry in 2017-18 or 2018-19. The paper breaks results out by four institution types (A.A., B.A./B.S., M.A./M.S., Ph.D.) and by tenure status within each type. The main-text material used here is Tables 1 to 8 and the statistics quoted in the Results text. Every value below is printed in the paper, derived by this audit from printed values, or recomputed by this audit from printed statistics; the basis of each is stated where it is used. No value was read off a figure image; the six figures were not used. The supplementary Tables S1 to S20 are cited by the paper but were not examined, so no check relies on them.

## Audited Claims & Verbatim Quotes

The audited claims are the one-way ANOVA F statistics with printed p values (Tables 6 to 8 and the Results text), the chi-square statistic for tenure status by institution type (Results text, Table 5), and the Table 5 tenure-by-institution percentages with their printed n values. The verbatim passages in proof.json come from `desk.py quote`. The statistic fragments themselves are:

- F (3, 925) = 14.62, p < 0.001 (Table 6, teaching-focused courses before appointment)
- F (3, 1016) = 4.466, p = 0.004 (Table 6, professional development types after appointment)
- F (3, 207) = 11.331, p < 0.001 (Table 8, A.A. institutions)
- F (2, 201) = 8.689, p < 0.001 (Table 7, Ph.D. institutions)
- F (2, 213) = 5.91, p = 0.003 (Table 8, Ph.D. institutions)
- chi-square (9, 1023) = 189.741, p < 0.001, V = 0.249 (Results, tenure status by institution type)
- Table 5 percentages (tenured 44.0, 65.0, 42.2, 48.3; on tenure track 13.3, 19.8, 25.2, 10.9; not on a tenure track 20.7, 12.4, 32.0, 39.6; no tenure system 22.0, 2.8, 0.7, 1.3) with column n 323, 323, 147, 230

Not audited: the Tukey-HSD p values and Cohen's d values (no group standard deviations or group sizes are printed), the RBIS chi-square tests (no cell counts are printed), and the Table 4 rank percentages beyond whole-count feasibility.

## Deterministic Forensic Verification

Precheck flagged three of nine scanned F/p statements with the nhst kernel (MINOR_NHST_DRIFT). Each of the three is analysed below. Five checks are sealed in proof.json, all nhst checks on printed F statistics. The Table 5 chi-square is reproduced from derived counts but is not sealed, because the derived counts are not printed in the paper and cannot be bound to a source token. Rows run: nine F or chi-square statements and five percentage tables (Tables 1 to 5). Rows sealed: five.

Printed values: the F statistics, df, p values, eta-squared values, the chi-square of 189.741 with df 9 and n 1023, and the percentages and n values in Tables 1 to 5.

Derived values: (a) integer counts for each Table 5 cell, obtained by finding the whole counts k with round(100 k / n, 1) equal to the printed percentage at the printed n. Each Table 5 cell has exactly one feasible count, and each column sums to its printed n. Derived Table 5 counts are: tenured 142, 210, 62, 111; on tenure track 43, 64, 37, 25; not on a tenure track 67, 40, 47, 91; no tenure system 71, 9, 1, 3. Row sums are 525, 169, 245 and 84, which match the Table 4 tenure counts derived from printed 51.3, 16.5, 23.9 and 8.2 percent of n 1023. (For the 23.9 percent cell, 244 and 245 both round to 23.9; 245 is forced by the total.) (b) Recomputed p values from the F distribution with the printed df. (c) Eta-squared from printed F and df as df1 F / (df1 F + df2). (d) Chi-square from the derived Table 5 counts.

Results, by row:

| Row | Printed | Recomputed | Outcome |
|---|---|---|---|
| Table 5 tenure x institution (chi-square) | chi2(9, 1023) = 189.741; V = 0.249 | chi2 = 189.741; V = 0.2486; p = 4.7e-36 | Reproduces from derived counts; not sealed (counts not printed) |
| F(3, 925) = 14.62, Table 6 | p < 0.001; eta2 0.045 | p = 2.6e-9; eta2 = 0.0453 | Reproduces; sealed (chk-1) |
| F(3, 1016) = 4.466, Table 6 | p = 0.004; eta2 0.013 | p = 0.00400; eta2 = 0.0130 | Reproduces; sealed (chk-2) |
| F(3, 207) = 11.331, Table 8 A.A. | p < 0.001; eta2 0.103 | p = 6.5e-7; eta2 = 0.141 | p reproduces; sealed (chk-3); eta2 not counted |
| F(2, 201) = 8.689, Table 7 Ph.D. | p < 0.001; eta2 0.082 | p = 2.4e-4; eta2 = 0.0796 | p reproduces; sealed (chk-4); eta2 not counted |
| F(2, 213) = 5.91, Table 8 Ph.D. | p = 0.003; eta2 0.053 | p = 0.00317; eta2 = 0.0526 | p reproduces at 3 decimals; sealed (chk-5) |
| F(2, 272) = 5.149, Table 7 B.A./B.S. | p = 0.006; eta2 0.036 | p = 0.00638; eta2 = 0.0365 | Rounds to 0.006; not sealed (see below) |
| F(2, 126) = 11.331, text, M.A./M.S. | p = 0.003 | p = 2.98e-5 | Conflicts with Table 7 (F = 5.972); not counted |

Integer-count reconciliations (percentage tables): Table 4 academic rank (n 1079) has an exact integer solution (347, 274, 215, 195, 40, 5, 3) summing to 1079. Table 4 tenure status (n 1023) has an exact solution. Table 1 gender (n 1067) has one exact solution (597 men, 450 women, 1, 1, and 18 who preferred not to answer). Table 2 gender by institution reproduces in every column (177 and 152; 187 and 147; 83 and 64; 151 and 87). Table 3 race by institution reproduces in the A.A., M.A./M.S. and Ph.D. columns, and fails in the B.A./B.S. European cell (see below). Table 5 reproduces in every column, and its row totals equal the Table 4 counts.

Sibling-split review, required before counting the Table 5 conservation: Table 5 has one tenure variable split by four institution types, so no sibling variable exists within that table. The sibling splits in Tables 2 and 3 were also run. Table 2 men subtotals sum to 598, while Table 1 implies 597 (see the falsification section). Table 3 fails in the B.A./B.S. European cell. Both failures are listed below and were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity of the Table 5 counts (derived, not sealed): at n = 323, one respondent moved between cells changes a printed percentage by 100/323 = 0.31 points. The printed rounding half-width is 0.05 points, so a single-count change would break the printed percentage in both cells it touches. The derived counts are therefore the only whole-count set in Table 5 that reproduces every printed percentage at its stated n. Table 5 then gives chi-square 189.741 with df 9, matching the printed value to three decimals. The printed V of 0.249 matches sqrt(189.741 / (1023 x 3)) = 0.2486.

Counterfactual for the text F(2, 126) = 11.331 (M.A./M.S.): a printed p of 0.003 requires F between about 5.92 and 6.29 at df (2, 126). The Table 7 value 5.972 falls in that window and reproduces p = 0.0033. The text value 11.331 gives p = 2.98e-5. The same value, 11.331, is printed for the Table 8 A.A. comparison at df (3, 207).

Counterfactual for the Table 3 B.A./B.S. European cell: a printed 90.1 percent has no whole-count solution at n = 328 (the window is 295.36 to 295.69 counts). The printed non-European 9.1 percent fixes the count at 30, so European is 298 (90.9 percent). With 298, the 2 x 4 table gives chi-square 28.633, which matches the printed value.

Counterfactual for eta-squared: the printed A.A. eta2 of 0.103 at F = 11.331 and df1 = 3 corresponds to df2 of about 294 to 298, not the printed 207. The printed M.A./M.S. eta2 of 0.089 at F = 5.972 corresponds to df2 of about 121.5 to 123.0, not the printed 126. The printed Ph.D. eta2 of 0.082 at F = 8.689 corresponds to df2 of about 193 to 196, not the printed 201.

## Falsification Checks & Alternative Explanations

Rows that miss, or sit near, a threshold. None of these was counted as a finding, and each is listed here as a discrepancy this audit did not count.

1. Text F(2, 126) = 11.331 for M.A./M.S. with printed p = 0.003. Recomputed p is 2.98e-5, so the p does not match. Table 7 prints F = 5.972 for the same comparison, and that value reproduces p = 0.0033. The alternative explanation is a transcription error in the text. The significance decision (p below 0.05) is unchanged.
2. Text eta2 of 0.103 for B.A./B.S. (Table 7 comparison). Table 7 prints 0.036 and the recomputed value is 0.0365. The text value conflicts with the table.
3. Table 3, B.A./B.S. European 90.1 percent. No whole-count solution exists at n = 328. The nearest achievable value is 90.2 percent (296 counts), which is 0.1 point away, inside the 0.2-point bound. The complementary 9.1 percent pins the count at 30 and implies 90.9 percent. A single-cell typographic error is the likely explanation.
4. Table 3 chi-square labelled chi2(1, 1018) = 28.633. The table is 2 x 4, so df = 3. Using the derived counts, chi-square 28.633 reproduces at df 3 (p = 2.7e-6). The printed p < 0.001 holds at either df. The df label appears to be wrong; the decision is unchanged.
5. Eta-squared values not reproducing from printed df. A.A. Table 8 (printed 0.103, recomputed 0.141), M.A./M.S. Table 7 (printed 0.089, recomputed 0.0866), Ph.D. Table 7 (printed 0.082, recomputed 0.0796). The two near-threshold cases differ by about 0.24 points on the percentage scale. The A.A. case differs by 3.8 points. Each mismatch disappears under a denominator (df2) the paper does not print, and the paper states that "sample sizes vary for each statistical test." An undisclosed denominator is therefore a plausible explanation. The A.A. eta2 is the largest gap in this paper and is flagged for the orchestrator's attention.
6. Table 1 race column. Printed percentages sum to 105.0 with n = 1062. Under single selection the feasible whole counts total 1115 to 1116, not 1062, so the column cannot be single-select. The paper does not say whether respondents could select several categories. If multi-select, the sum is possible. The European share (79.1 percent, 840 counts) reproduces on its own.
7. Table 1 versus Table 2 men. Table 1 (n = 1067, 56.0 percent) implies 597 men. Table 2 men subtotals sum to 598 (177 + 187 + 83 + 151). Table 2 women subtotals sum to 450, which matches Table 1. Table 2 also omits the two transgender and genderfluid respondents, but its footnote mentions only respondents who preferred not to answer. One respondent; not counted.
8. Table 3 European total. Derived counts sum to 841 (247 + 298 + 102 + 194), while Table 1 implies 840 (79.1 percent of 1062). One respondent; not counted.
9. Text F(2, 272) = 5.149 with printed p = 0.006. Recomputed p is 0.00638, which rounds to 0.006 at three decimals. This is inside the printed rounding and was not sealed. Precheck's MINOR_NHST_DRIFT flag is therefore treated as a rounding artefact.

Alternative explanations considered for the Table 5 derived counts: a different count set would have to reproduce all 16 printed Table 5 percentages and the printed chi-square of 189.741; none was found. Tukey-HSD and Cohen's d values are not testable from the printed numbers.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the five sealed checks: five one-way ANOVA F statistics with printed p values. The Table 5 chi-square reproduction is reported as a derived check and is outside the sealed verdict. It does not cover the Tukey-HSD comparisons, Cohen's d, the RBIS chi-square tests (cell counts are not printed), the other descriptive percentages beyond whole-count feasibility, the supplementary tables, or the figures. The derived counts are inferred from one-decimal percentages and are not printed in the paper. The eta-squared, df and text-typo discrepancies above are unresolved from the paper alone. The verdict does not assess the survey instrument, its sampling frame, or self-report bias, all of which the paper discusses in its Limitations section.
