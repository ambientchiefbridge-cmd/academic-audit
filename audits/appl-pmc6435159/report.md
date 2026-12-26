# Audit Report: Autoantibodies are present before the clinical diagnosis of systemic sclerosis.

- Work ID: `appl-pmc6435159`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0214202`
- PMCID: `PMC6435159`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6435159` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6435159&retmode=xml` (SHA-256: `9b0996115729e0f8368c3bcb78352fe3b3bee839dc1f888885b74e5879f3dafe`)

The paper is a retrospective case-control study of serum autoantibodies in systemic sclerosis (SSc). It compares 16 subjects with scleroderma renal crisis (SSc/SRC) with 30 matched subjects without renal crisis (SSc/no SRC). It reports 121 archived serum samples from these 46 people, tested with twelve luciferase immunoprecipitation (LIPS) assays. Table 1 gives clinical and autoantibody characteristics of the cohort. Table 2 gives the construct design and specificity of the five new assays, with specificity measured in 30 blood donors. The audited source is the PMC full-text JATS XML. No supplementary file is listed in the cached source, and none was retrieved. Serum assays were not repeated. The only numbers used are those printed in the tables and text, plus the flow counts printed in the Methods (749, 54, 38 and 16). No value was read from a figure image.

## Audited Claims & Verbatim Quotes

The audit covers the printed percentages in Table 1, the percentages and p values in the Results comparisons of autoantibody positivity between subgroups, and the seropositivity percentages given in the Results and Abstract. Representative verbatim passages are:

- Table 1, Race and Sex rows: "Race Black 63% (10/16) 60% (18/30) White 31% (6/16) 40% (12/30) Sex Female 44% (7/16) 43% (13/30) Male 56% (9/16) 57% (17/30)".
- Table 1, ANA row: "ANA Speckled pattern 46% (5/11)".
- Results, Ro60 comparison: "[50% (5/10) vs. 39% (7/18), p = 0.69]".
- Results, autoantibody count comparison: "[50% (8/16) vs. 20% (6/30), p = 0.04]".

## Deterministic Forensic Verification

Thirteen contingency checks were sealed. Nine reproduce: chk-1, chk-2, chk-4, chk-7, chk-8, chk-9, chk-10, chk-11 and chk-12. Four do not reproduce: chk-3, chk-5, chk-6 and chk-13. Each printed percentage was recomputed as its count over its printed denominator and compared with the printed value at the printed decimals, accepting either half-up or half-even rounding. Each p value was compared with the uncorrected chi-square, Yates-corrected chi-square and two-sided Fisher exact forms, and the form that matches is named in the check's test_method field. The paper does not name its test for these 2x2 comparisons, so the test_method choice records which form was used, not a stated method.

| Check | Printed item | Recomputed value | Result |
| --- | --- | --- | --- |
| chk-1 | Table 1 Sex rows, four percentages | 43.75, 43.33, 56.25, 56.67 (printed 44, 43, 56, 57) | Reproduces |
| chk-2 | Table 1 Race row Black | 62.50 (printed 63, half-up), 60.00 | Reproduces; 62.50 sits on a rounding boundary |
| chk-3 | Table 1 Race row White, SSc/SRC | 37.50 (printed 31); 40.00 | Does not reproduce |
| chk-4 | Table 1 single-column rows, 16 items | All 16 reproduce | Reproduces |
| chk-5 | Table 1 ANA Speckled pattern | 45.45 (printed 46) | Does not reproduce |
| chk-6 | Results p = 0.69, black SSc/SRC vs black SSc/no SRC | Fisher 0.6979; uncorrected 0.5692; Yates 0.8644 | Does not reproduce |
| chk-7 | Results Ro60 by race, 43% (12/28) and 0% (0/18) | 42.86 (printed 43); 0.00 | Reproduces |
| chk-8 | Results p = 0.01, 50% (5/10) vs 6% (1/18) | Fisher 0.0126 | Reproduces |
| chk-9 | Results p = 0.04, 40% (4/10) vs 6% (1/18) | Fisher 0.0410 | Reproduces |
| chk-10 | Results p = 0.04, 50% (8/16) vs 20% (6/30) | Uncorrected 0.0352 | Reproduces; 0.0048 from the rounding edge |
| chk-11 | Results p = 0.01, 50% (8/16) vs 13% (4/30) | Uncorrected 0.0070 | Reproduces |
| chk-12 | Results seropositivity, 75% (12/16) and 40% (12/30) | 75.00 and 40.00 | Reproduces |
| chk-13 | Results p < 0.001, 43% (12/28) vs 0% (0/18) | Fisher 0.00123; uncorrected 0.00124; Yates 0.0039 | Does not reproduce |

All thirteen rows were run and all thirteen were sealed. Printed inputs, derived differences (for example 10 minus 5 for the count of non-elevated cells) and recomputed p values are all identified in the bindings.

The following statements were examined but not sealed, with the reason for each:

- The seropositivity comparison (12/16 against 12/30) reports p = 0.03 and attributes it to a Mann-Whitney test. The asymptotic Mann-Whitney test with continuity correction gives 0.0261, the asymptotic test without correction gives 0.0252, and the exact test gives 0.0535. Fisher gives 0.0324 and uncorrected chi-square gives 0.0236. The variant is not stated, so no single value is the stated one.
- The total antibody response comparison (p = 0.02) sums autoantibody values per subject. Those sums are not printed, so the comparison cannot be recomputed.
- The spread of age at diagnosis in the SSc/SRC group is 11.88 in the Results and 11.8 in Table 1. At one decimal, 11.88 rounds to 11.9, so the two printed values differ. The table value follows a hyphen in the printed text ("+/-11.8"), and the gate cannot bind a number in that position. The mismatch is listed here as unsealed.
- The text gives a median onset of SRC after SSc diagnosis of 0.5 year. Table 1 prints 2 (1-5) for the time between SSc diagnosis and SSc/SRC, but does not label the statistic in that cell. The comparison therefore depends on an unstated assumption about the cell.
- The Abstract gives a mean timing of -7.4 years for the earliest seropositive sample. The Results give group means of -9.6 (SSc/SRC) and -5.7 (SSc/no SRC). With 12 and 12 seropositive subjects, the weighted mean is -7.65. Other weightings, such as 12 and 15, give -7.4. The count behind the overall value is not printed, so the comparison is inconclusive.
- The Results describe about 60% of the cohort as black and about 56% as male. Table 1 counts give 28 of 46 (60.9%) and 26 of 46 (56.5%). These are approximations and are not tested further.
- The Results state that 35% (16/46) of SSc/SRC cases had Ro60 or Ro52 autoantibody before diagnosis. The sentence names SSc/SRC cases (n = 16), but the denominator is the whole cohort (46). The arithmetic 16/46 = 34.8% rounds to 35%, but the population the count refers to is not clear.
- Table 2 reports 100% specificity in 30 blood donors. Per-assay donor counts are not printed, so the figure cannot be tested beyond the total.
- The flow counts (749 identified, 54 meeting criteria, 38 without banked serum, 16 analysed) and the totals of 46 people and 121 samples are count-only sums. They are consistent with one another (54 - 38 = 16; 16 + 30 = 46), but no printed percentage depends on them, so they are not counted as checks.

## Deterministic Forensic Verification (findings)

The four discrepancies are sealed as FINDING_CONFIRMED items. Each is described in the next section with its recomputed value and its alternatives.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Four printed values do not match the paper's own counts.

The first is the White row of Table 1 in the SSc/SRC column. The printed count 6/16 gives 37.50%, which rounds to 38% under either rounding convention. The printed 31% is the value that 5/16 (31.25%) gives. The count 6 is the count the rest of the paper supports: the Black count in the same column is 10, so 10 + 6 = 16, and the Results give 18 non-Black individuals across the cohort, which equals 6 + 12. No integer denominator gives 6 a value that rounds to 31%, since that would need a denominator between 19.05 and 19.67. The printed percentage therefore differs from the value implied by the printed counts by 6.5 percentage points. Its severity tier is tier2_table_arithmetic, and it is classified as not affecting the headline.

The second is the ANA Speckled pattern row, printed as 46% (5/11). The value 5/11 is 45.45%, which lies 0.05 points below the lower edge of the rounding window for 46% (45.5 to 46.5). No integer count out of 11 gives a value in that window: 5 gives 45.45 and 6 gives 54.55. The printed 46% is reproduced by 6/13 (46.15%), but 13 is not printed for this row; it is the denominator printed for the SSA and SSB rows. Recomputed with the overall SSc/SRC n of 16, the count 5 gives 31.25%. Severity tier3_minor_rounding; classified as not affecting the headline.

The third is the Results p value of 0.69 for the comparison of black SSc/SRC (5/10, printed 50%) with black SSc/no SRC (7/18, printed 39%). The forms tested give Fisher exact 0.6979, uncorrected chi-square 0.5692, Yates-corrected 0.8644, log-likelihood ratio 0.5698 and Fisher mid-p 0.5661. None of the five values rounds to 0.69. The Fisher value is 0.0029 above the upper edge of the window (0.685 to 0.695). No form gives 0.69, and all of them are non-significant, so the significance decision is unchanged. Severity tier3_minor_rounding; classified as not affecting the headline.

The fourth is the Results statement of p < 0.001 for Ro60 positivity in 12 of 28 black and 0 of 18 non-black subjects. Fisher exact gives 0.00123, uncorrected chi-square 0.00124 and Yates-corrected chi-square 0.0039, all above the printed bound. The result stays significant at 0.05. Severity tier3_minor_rounding; it does not affect the headline.

One pattern is worth noting. The two-sided Fisher p-values for the five equality comparisons are 0.698, 0.0126, 0.0410, 0.0482 and 0.0126. Cutting each at two decimals without rounding gives the printed 0.69, 0.01, 0.04, 0.04 and 0.01. The age spread of 11.8 for 11.88 fits the same habit. The paper does not state this, and other values are rounded normally, so it is an inference and not a sealed check.

Rounding windows are the half-unit intervals at the printed decimals. Five printed percentages sit exactly on a .5 boundary (62.50, 37.50 twice, 12.50 and 87.50, printed as 63, 38, 38, 13 and 88). Each passes under half-up rounding, which the check accepts, and is recorded as reproducing; under half-even rounding the 62.50 and 12.50 values would fall to 62 and 12. Every other checked percentage falls inside its window, except the discrepancies above.

## Falsification Checks & Alternative Explanations

For the discrepancies, the alternatives were checked against the paper's own printed numbers. For the White row, the alternative that the percentage is correct and the count is wrong would need the count 5, which would give a Black plus White total of 15 in a column that is printed as 16, and would conflict with the 18 non-Black individuals implied by the Results. For the ANA row, the alternative denominator 13 is not stated for this row. For the p value, the alternative tests (mid-p, Yates correction, log-likelihood ratio, one-sided Fisher at 0.4304 and 0.8333) were run, and none gives 0.69. For p < 0.001, a log-likelihood ratio test would give 0.000136 and satisfy the bound, but the same test gives 0.57 for the comparison printed as 0.69, so it does not fit the paper's other values. The paper does not name its test for these comparisons. The denominators 10 and 18 are printed and the two non-elevated cells are derived by subtraction, so no alternative denominator was used.

The Table 1 footnote states that clinical data are shown for the SSc/SRC group and that the SSc/no SRC cases were de-identified, so the NA cells in the SSc/no SRC column are not counted in any check. The single-column rows use the SSc/SRC denominator of 16 or the printed subset denominators (14, 8, 11, 13 and 10). The denominator 11 for the ANA Speckled pattern row is printed in that row itself.

The four pairwise p values that reproduce were checked against one alternative each. The Fisher form reproduces the 0.01 and 0.04 values for the 5/10 against 1/18 and 4/10 against 1/18 comparisons. The uncorrected chi-square reproduces the 0.04 and 0.01 values for the 8/16 comparisons. For the 8/16 against 6/30 comparison the uncorrected chi-square gives 0.0352, which is 0.0048 from the rounding edge, and the Fisher form gives 0.0482, which would not round to 0.04. The verdict for that comparison therefore depends on the test chosen, and the paper does not name it. It is recorded as reproducing under the uncorrected form and is noted here as close to the threshold.

Benign alternatives that the paper does not rule out were considered for each sealed discrepancy. The cohort footnote and the matching design do not state a different denominator for any of the affected rows. No value in the discrepancies was resolved by a non-finding listed in the verification rules.

## Limitations & Scope of Verdict

The audit tests the arithmetic of printed counts, percentages and p values against their printed denominators and against the paper's own text. It does not test the LIPS assays, the cut-off values, the choice of the 12 autoantigens or the matched design. Serum samples were not available and were not retested. No supplementary file was listed in the cached source. The Mann-Whitney comparisons are not recomputed because the variant is not stated and the per-subject values are not printed. The Abstract and text contain several statements that depend on values not printed (the overall mean timing and the total antibody response), and these are recorded as unsealed. The four sealed discrepancies are classified as not affecting the headline finding that autoantibody positivity precedes diagnosis in some subjects. The verdict is limited to the printed numbers and does not assess the clinical or biological interpretation of the findings.
