# Audit Report: Comparison of the Effects of Coaching and Receipt of App Recommendations on Depression, Anxiety, and Engagement in the IntelliCare Platform

- Work ID: `clin-pmc6737883`
- Track: `clin`
- DOI: `10.2196/13609`
- PMCID: `PMC6737883`
- Journal: Journal of Medical Internet Research (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6737883` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6737883&retmode=xml` (SHA-256: `efe7e1f6a6257c75f5b6097beba0c26c1ba246f72ba401a95a2ed84ed312dd88`)

The study is a 2x2 factorial randomized controlled trial of 301 adults with depression or anxiety, randomized to one of four arms (coached or self-guided, with or without weekly app recommendations) over 8 weeks with 6 months of follow-up. The audit used the cached JATS XML full text, its three tables and the abstract. Table 1 gives baseline characteristics as counts with percentages for the four arms, with group sizes 74, 75, 76 and 76 in the column headers. Precheck found no supplementary files for this paper, and the NCT02801877 registry record was cached but not used for any numeric check, since no registry count is compared with a printed percentage.

## Audited Claims & Verbatim Quotes

Table 1 header: "Coached or recommendations (N=74)", "Self-guided or recommendations (N=75)", "Recommendations or coached (N=76)" and "No recommendations or self-guided (N=76)". The four group sizes sum to 301, which the abstract gives as the number randomized.

The results text and the abstract both print: "253 (84.0%, 253/301) participants continued using the IntelliCare apps" and "253 participants (84.0%, 253/301) continuing to use the apps".

The follow-up statement in the discussion reads: "lost to follow-up rates across the treatment cells likely did not impact the findings, as it was very small (9% in arm with the highest rate and 3% overall), and secondary analyses imputing missing values showed no difference in outcomes."

## Deterministic Forensic Verification

The Table 1 rows were run through the `contingency` kernel in percentage mode, one printed row per check. There are 19 count rows in Table 1 (gender, race, ethnicity, insurance, marital status, education and antidepressant status). Together they hold 76 printed count-and-percentage cells. Each cell was tested as the count over its column's group size, rounded to its printed decimals. 32 of the 76 cells fail under half-up rounding. One row, the education "Missing" row, reproduces in all four cells and was not sealed as a check. The results-text and abstract figure 253 (84.0%, 253/301) was run as a separate check, and it fails.

The failing rows are:

- Female: 57 (77) of 74: exact 77.03, half-up 77, fits; 54 (72) of 75: exact 72.00, half-up 72, fits; 62 (81) of 76: exact 81.58, half-up 82, fails; 55 (72) of 76: exact 72.37, half-up 72, fits
- Male: 15 (20) of 74: exact 20.27, half-up 20, fits; 21 (28) of 75: exact 28.00, half-up 28, fits; 14 (18) of 76: exact 18.42, half-up 18, fits; 21 (27) of 76: exact 27.63, half-up 28, fails
- Other: 2 (2) of 74: exact 2.70, half-up 3, fails; 0 (0) of 75: exact 0.00, half-up 0, fits; 0 (0) of 76: exact 0.00, half-up 0, fits; 0 (0) of 76: exact 0.00, half-up 0, fits
- White: 57 (77) of 74: exact 77.03, half-up 77, fits; 63 (84) of 75: exact 84.00, half-up 84, fits; 57 (75) of 76: exact 75.00, half-up 75, fits; 60 (78) of 76: exact 78.95, half-up 79, fails
- Black: 10 (13) of 74: exact 13.51, half-up 14, fails; 5 (6) of 75: exact 6.67, half-up 7, fails; 8 (10) of 76: exact 10.53, half-up 11, fails; 6 (7) of 76: exact 7.89, half-up 8, fails
- Asian: 3 (4) of 74: exact 4.05, half-up 4, fits; 0 (0) of 75: exact 0.00, half-up 0, fits; 5 (6) of 76: exact 6.58, half-up 7, fails; 2 (2) of 76: exact 2.63, half-up 3, fails
- Other: 4 (5) of 74: exact 5.41, half-up 5, fits; 7 (9) of 75: exact 9.33, half-up 9, fits; 6 (7) of 76: exact 7.89, half-up 8, fails; 8 (10) of 76: exact 10.53, half-up 11, fails
- Non-Hispanic: 62 (83) of 74: exact 83.78, half-up 84, fails; 67 (89) of 75: exact 89.33, half-up 89, fits; 68 (89) of 76: exact 89.47, half-up 89, fits; 71 (93) of 76: exact 93.42, half-up 93, fits
- Hispanic: 10 (13) of 74: exact 13.51, half-up 14, fails; 8 (10) of 75: exact 10.67, half-up 11, fails; 7 (9) of 76: exact 9.21, half-up 9, fits; 5 (6) of 76: exact 6.58, half-up 7, fails
- Missing: 2 (2) of 74: exact 2.70, half-up 3, fails; 0 (0) of 75: exact 0.00, half-up 0, fits; 1 (1) of 76: exact 1.32, half-up 1, fits; 0 (0) of 76: exact 0.00, half-up 0, fits
- Insurance=yes, n (%): 69 (93) of 74: exact 93.24, half-up 93, fits; 62 (82) of 75: exact 82.67, half-up 83, fails; 73 (96) of 76: exact 96.05, half-up 96, fits; 70 (92) of 76: exact 92.11, half-up 92, fits
- Married/partnered: 36 (48) of 74: exact 48.65, half-up 49, fails; 36 (48) of 75: exact 48.00, half-up 48, fits; 36 (47) of 76: exact 47.37, half-up 47, fits; 43 (56) of 76: exact 56.58, half-up 57, fails
- Single: 30 (40) of 74: exact 40.54, half-up 41, fails; 29 (38) of 75: exact 38.67, half-up 39, fails; 31 (40) of 76: exact 40.79, half-up 41, fails; 26 (34) of 76: exact 34.21, half-up 34, fits
- Separated/divorced/widowed: 8 (10) of 74: exact 10.81, half-up 11, fails; 10 (13) of 75: exact 13.33, half-up 13, fits; 9 (11) of 76: exact 11.84, half-up 12, fails; 7 (9) of 76: exact 9.21, half-up 9, fits
- High school or less: 4 (5) of 74: exact 5.41, half-up 5, fits; 4 (5.3) of 75: exact 5.33, half-up 5.3, fits; 4 (5) of 76: exact 5.26, half-up 5, fits; 3 (3) of 76: exact 3.95, half-up 4, fails
- Some college: 16 (21) of 74: exact 21.62, half-up 22, fails; 18 (24) of 75: exact 24.00, half-up 24, fits; 11 (14) of 76: exact 14.47, half-up 14, fits; 15 (19) of 76: exact 19.74, half-up 20, fails
- College degree: 53 (71) of 74: exact 71.62, half-up 72, fails; 53 (70) of 75: exact 70.67, half-up 71, fails; 61 (80) of 76: exact 80.26, half-up 80, fits; 58 (76) of 76: exact 76.32, half-up 76, fits
- Antidepressant status=yes, n (%): 35 (47) of 74: exact 47.30, half-up 47, fits; 31 (41) of 75: exact 41.33, half-up 41, fits; 37 (48) of 76: exact 48.68, half-up 49, fails; 37 (48) of 76: exact 48.68, half-up 49, fails

Every block of Table 1 sums to its column group size: for example the gender block in the first column is 57 + 15 + 2 = 74, and the race, ethnicity, marital status and education blocks in each column also sum to 74, 75, 76 or 76. The group sizes 74, 75, 76 and 76 also sum to 301, the abstract's randomized total. The denominators are therefore the printed group sizes.

In total 19 checks were sealed: 0 as REPRODUCED_CLEAN and 19 as findings, each a CONTINGENCY_MARGIN_IMPOSSIBILITY at tier 3. No row was sealed as clean, because each of the 18 rows that was sealed contains at least one failing cell, and the one row that passes in every cell was left unsealed. Table 2 (medians and interquartile ranges) and Table 3 (means and SDs) give no per-arm n, so they cannot be recomputed from the printed values and were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 76 Table 1 cells are consistent with truncation: each printed percentage equals the exact value rounded down to the printed decimals (for example 62/76 = 81.58 printed as 81, and 2/74 = 2.70 printed as 2). Under half-up rounding, 32 of the 76 cells do not reproduce. The same pattern holds for the text figure: 253/301 = 84.053 is printed as 84.0, the value truncation gives. The paper does not state a rounding rule. For each failing cell the counterfactual is the truncated value, and the half-up alternatives are whole denominators that are not printed group sizes. None of them is a block total, because every block sums to its printed group size.

The effect on the trial's conclusions is limited. The failing values are descriptive percentages in a baseline table and one engagement percentage. Each printed value lies less than one printed unit below its exact value: for the integer-printed rows, the half-up value is one point above the printed value in the failing cells, and for the decimal-printed cells the half-up value is 0.1 above. No count is changed.

## Falsification Checks & Alternative Explanations

Alternative explanation one: a different group size. Each column's block totals equal the printed N, so a smaller denominator is not needed to close any block. Alternative explanation two: missing data. The Table 1 blocks include explicit "Missing" rows that are already counted inside N, and the follow-up statement concerns post-baseline outcome data, so it does not reduce the baseline denominators. Alternative explanation three: a different rounding method. Truncation reproduces all 76 cells and the text figure, while half-up rounding reproduces 44. Because truncation is the only single rule that fits every cell, the pattern is consistent with one reporting convention rather than with scattered typographical errors, but the paper does not say so, and the findings are recorded as sealed with that caveat.

One Table 1 row, the education "Missing" row (1 (1), 0 (0), 0 (0.0), 0 (0.0)), reproduces in every cell under both rules and is not a finding.

## Limitations & Scope of Verdict

The verdict covers only the printed Table 1 percentages and the one text and abstract figure (253 of 301). Table 2 and Table 3 contain medians, interquartile ranges, means and standard deviations without per-arm counts, so they were not recomputed. The trial's inferential statistics (P values and effect estimates in the text) cannot be recomputed from the printed values in this bundle. The supplement was not available. The findings are scoped to rounding of printed percentages and do not assess the trial's outcomes or the analysis methods.
