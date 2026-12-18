# Audit Report: A Study on Environment-Oriented Knowledge, Attitude and Behavior Level of Teacher Candidates

- Work ID: `educ-ej1137538`
- Track: `education-policy`
- DOI: none printed in the PDF
- PMCID: none
- Journal: Journal of Education and Practice, Vol. 8, No. 7, 2017

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF `pdf_educ-ej1137538` (`oa_pdf`), served at `https://files.eric.ed.gov/fulltext/EJ1137538.pdf` with SHA-256 `81e4f609908ce46825b92ee3fde24c22e26b0c17e7c753477007c4022e01bf20`. The PDF has 17 pages. The study is a descriptive survey of prospective elementary and social studies teachers at three Turkish faculties of education. The paper states that 518 students took part and that 101 were removed for random marking or incomplete responses, leaving 417 analysed respondents.

The instrument has three parts: 12 demographic items, an affective scale (ATTESS, 27 Likert items) and a behavior scale (EBSS, 19 Likert items). The paper reports an alpha of 0.89 and uses SPSS 21. The only inferential statistic printed with a test is one Pearson correlation between the two scale means, shown in Table 1 as 0.316 with p printed as 0.000 and marked three asterisks. Tables 2 and 3 list item means, standard deviations and N = 417 for each Likert item. Figure 1 is a conceptual diagram and carries no numbers.

## Audited Claims & Verbatim Quotes

The audit covered four groups of printed values: the Table 1 correlation and its p-value, the demographic counts and percentages printed on page 3, the Table 2 and Table 3 item statistics, and the scale means printed in the text and Table 1 (ATTESS 2.7092 and EBSS 2.9918).

Verbatim quotes used by the checks, as extracted from the PDF text layer:

- Table 1 (page 16): "Pearson Correlation P ATTESS 417 2.7092 0.30490 0.316*** 0.000"
- Method (page 3): "conducted with 417 prospective teachers"
- Method (page 3): "were not included in the analyzes"
- Membership row (page 3): "1.9% (9 people)" and "409 people) have no memberships"
- Course row (page 3): "32.5% (135 people)" and "67.5% (282 people)"

The sex, department, residence, income and mother education rows on page 3 were each checked against the 417 total using the quotes listed in the proof bundle.

## Deterministic Forensic Verification

Rows run: 13. Sealed checks: 5, and all reproduce. The membership rows, the course-attendance percentages and the course count sum (whose percentages do not reproduce) are documented below with their numbers and kept out of the sealed checks.

Table 1 correlation: r = 0.316 was not sealed as a check. The degrees of freedom (N minus 2) are not printed, and the kernel requires a bound df source. A recomputation outside the bundle at df = 415 gives a two-tailed p between 3.73e-11 and 4.33e-11, which is consistent with the printed 0.000.

Demographic count sums (printed counts, derived sums): six splits sum to 417 exactly. In five of them every printed percentage also reproduces at one decimal: sex (249 + 168), department (262 + 155), residence (102 + 16 + 134 + 165), income (45 + 169 + 132 + 71) and mother education (138 + 52 + 149 + 50 + 22 + 6). These five are the sealed checks. The sixth, course attendance (135 + 282), sums to 417, but its percentages do not reproduce, as described below, so it is not sealed.

Membership row (printed counts 9 and 409): the counts sum to 418 against N = 417. The count-sum kernel flags a gap of +1. The printed percentages do not match the counts either. At N = 417, 9 gives 2.158% (printed 1.9%) and 409 gives 98.082% (printed 91.1%). The row is documented here and not sealed; the reasons are given under Falsification Checks.

Course-attendance percentages (printed 32.5% and 67.5%, counts 135 and 282): at N = 417, 135 gives 32.374% and 282 gives 67.626%. Each printed value misses its derived value by 0.126 point, which is more than two half-units at one decimal. No integer count out of 417 reproduces either printed percentage. Each printed value lies 0.076 point outside its own rounding window (32.45 to 32.55 and 67.45 to 67.55). That gap is below the 0.2-point threshold of the audit policy applied to this bundle, so the row is documented here and not sealed.

Rows that run close to a threshold or were not sealed as checks:

- Father education (printed counts 32, 38, 153, 86, 67, 38, 2) sums to 416, one short of 417. The paper declares no missing respondents for this row. The row reproduces only if one respondent gave no answer. That assumption is not stated in the paper, so the row is not sealed as a reproduced check.
- Father occupation (printed counts 11, 76, 96, 170, 57, 3) sums to 413, four short. The row reproduces only under four undisclosed non-responses. Not sealed as a reproduced check.
- Mother occupation (printed counts 4, 397, 6, 1, 5) sums to 413, four short. The same condition applies. The percentage column reads "1%" and "1.2%" in a garbled line, so the percentages were not checked.
- Course-attendance counts (135 + 282 = 417) pass as counts. Because their percentages do not reproduce, the count sum is not sealed as a substantive check.
- The second-class count is not printed. The paper gives 41.5% and no count, so the class split was not run.

Scale-mean identity (computed outside the kernel): the 19 EBSS item means in Table 3 average to 2.9918, and the 27 ATTESS item means in Table 2 average to 2.7092. Both match the printed scale means to four decimals. No kernel mode covers an item-to-scale identity, so these were not sealed.

GRIM and GRIMMER feasibility (computed outside the kernel): all 46 item means and their SDs at N = 417 are arithmetically feasible at four and five decimals. This was run with a local script and not sealed as kernel checks.

