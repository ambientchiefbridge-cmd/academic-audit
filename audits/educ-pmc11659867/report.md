# Audit Report: A Community-Based, Culturally Engaging STEM Learning Environment and Its Impact on Students' Psychosocial Attributes at a Rural Hispanic Serving Institution (HSI)

- Work ID: `educ-pmc11659867`
- Track: `education-policy`
- DOI: `10.1187/cbe.23-12-0238`
- PMCID: `PMC11659867`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- Source: PMC JATS full text for PMC11659867, the anchored source `pmc_pmc11659867` (SHA-256 `49cf9358c4ef916507fb42819d7b036bbe1c54b2ce74b83a821161057236b0a6`). Published in CBE Life Sciences Education, 2024, DOI 10.1187/cbe.23-12-0238.
- Design as the paper states it: a qualitative study of focus groups and interviews with students in a community-based STEM program (SomosSTEM) at a rural Hispanic-serving institution. The paper says the quantitative analysis is forthcoming, so no inferential statistic is reported.
- Sample sizes as printed: 36 interviewed students (text, and the Table 2 note "36 interviewed of 240 in overall study") and 240 students in the overall study (text).
- Audited objects: Table 1 (participant characteristics, interviewed and overall columns) and Table 2 (racial and ethnic identity, interviewed and overall). The cached source has no figures.
- Derived value: the interviewed denominator that reproduces Table 1 percentages is 35. The paper does not print 35 anywhere; it is back-solved from the percentages.

## Audited Claims & Verbatim Quotes

Table 1, transfer and enrollment rows (verbatim from the JATS table, via `desk.py quote`): "Started college here 23 65.7 162 67.5 Started college elsewhere 9 25.7 59 26.7 Note . Percentages do not include missing data from nonresponses."

Table 1, age rows: "Age 18 years old 16 45.7 82 34.2 19 to 21 10 28.6 98 40.8 22 to 27 5 14.3 26 10.8 28 or older 1 2.9 14 5.8".

Text denominators: "Of the larger study sample, we interviewed 36 of the 196 students in the overall study. To date there are 240 students in the study."

The table note states that percentages "do not include missing data from nonresponses." Under this note, the percentage denominator is taken as the printed total; the overall age, gender and enrollment rows reproduce that way.

## Deterministic Forensic Verification

Rows run: 8 Table 1 rows (four overall, four interviewed) and the Table 2 column totals. Checks sealed: 9. Verdict by row:

- Passing (REPRODUCED_CLEAN): overall age (chk-1), overall gender (chk-2), overall enrollment (chk-3). Each printed percentage equals its count over the printed denominator 240 at one decimal.
- Failing (CONTINGENCY_MARGIN_IMPOSSIBILITY): overall transfer, "Started college elsewhere" 59 with printed 26.7 (chk-4). 59/240 = 24.58; the printed value implies 64.
- Failing: interviewed age (chk-5), gender (chk-6), enrollment (chk-7), transfer (chk-8). With the printed N of 36, each printed percentage misses by 0.1 to 2.4 points. Each reproduces with the unprinted denominator 35.
- Failing: Table 2, overall Hispanic column (chk-9). The printed cells 7, 155, 38, 6, 2, 1 and 1 sum to 210, and the printed Total is 206.

Near or at a threshold: overall gender "Prefer to self-describe" and "Prefer not to say" (3/240 = 1.25, printed 1.3). This is an exact tie at the rounding digit; it passes under half-up rounding and is recorded here, not as a finding.

Table 2 totals. The table is a co-selection matrix with a printed Total row. Six of the seven overall columns (35, 128, 25, 13, 5, 4) and all four filled interviewed columns (10, 32, 15, 5) equal the sum of their printed cells, which shows how the Total row is formed. The overall Hispanic column is the exception. The matrix is symmetric, and the Hispanic row prints the same seven values, so the cell values agree with each other and only the total differs.

Sums that are not substantive: interviewed-block count sums (32 of 35 or 36) and overall count sums (220, 221) are not checked as conservation: the rows do not sum to their printed N, and the paper prints no non-response count for them.

Values printed in the paper: all counts and percentages in Tables 1 and 2, and N = 36 and N = 240 in the text. Values derived by this audit: the rounding windows, the implied count of 64, the alternative denominators 221 and 35, and the percentages recomputed from the counts. No value was read off a figure image.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Overall transfer row. With N = 240, the printed 26.7 percent lies in the rounding window [26.65, 26.75). Multiplying the window by 240 gives [63.96, 64.20], which contains only the integer 64. The printed count 59 therefore does not match the printed percentage, and 64 would make the responding total 226 (14 non-responses) rather than 221. The row also fails under the note-based denominator of 221: 59/221 = 26.70 reproduces, but 162/221 = 73.30 does not reproduce the printed 67.5.

Interviewed rows. With N = 36, 16/36 = 44.44 against a printed 45.7; the printed value's rounding window [45.65, 45.75) multiplied by 36 gives [16.43, 16.47], which contains no integer. With N = 35 the window contains 16 (16/35 = 45.71). The same holds for all four interviewed rows: each printed value is reproduced by N = 35 and not by N = 36.

Sensitivity. A change of one digit does not connect 59 to 64, and no half-unit rounding tolerance accounts for a 2.1-point gap. The interviewed-row discrepancy would be resolved if the paper printed 35 as the interviewed N, or corrected the percentages to 36. Neither can be determined from the printed text.

## Falsification Checks & Alternative Explanations

- Alternative denominator for the overall transfer row: 221 (responding total if non-responses are excluded, as the table note suggests). The 26.7 cell then reproduces, but the 67.5 cell does not (73.3 expected). The row is not explained by this alternative.
- Alternative count for the overall transfer row: 64, implied by 26.7 percent of 240. This would change the total from 221 to 226. The paper does not state a total for this row, so the count cannot be confirmed or excluded from the text.
- Alternative denominator for the interviewed rows: 35. It reproduces all ten printed percentages. It is not printed in the paper, and the paper states 36 interviewed students in two places. This audit does not treat 35 as a stated denominator, so the four interviewed rows remain findings. A reader who accepts 35 as the true interviewed N would have a text-table inconsistency about the sample size instead of a percentage error.
- Multi-select Table 2: the table note states that respondents could select more than one identity, so its column totals are not counts of distinct students. That note explains totals above the number of participants. It does not explain a total that differs from the sum of its own column, because every other column total equals its column sum.
- Qualitative design: the paper's headline results are thematic and do not rely on the demographic percentages. This is why the headline impact is recorded as does_not_affect_headline.

## Limitations & Scope of Verdict

The audit covers the printed counts and percentages in Table 1 and the printed sample sizes in the text and in the Table 2 note. It does not cover the thematic analysis, the interview transcripts, the codebook, or the unpublished quantitative analysis the paper describes as forthcoming. The cached source lists one supplement; its contents are not in the cache and were not reviewed. For Table 2 it covers only the column totals. The verdict FINDING_CONFIRMED is therefore limited to table arithmetic and sample-size consistency in Table 1 and one column total in Table 2, with the headline impact recorded as does_not_affect_headline. Severity tier: tier2_table_arithmetic.
