# Audit Report: Developing the Scale of Teacher Self-Efficacy in Teaching Process

- Work ID: `educ-ej1099648`
- Track: `education-policy`
- Journal: European Journal of Educational Research, 5(2), 73-83 (2016), doi 10.12973/eu-jer.5.2.73
- Verdict: FINDING_CONFIRMED (scoped to the printed demographic percentages)

## Target Work & Canonical Source Anchors

The source is the open-access PDF `pdf_educ-ej1099648` (`oa_pdf`), `https://files.eric.ed.gov/fulltext/EJ1099648.pdf`, SHA-256 `ee31b68cfc170a341b7e0ccc8c10e0bcdab05000d4127a6e64ba3c5e7fb7513b`. The paper is a scale-development study of a 23-item teacher self-efficacy instrument. Its sample is described as 350 teachers distributed, 310 returned, and 10 excluded, leaving N = 300. Precheck found 11 pages and 7,003 words, with no printed disclosure lines and no retraction or scrutiny notice.

The paper contains four printed tables: Table 1 (participant descriptives), Table 2 (KMO, Bartlett and CFA fit indices), Table 3 (rotated factor loadings), and Table 4 (reliability). It also contains a CFA path diagram whose numeric labels are read from a figure image and are not used as inputs to any check.

## Audited Claims & Verbatim Quotes

Table 1 reports the participant breakdown. The verified table span reads: "Gender N % Primary School 95 32 Male Female 55 40 57 33 Secondary School 112 37 Male Female 62 50 55 45 High School 93 31 Male Female 55 38 59 41 Total 300 100 Male Female Total 172 128 300 56 46". The running text reads: "It is evident that 172 (59.4%) of the participants were male and 128 (46.6%) participants were female."

Two sealed checks test these printed values. Check `chk-t1-printed-percentages` tests the table percentages against the table counts. Check `chk-t1-text-percentages` tests the running-text percentages against the same totals. The total-row percentages 56 and 46 and the text percentages 59.4 and 46.6 are printed for the same quantity but disagree with each other, and neither set reproduces from the counts 172 and 128 out of 300.

## Deterministic Forensic Verification

Rows run: 2 kernel checks on Table 1 percentages (contingency kernel). The first covers 7 printed percentages from the table. The second covers the 2 running-text percentages. Rows sealed: 2, both recorded as CONTINGENCY_MARGIN_IMPOSSIBILITY, with overall verdict FINDING_CONFIRMED.

Rows that pass in the same family: the secondary-school percentages (55 and 45 from 62 and 50 of 112) and the high-school percentages (59 and 41 from 55 and 38 of 93) reproduce from their counts with integer rounding. The printed margins 172 + 128 = 300 and 95 + 112 + 93 = 300 reconcile.

Rows near a threshold or not counted: the primary-school male cell prints 57 for 55 of 95, which derives to 57.89. That is a printed-truncation pattern, so it is not a finding and is left out of the check. The reported chi-square-to-df ratio of 1.54 against 346.76 / 224 = 1.548 is also a truncation pattern and is not counted.

Discrepancies recorded but not counted are listed in the falsification section below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Values printed in the paper: the counts 172, 128, 95, 112, 93, 55, 40, 62, 50, 55, 38, the total 300, and the percentages 56, 46, 59.4, 46.6, 33, 55, 45, 59, 41. Values derived by the kernel from the printed counts: 57.33 and 42.67 (male and female of 300), 42.11 (primary female), and the within-school shares for the other cells. No value was read off a figure image for these checks.

Sensitivity of the table total percentages to the denominator: the printed 56 for male derives to 57.33 with N = 300, 55.48 with 310 returned forms, and 49.14 with 350 distributed forms. The printed 46 for female derives to 42.67, 41.29 and 36.57 on the same three denominators. Neither printed value is reproduced by any of the three.