Discrepancies that are not numeric findings: the text on page 3 says "moderate positive correlation between AGE and CBD (correlation = 0,316 ***)", while Table 1 labels the same value as ATTESS against EBSS. The residence list prints "village" twice (102 and 165). The text on page 3 reads "29% (122 people) 3.3rd class study", which is garbled.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The headline statistic is the Table 1 correlation. None of the sealed discrepancies feed into it. The r = 0.316 and its p-value depend on the 417 paired scale scores, and the demographic rows describe the sample without entering the correlation. The membership and course rows are therefore differences in descriptive rows only.

Membership counts. Reducing the printed 9 to 8 would make the counts sum to 417 (8 + 409 = 417). The printed 1.9% supports 8, because 8 / 417 = 1.918%, and the rounding window for 1.9% at N = 417 is counts from 7.71 to 8.13. The 409 row still conflicts with its printed 91.1%. The printed 91.1% implies a count of 380, because the rounding window for 91.1% at N = 417 is 379.68 to 380.10. The printed counts and percentages therefore point to different values in the same row. Derived from the kernel tolerance (flag when derived and printed differ by more than 2 times half a unit at one decimal, that is 0.10 point), the 1.9% row flags at a derived 2.158% (gap 0.258), and the 91.1% row flags at a derived 98.082% (gap 6.98).

Course percentages. The derived values are 32.374% and 67.626%, against printed 32.5% and 67.5%. Each gap is 0.126 point, which exceeds the 0.10 point flagging tolerance. The printed pair also sums to 100.0, which is consistent with 67.5% having been computed as 100 minus 32.5%. Even under that explanation, the 32.5% value does not reproduce from 135 out of 417. No single denominator reproduces both printed values: 135 / d rounds to 32.5% only for d between 414.75 and 416.02, while 282 / d rounds to 67.5% only for d between 417.47 and 418.09.

Missing responses. For the three rows that sum to 416 or 413, a benign explanation is that those respondents gave no answer. That explanation brings the sums to 417 and passes the kernel, but the paper does not state it. These rows are therefore described above and not sealed as checks.

The sensitivity analysis changes none of the printed correlation values. A correction to any sealed demographic row would change only the descriptive count or percentage it concerns.

## Falsification Checks & Alternative Explanations

Membership row, denominator alternatives. The paper states an analysed N of 417 (518 minus 101 excluded). A different denominator, such as 418, would make 9 give 2.153% and 409 give 97.847%. Neither printed value is reproduced under 418. No plausible denominator reproduces the printed 91.1% for the 409 row.

Membership row, transcription alternative. If the 9 were 8, the counts would sum to 417 and the 1.9% would reproduce. This alternative is a transcription explanation, not a denominator, df, correction, or averaging scheme. It does not address the 91.1% printed for the 409 row, which implies 98.1% at N = 417 or a count of 380 at 91.1%. Reconciling the row at N = 417 therefore needs two transcription-level corrections (9 to 8, and 91.1% to 98.1%, a one-digit change). The audit policy applied to this bundle classifies transcription-level differences of this kind as reporting differences rather than sealed defects, so the row is documented here with its numbers and not sealed. Readers should not rely on the printed membership row.

Membership row, missing-data alternative. Missing responses cannot reduce a sum that already exceeds the total, so no missing-data rule resolves the excess of one.

Course row, complement alternative. The printed 67.5% may have been computed as 100 minus the rounded 32.5%. This explains the 67.5% but not the 32.5%. The 135 count gives 32.374%, and no integer count out of 417 gives 32.5%.

Course row, denominator alternatives. Under a denominator of 415, 135 gives 32.53% (printed 32.5%), but 282 gives 67.95% against printed 67.5%, so a single denominator does not reproduce both printed values.

Three rows with undisclosed missing responses. Under the missing-response assumption described above, the father education, father occupation and mother occupation rows reproduce. The paper does not say so, and the assumption is recorded here rather than as a sealed reproduction.

Alternative explanation for the text label. The page 3 text calls the r = 0.316 value a correlation between "AGE and CBD". Table 1 labels the same number as ATTESS against EBSS. The numeric value is the same in both places, so the label is treated as a wording error. The kernel result for the correlation does not depend on the label.

The paper's own discussion of membership and course effects does not rely on the percentages flagged here, because the paper reports those comparisons as non-significant without printed test statistics.

## Limitations & Scope of Verdict

This verdict covers the printed counts, percentages and test statistics in the PDF text layer of EJ1137538. It does not evaluate the measurement model, the sampling procedure, the validity of the Likert scales, or whether a correlation of 0.316 supports the conclusions the authors draw. The paper prints no test statistics for group comparisons, so no t, F or chi-square values were available to recompute.

Table values were read from the PDF text layer. Column alignment in Tables 2 and 3 was reconstructed from extraction order. Each reconstructed item mean and SD passed GRIM and GRIMMER feasibility at N = 417, which supports the alignment. Values read from the PDF image itself were not used. Percentages are derived from printed counts at N = 417, and the rounding windows are computed from those derivations. The p-value recomputation for the correlation was run outside the bundle and is not sealed.

The verdict rests on the five sealed demographic splits. It does not state that every page 3 row is consistent: the membership row (9 + 409 = 418 against 417, with percentages that match neither count) and the course percentages (32.5% and 67.5% against derived 32.374% and 67.626%) are documented above. Neither row enters the Table 1 correlation. The remaining rows were either reproduced or left unsealed with the assumptions stated above. No supplementary file, raw data, or author correspondence was available.
