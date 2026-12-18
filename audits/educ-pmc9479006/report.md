# Audit Report: Incidental vocabulary acquisition from listening to English teacher education lectures: A case study from Macau higher education

- Work ID: `educ-pmc9479006`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.993445`
- PMCID: `PMC9479006`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9479006` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9479006&retmode=xml` (SHA-256: `6a0e6529c2fd29f187586b1e978621cb1f400ab2f387ebcdc719d05b3f560f76`)

The target is a 2022 case study in Frontiers in Psychology. It follows one secondary-school student who listened to 27 recorded first-year lectures from an English Language Teaching course at a university in Macau. The paper asks how many word families a listener must know to follow those lectures and how much vocabulary the student acquired from listening. It reports a lexical profile of the lecture transcripts with 128,498 tokens, 3,952 types and 2,190 word families, distributed over frequency bands in Table 2, and cumulative lexical coverage in Table 3. It also reports vocabulary tests and interview themes in Tables 4 to 6 and in the text, which this audit did not recompute.

The JATS full text contains 6 tables and 1 figure, and precheck lists one supplement. The supplement was not retrieved, and the lecture transcripts are not part of the published record. Every count in this audit therefore comes from the printed tables and text of the JATS full text, and the audit tests internal arithmetic consistency only. Precheck raised no retraction, expression of concern, or prior-scrutiny notice for this article.

## Audited Claims & Verbatim Quotes

Counting unit, from the methods section (verbatim JATS text): "we adopted word family as the counting unit in our study since it is considered as a suitable and useful approach to deal with receptive"

Table 2 total row (verbatim JATS table text): "Total 128,498 3,952 2,190"

Results text on the 1,000-band share (verbatim JATS text): "109,952 out of 128,498 tokens, 1,513 out of 3,952 types, and 710 out of 2,190 word families come from the 1,000 frequency level list"

Coverage claim in the results (verbatim JATS text): "allows students to understand 97.49% of the entire corpus"

The audited claims are the three column totals and the 90 printed percentages in Table 2, the cumulative coverage values in Table 3, and the coverage sentences in the results and discussion that restate them. The text also contains per-lecture statements, which are listed under the verification section below.

## Deterministic Forensic Verification

Table 2 has 30 printed rows and 3 printed value columns. The 30 rows are the 25 frequency bands from 1,000 to 25,000 word families plus five categories (proper nouns, marginal words, compounds, acronyms and off-list words). The 3 columns are tokens, types and word families. That gives 90 printed percentages and 3 printed column totals.

Three `contingency` checks were run, one per column: chk-1 for tokens, chk-2 for types and chk-3 for word families. Each check uses a 30 by 1 count table, the printed column total as the reported column total, and the 30 printed percentages with their count, denominator and two-decimal rounding. Each check passed. The column sums equal the printed totals of 128,498 tokens, 3,952 types and 2,190 word families. Each of the 90 printed percentages reproduces from its count and column total when rounded to two decimals. The kernel reported no anomalies in any column.

Sibling variables were handled as the brief requires. The same count-sum and percentage test was run on all three columns of this table, and no column failed, so there are no sibling failures to list. The three columns are distinct printed statistics, so they are counted as three checks, not as one statistic restated three times.

Row and check counts: 30 rows were run across 3 columns, which is 90 printed percentage items. Three checks were run and all three were sealed. Substantive checks: 3.

Printed, derived and figure values: the counts and percentages in Table 2 and the cumulative values in Table 3 are printed values. Column sums, recalculated percentages and cumulative recalculations are derived values. No value was read off a figure image, and the one figure (the study procedure schematic) was not used.

Table 3 cumulative coverage was recomputed from the Table 2 token counts. The numerator for each cumulative value is the token count of all bands up to the stated level plus proper nouns (1,589) and marginal words (90). The denominator is 128,498. These values were not counted as checks, because each gap is below the 0.2-point bound.

| Cumulative level (word families) | Printed (Table 3) | Recomputed, unrounded | Recomputed, rounded | Printed minus unrounded |
| --- | --- | --- | --- | --- |
| 1,000 | 86.88 | 86.8737 | 86.87 | 0.0063 |
| 2,000 | 93.53 | 93.5205 | 93.52 | 0.0095 |
| 3,000 | 97.49 | 97.4770 | 97.48 | 0.0130 |
| 4,000 | 98.02 | 98.0062 | 98.01 | 0.0138 |
| 5,000 | 98.61 | 98.5953 | 98.60 | 0.0147 |

Each printed cumulative value equals the sum of the printed per-band percentages, for example 85.57 + 1.24 + 0.07 = 86.88. The gaps therefore come from accumulating rounded values. Every gap is below 0.02 points, which is well inside the 0.2-point bound, so these are recorded here as discrepancies and left out of the checks. The coverage sentence quoted above repeats the 97.49% value for the 3,000-band level, and the discussion repeats the 98.02% value for the 4,000-band level.

Table 1 (target words) contains letter and syllable counts. The letter counts (7, 6, 7, 7, 6, 8, 9, 7, 9 and 8) match the spelled words in order, and the syllable counts agree with standard syllabification of each word. These agreements were checked by hand and were not counted. The frequency-of-occurrence column cannot be recomputed because the corpus is not printed.

Per-lecture statements in the text (ten lectures needing the 5,000-family band for 98% coverage, one lecture needing the 6,000-family band, two lectures with a high proportion of compounds, proper nouns large in some lectures, and 15 hours and 15 minutes of listening) depend on per-lecture data that are not printed in the article. They were not recomputed and are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain from the printed counts to the printed percentages and then to the cumulative coverage values. The only step that does not reproduce exactly is the cumulative step, and the gap there is explained by rounding accumulation.

Derived threshold margins. At the 4,000-family level the cumulative token count is 125,936 (109,952 + 8,541 + 5,084 + 680 + 1,589 + 90). The 98% threshold of the 128,498-token total is 125,928.04 tokens, so the printed statement that coverage is over 98% holds by 7.96 tokens. A net shift of 8 or more tokens out of the cumulative set would move the value below 98%. At the 3,000-family level the cumulative count is 125,256 against a 95% threshold of 122,073.10 tokens, a margin of 3,182.90 tokens. The 95% statement is not sensitive to counting differences of this size.

Counterfactual value for the printed 97.49%. For the 3,000-family level to round to 97.49% as a single value, the cumulative count would have to lie between 125,267 and 125,279 tokens. The recomputed count is 125,256, which is 11 to 23 tokens lower. The printed value is therefore reproduced by the sum of rounded band percentages, not by a single cumulative count derived from the printed token counts.

Denominator sensitivity. The printed percentages use the full 128,498-token total. Under an alternative denominator that removes compounds (512 tokens), the 1,000-family band would be 85.91% instead of the printed 85.57%. Under a denominator that also removes acronyms (179 tokens), it would be 86.03%. Neither alternative reproduces the printed value, so the printed columns are consistent with the full total only.

Rounding tolerance. For two-decimal percentages the half-unit is 0.005, and the kernel flags a row only when the derived and printed values differ by more than two half-units, which is 0.01. No row in any column met that condition. The largest rounded gap in Table 3 is 0.01 (97.48 against 97.49 at the 3,000-family level), which sits at the boundary and does not exceed it. The unrounded gap of 0.013 is reported in the table above and was not counted.

## Falsification Checks & Alternative Explanations

The methods quote in each check is the word-family counting statement quoted above. It establishes that the family column is a counting unit the paper states, so the three columns are tested under the counting units the paper names.

Alternative 1, a different denominator. This was tested directly. Removing compounds, or compounds and acronyms, from the denominator moves the 1,000-family value to 85.91% or 86.03%, neither of which matches the printed 85.57%. The full total is the only denominator that reproduces the printed tokens column.

Alternative 2, proper nouns and marginal words excluded from the families column. This was tested through the families sum. The families column includes 129 proper-noun families and 8 marginal-word families, and with those included the sum equals the printed 2,190. The same is true of the types column for its 145 and 10 entries. Each column therefore treats those categories the same way.

Alternative 3, rounding accumulation explains the Table 3 gaps. This is consistent with the data. Each printed cumulative value equals the sum of its rounded parts, and the unrounded recomputation differs from the printed value by at most 0.0147 points.

Alternative 4, compounds excluded from coverage. The text states that compounds were excluded from the coverage analysis. The printed cumulative values are consistent with that exclusion. The compounds row (512 tokens, 0.40%) is still included in the 128,498-token denominator, as the printed percentages require.

No falsification check produced a failing result, and no benign alternative was needed to reconcile a failing printed value.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on three substantive contingency checks: the count-sum reconciliation and percentage reproduction for the tokens, types and word-family columns of Table 2. The Table 3 cumulative values and the coverage sentences were examined and found within rounding, but they were not counted. The per-lecture statements, the vocabulary test results, the interview themes and the supplement were not recomputable from the printed material, and they are outside the scope of this verdict.

The audit verifies internal arithmetic consistency of the printed tables only. The lecture transcripts were not available, so the lexical counts cannot be recomputed from the source text. The study design, one student in one course, is stated by the authors as a limitation, and this audit draws no conclusion about generalization to other students or courses. The audit does not evaluate the learning outcomes or the interpretation of the interview data.

The verdict applies to the printed numbers in the JATS full text as retrieved in the source snapshot, with the SHA-256 recorded above.