Sensitivity of the text percentages: no integer denominator reproduces 59.4 for 172 or 46.6 for 128 at one decimal. Under the stated tolerance (a printed value is flagged when the derived and printed values differ by more than 2 x half-unit, which is 1.0 point for integer percentages and 0.1 point for one-decimal percentages), all four printed Table 1 percentages in the two checks are flagged, and the female primary-school cell is flagged as well.

Counts implied by the printed pairs: a printed 56 percent of 300 corresponds to 167 to 169 male participants. A printed 46 percent corresponds to 137 to 139 female participants. Those ranges sum to 304 to 308, not 300, so no single count set reproduces both printed percentages.

## Falsification Checks & Alternative Explanations

Benign alternatives tested for the sealed rows: the 310 returned forms and the 350 distributed forms as alternative denominators (both fail, as shown above). The within-school percentages were tested against the school subgroup totals stated in the text (95, 112, 93), which reconcile. A column-percentage reading of the table layout was considered: it fails for the primary-school cell, because 57 plus 33 is 90 and the derived shares are 57.89 and 42.11. A truncation reading of 57 was considered and accepted as a printed-truncation pattern, which is why that cell is left out of the check. No exclusion or footnote in the paper explains the 33 or the 56 and 46 values. The table has no footnote, and the only missing-data statement is the 10 excluded forms, which does not change the 300 denominator.

Transcription slips were considered. The counts are the better-supported values, because the school rows, the gender totals and N = 300 all reconcile. Wrong counts beside correct percentages is ruled out: 56 plus 46 is 102 and 59.4 plus 46.6 is 106, so neither pair can describe a two-way split of any sample. The table and the text also disagree with each other, and no single-cell change repairs both. Typing slips may still be how the values arose, and this audit does not determine the cause; under any cause, five printed percentages do not match their counts.

Discrepancies seen but not counted, written here so they are visible:

1. Variance explained: the four printed components 18.32, 14, 11.36 and 10.44 sum to 54.12, against a printed total of 53.92. The gap of 0.20 exceeds the rounding window of 0.025 by 0.175, which is below the 0.2 threshold, so it is not counted.
2. RMSEA: the printed value 0.050 is not reproduced from chi-square 346.76, df 224, N = 300. The recomputed value is 0.0428 (N minus 1 convention) or 0.0427 (N convention). The gap is 0.0072, below the kernel materiality threshold of 0.015, so the SEM kernel reports it as consistent and it is not sealed.
3. Fit indices contradict each other in print. The abstract and Table 2 give GFI 0.88, AGFI 0.85 and NNFI 0.97. The results text gives GFI 0.85, AGFI 0.81 and NNFI 0.94. These are printed-versus-printed conflicts that no kernel can resolve, so they are not counted.
4. The text gives RMR as .054 twice, while Table 2 prints 0.54. This is a single-cell discrepancy contradicted by the text, so it is not counted.
5. Cronbach's alpha for the third and fourth dimensions: the abstract and results text give .67 and .70, while Table 4 and the later text give .74 and .72. No mean inter-item correlation is printed, so the alpha-bounds kernel cannot test this, and it is not counted.
6. Bartlett's test (chi-square 2078.0, df 253) and the CFA chi-square p-value (346.76, df 224) reproduce at the printed precision. The df of 253 equals 23 x 22 / 2. These p-values are at the floor, so they test little and are not counted as checks.
7. Factor loadings, KMO, and the Table 4 test-retest coefficients cannot be recomputed without item-level data, and no check was run on them.
8. The count of 26 trial items reduced to 23 by excluding 3 items with loadings below 0.40 is internally consistent with Table 3.

## Limitations & Scope of Verdict

The verdict covers only the printed demographic percentages in Table 1 and the running-text percentages that describe them. It does not test the psychometric claims, because the paper does not provide item-level data, and most of its fit and reliability statements either conflict with each other in print or cannot be recomputed. The headline finding that the scale is valid and reliable is not tested by this audit, and the headline impact is recorded as not affected.

The source is the PDF text layer. Figure labels were not used as inputs. The verdict rests on printed numbers only, and the authors' original data and any erratum were not available for comparison. Rows that were not counted are listed above so a reader can judge them directly.
