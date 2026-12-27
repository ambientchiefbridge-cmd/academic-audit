# Audit Report: Factors affecting the prevention of unwanted pregnancies among young adolescents in secondary schools in the Eastern Province of Rwanda: An explorative qualitative study

- Work ID: `nutr-pmc11280217`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0301248`
- PMCID: `PMC11280217`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc11280217` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11280217&retmode=xml` (SHA-256: `dd89c7de0efffea8eb3462a16c5e0997f7f9aaa05d26511930021045aeb1d4d4`)

The target is an explorative descriptive qualitative study published in 2024. It reports twelve focus group discussions with 118 adolescents from six twelve-year-basic-education secondary schools in three districts of the Eastern Province of Rwanda. The text states that 58 boys and 60 girls took part, against a stated target of 120. The canonical source is the PMC JATS XML record listed above. Supplementary files were not retrieved, so the scope of this audit is the article body and its single table.

The only printed table is Table 1, "Sample characteristics." It has six variable blocks (age in years, year of study, residence after school, residence during holidays, the person who cares for the young child, and religion). Each block ends with a Total row. The paper reports no inferential statistics: the pre-screening found no printed p values or test statistics to recompute.

## Audited Claims & Verbatim Quotes

The sample-size statement from the Results section, located with the verified quote tool, reads: "The study included a total of 118 participants, comprising 58 boys and 60 girls."

Statements in the Results text that repeat Table 1 were compared with the table:

- "Table 1 indicates that the average age of the individuals involved was 16.6." (printed mean; no mean appears in the table)
- "A significant portion of the participants (91 out of 118) were pursuing ordinary level studies."
- "More than half of the participants (57.6%) resided with their caregivers in the village after school, while 61% (n = 72) spent their holidays in the villages."
- "Furthermore, 51 participants were not residing with both parents during the data collection period."

The table blocks used as verified sources are the age block (quote beginning "Age in years 13.00 5 4.2"), the year-of-study block (quote beginning "1.00 39 33.1"), the residence block after school (quote beginning "Village 68 57.6"), the holiday residence block (quote beginning "Village 72 61.0"), the caregiver block (quote beginning "Both parents 67 56.8"), and the religion block (quote beginning "Christians 102 86.4").

## Deterministic Forensic Verification

The kernel was run on every count row of Table 1 that carries a printed percentage. Six contingency checks were sealed, one per variable block, each a one-row table with its printed row total of 118. Counts, totals and percentages are printed values. The exact percentages and the row sums are derived from them.

| Block | Counts | Sum | Printed % | Exact % |
|---|---|---|---|---|
| Age in years | 5, 19, 14, 30, 26, 24 | 118 | 4.2, 16.1, 11.9, 25.4, 22.0, 20.3 | 4.237, 16.102, 11.864, 25.424, 22.034, 20.339 |
| Year of study | 39, 33, 19, 9, 13, 5 | 118 | 33.1, 28.0, 16.1, 7.6, 11.0, 4.2 | 33.051, 27.966, 16.102, 7.627, 11.017, 4.237 |
| Residence after school | 68, 50 | 118 | 57.6, 42.4 | 57.627, 42.373 |
| Residence during holidays | 72, 46 | 118 | 61.0, 39.0 | 61.017, 38.983 |
| Caregiver | 67, 46, 2, 3 | 118 | 56.8, 39.0, 1.7, 2.5 | 56.780, 38.983, 1.695, 2.542 |
| Religion | 102, 16 | 118 | 86.4, 13.6 | 86.441, 13.559 |

Rows run: 22 count rows with printed percentages, all reproduced at one decimal. Rows sealed: 22, in six checks. Rows failing: none. Each block's counts sum exactly to 118, and the text's own counts agree with the table (see the Audited Claims section).

Rows that sit within 0.02 percentage points of a rounding boundary and still round to the printed value: 33.051 (printed 33.1), 27.966 (28.0), 11.864 (11.9), 22.034 (22.0), 86.441 (86.4) and 13.559 (13.6). None of them fails.

The leads tool reported no count/percentage leads and no estimate leads. The paper has no confidence interval or inferential statistic to test.

Text-against-table comparisons, all derived from the printed counts: 118 equals the sum of the two sexes in the text (58 + 60), though Table 1 has no sex breakdown to compare. The 91 "ordinary level" students equal the sum of years 1 to 3 (39 + 33 + 19 = 91), which matches only if ordinary level corresponds to years 1 to 3; the paper does not define that mapping, so this is recorded as consistent, not sealed. The 57.6% and 68 village residents after school match the table. The 61% and n = 72 holiday village residents match the table (72 / 118 = 61.0%). The 51 students not living with both parents equal 118 minus the 67 in the "both parents" row (118 - 67 = 51).

The printed average age of 16.6 was tested with the subgroup weighted-mean kernel. It is not sealed, for the reason given below. The figure is shown as a mechanism diagram:

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The age counts are 5, 19, 14, 30, 26 and 24 at ages 13 to 18, with N = 118. The sum of age times count is 1,895, so the mean is 1,895 / 118 = 16.059 (derived). The printed mean is 16.6, a gap of 0.541 years. At one decimal, the kernel allows a gap of 0.10 for rounding, so the gap is far outside tolerance under this reading. The kernel returned an implied weighted mean of 16.059.

The printed age labels show two decimals ("13.00"), and the paper does not state whether age is recorded as exact age or as completed years. Under the completed-years reading, each respondent's exact age averages about half a year above the label, so the expected mean is 16.059 + 0.5 = 16.559 (derived). That rounds to the printed 16.6, and the kernel returns no anomaly for it. For the printed 16.6 to be reproduced, the average offset above the label must lie between 0.491 and 0.591 years (derived from the rounding interval 16.55 to 16.65). An offset of 0.5 falls inside that interval.

Because the same printed counts give a failure under one coding and a pass under the other, the result depends on something the paper does not state. It is therefore not deterministic and is not sealed as a finding. The paper's own text would settle it: the coding of age in the Methods section, or the individual ages.

No other subset of the 118 participants is stated in the paper. The paper reports no missing data, and no alternative N is printed for the age distribution. The text does not report a median. The median from the printed counts is 16 (derived), which does not match 16.6 under either reading.

## Falsification Checks & Alternative Explanations

Three alternative explanations were examined.

First, the age mean discrepancy could arise from the age coding, described above. The printed counts reproduce 16.6 under completed-years coding, so the check is not sealed.

Second, a different denominator was considered. The paper gives no other N for Table 1. All six blocks reproduce with a denominator of 118, so no alternative denominator was needed for the percentage checks.

Third, the count mismatch between text and table was considered for each statement in the Results section. All four comparisons that involve printed numbers agree within rounding. No text statement contradicts the table.

The paper's Methods section gives a target of 120 participants (60 girls and 60 boys) and reports 118 participants (58 boys and 60 girls). The text does not explain the two-person difference in the passages examined. This is a description of recruitment rather than a numeric conflict with the table, so it is not a kernel result.

## Limitations & Scope of Verdict

The verdict, REPRODUCED_CLEAN, covers the recomputable numbers in Table 1 and the text statements that repeat them. It does not cover the qualitative themes, the coding of the focus group transcripts, or the quotations from participants, which were not recomputed. The paper has no confidence intervals or inferential tests, so the audit could not test effect sizes.

Six checks were sealed, all passing. One discrepancy, the average age of 16.6, is listed as unsealed, because its result depends on the age coding the paper does not state. A reviewer with access to the methods text or the individual-level age data could test it directly. Supplementary files were not retrieved. This verdict is limited to the cached article body and its table.
