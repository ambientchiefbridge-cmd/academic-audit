# Audit Report: Leveraging electronic health records and knowledge networks for Alzheimer's disease prediction and sex-specific biological insights.

- Work ID: `nutr-pmc10950787`
- Track: `nutrition-epi`
- DOI: `10.1038/s43587-024-00573-8`
- PMCID: `PMC10950787`
- Journal: Nature aging

## Target Work & Canonical Source Anchors

- `pmc_pmc10950787` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10950787&retmode=xml` (SHA-256: `fd80e12d6314811fd1961a8371e1179f8aa332d77743bdfb854c932fc264db17`)

The work is a 2024 article in Nature Aging on machine-learning prediction of Alzheimer's disease onset from electronic health records in the UCSF OMOP database. The cached JATS editorial metadata gives received 2023-03-21, accepted 2024-01-19 and published 2024-02-21. The Results state that after an index time was defined and individuals were filtered for at least seven years of longitudinal data, 749 individuals with AD and 250,545 controls were identified, with demographics shown in Table 1. The JATS contains one table, `Tab1`, and this audit uses only that table. The precheck recorded 15 supplement files, 13 figure entries, one linked code repository (github.com/al1563/ADprediction_code), no retractions, no expressions of concern, no Crossref updates and no prior-scrutiny leads. The code repository, the supplements and the figures were not examined. The reference-level citation lookup returned HTTP 400 with zero references checked, so that check was not run.

Table 1 has two halves. The top half reports the filtered sample and the bottom half reports a matched example cohort for the -1-year model, with 4,184 matched controls and 523 matched AD individuals. The top-half header in the JATS is merged and reads "All filtered individuals (pre-test/pre-train split) Control AD", with the two numeric columns carrying n = 250,545 and n = 749. The Results text assigns 250,545 to controls and 749 to individuals with AD, so this report labels those columns Control and AD on that basis.

## Audited Claims & Verbatim Quotes

The audited content is the set of printed counts and one-decimal percentages in the sex and race/ethnicity blocks of Table 1. The Results sentence that defines the two group sizes is the source for the denominators of the top-half blocks. The Methods state that race and ethnicity "is a single variable derived from an algorithm", which supports treating each race/ethnicity block as a partition of its group, so its counts should sum to the block total with no multi-select rows.

Eight blocks were identified and run:

1. Control column, sex (n = 250,545; three categories)
2. Control column, race and ethnicity (n = 250,545; five categories)
3. AD column, sex (n = 749)
4. AD column, race and ethnicity (n = 749)
5. Matched control, sex (n = 4,184)
6. Matched control, race and ethnicity (n = 4,184)
7. Matched AD, sex (n = 523)
8. Matched AD, race and ethnicity (n = 523)

The printed values are the counts, the percentages and the n values. The row labelled "Age of AD onset" (74.0 (5.6)) matches the Results text, which gives mean onset age 74 (5.6) years. That match is consistency only and is not counted.

## Deterministic Forensic Verification

Rows run: 8 of 8 Table 1 sex and race/ethnicity blocks. Each block was run through the `contingency` kernel as a one-column table of the printed counts, with `reported_col_totals` set to the printed n and `reported_percentages` set to each printed one-decimal percentage with the printed n as denominator. Rows sealed: 7 of 8. All seven sealed checks returned REPRODUCED_CLEAN. Each sealed check is one count-sum reconciliation with its printed percentages reproduced, which the audit contract treats as a substantive check.

| Block | Printed n | Sum of printed counts | Percentages reproduced (1 decimal) | Result |
|---|---|---|---|---|
| Control, sex | 250,545 | 250,545 | 3 of 3 | Sealed, chk-1 |
| Control, race/ethnicity | 250,545 | 92,751 + 157,794 = 250,545 only with the White count read as 157,794 | 5 of 5 | Not sealed (see below) |
| AD, sex | 749 | 749 | 2 of 2 | Sealed, chk-2 |
| AD, race/ethnicity | 749 | 749 | 5 of 5 | Sealed, chk-3 |
| Matched control, sex | 4,184 | 4,184 | 2 of 2 | Sealed, chk-4 |
| Matched control, race/ethnicity | 4,184 | 4,184 | 5 of 5 | Sealed, chk-5 |
| Matched AD, sex | 523 | 523 | 2 of 2 | Sealed, chk-6 |
| Matched AD, race/ethnicity | 523 | 523 | 5 of 5 | Sealed, chk-7 |

Sibling check. The control race/ethnicity block is the only one of the eight blocks that fails as printed. The White cell is printed as "15,7794 (63.0)". The comma sits inside the digits rather than before the last three, and the other four printed counts in that block sum to 92,751. Reading the White cell as 157,794, which is the same digits with the comma moved, closes the column exactly at 250,545, and 157,794 / 250,545 = 62.98 percent prints as 63.0. The kernel returns REPRODUCED_CLEAN for the block when the count is 157,794. The printed digits, read without any separator, are already 157794, so the digit string agrees with both the column total and the printed percentage, and only the comma position is irregular. The block is not sealed because the printed token is not a valid thousands-separated number. The irregularity is disclosed here and in the plain summary.

The derived values were computed by the audit. The percentage reproduction rule used is that a printed one-decimal value reproduces when the exact percentage lies within 0.05 of it. Under that rule all 29 printed percentages reproduce, including the five in the control race/ethnicity block, whose White percentage reproduces with the count of 157,794. Rows that sit close to a rounding boundary, with the exact value computed to four decimals, are listed here: the matched control Asian/NHPI cell 705 / 4,184 = 16.8499 (printed 16.8, 0.0001 below the 16.85 boundary); the control Other/unknown cell 28,177 / 250,545 = 11.2463 (printed 11.2, 0.0037 below the 11.25 boundary); the matched AD Latinx cell 39 / 523 = 7.4570 (printed 7.5, 0.0070 above the 7.45 boundary); and the control Asian/NHPI cell 32,427 / 250,545 = 12.9426 (printed 12.9, 0.0074 below the 12.95 boundary). All four reproduce.

The SMD column of the matched cohort was not recomputed. The Table 1 legend does not state the standard deviation convention used for the SMD, and the means and standard deviations are printed to one decimal, so the rounding interval on any recomputed SMD is wide relative to the three-decimal values printed. The mean (s.d.) rows are summary statistics without a test statistic and were not used as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The control race/ethnicity block reconciles to its printed n if the White count is 157,794. Given the four other printed counts (92,751), the implied White count is 250,545 minus 92,751, which is 157,794 (derived). A printed 63.0 with denominator 250,545 implies an exact percentage in the interval from 62.95 to 63.05, which corresponds to counts from 157,719 through 157,968 (derived by computing the bounds). The value 157,794 lies inside that interval, and the column-sum constraint fixes the count at exactly 157,794. The other four cells in that block reproduce their printed percentages, so the mismatch is confined to the White cell.

Denominator sensitivity was computed for the near-threshold cells. For the matched control Asian/NHPI cell, a denominator of 4,183 gives 16.854, which would print as 16.9, so the printed 16.8 does not fit that denominator, and the printed n of 4,184 reproduces it. For the matched AD Latinx cell, a denominator of 524 gives 7.443, which would print as 7.4, while 522 and 523 both print as 7.5. For the sex block of the control group, excluding the 168 nonbinary/unknown individuals gives a denominator of 250,377 and a male percentage of 44.265, which would print as 44.3 rather than the printed 44.2. The printed male percentage therefore supports the full denominator of 250,545 including the nonbinary/unknown row.

## Falsification Checks & Alternative Explanations

The main alternative tested was that the percentages were calculated on a different denominator than the printed n. Excluding the nonbinary/unknown row does not reproduce the printed male percentage, as shown above. The sex and race/ethnicity blocks reproduce with the printed n as denominator in every sealed block, and the sums reconcile exactly with the same n.

A second alternative was that the race/ethnicity rows are multi-select and therefore should not sum to the total. The Methods state that race and ethnicity is a single variable with a derivation algorithm, and each block sums exactly to its printed n once the typo is resolved, which is consistent with a partition. The multi-select alternative is therefore not supported by the printed numbers.

A third alternative was that the control race/ethnicity mismatch reflects a real count discrepancy rather than a formatting problem. The printed percentage for White (63.0) reproduces with 157,794, the sum closes exactly with the same value, and no other cell requires a change. The formatting reading is the simplest explanation of the printed values, and the audit does not determine whether the error entered at typesetting or during JATS conversion.

The text and the table agree on the group sizes: the Results give 749 individuals with AD and 250,545 controls, which match the Table 1 n values. The Results give mean onset age 74 (5.6), which matches the Table 1 AD onset row. These two agreements between text and table are descriptive and are not sealed as checks.

The Methods do not restate the matched-cohort counts, so the matched n values of 4,184 and 523 can be checked only against the sums of their own rows. The Results describe a 30 percent hold-out and 70 percent training split, which is not reflected in Table 1 and was not checked.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the seven sealed count-sum blocks of Table 1 and their printed one-decimal percentages. It does not cover the machine-learning pipeline, the reported model performance, the feature sets, the supplementary tables (Supplementary Tables 3 and 4 are cited but were not examined), the figures, or the linked code repository, none of which were run or read for this audit. The SMD column was not recomputed. The control race/ethnicity block is not counted because its White count depends on reading a misplaced comma as a single-cell formatting typo, and the audit has not established whether that typo is in the publication itself or was introduced in the JATS. No retraction, expression of concern or public scrutiny was found by the precheck. The reference-level citation lookup failed with HTTP 400 and was not completed. The verdict describes only the printed numbers in Table 1 and does not assess the study design, the modelling choices or the clinical claims. All numbers in this report were computed by the audit from the printed Table 1 values and the Results sentence quoted above, and no value was read off a figure image.
