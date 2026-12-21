# Audit Report: Fewer Hospitalizations for Acute Cardiovascular Conditions During the COVID-19 Pandemic

- Work ID: `nutr-pmc7250561`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jacc.2020.05.038`
- PMCID: `PMC7250561`
- Journal: Journal of the American College of Cardiology

## Target Work & Canonical Source Anchors

- `pmc_pmc7250561` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7250561&retmode=xml` (SHA-256: `8c5be448c6616f45dac4319a42599ecbf4dda474f9aff530cc5703eadebd1709`)

The target is a retrospective cohort from one tertiary care system (Mass General Brigham) covering acute cardiovascular hospitalizations from January 1, 2019 to March 31, 2020. The Results report 6,083 unique patients and 7,187 hospitalizations over that period. Table 1 has three columns: January 2019 to February 2020 (5,852 patients, 6,927 admissions), March 2019 (404 patients, 475 admissions), and March 2020 (231 patients, 260 admissions). Precheck found one table, six figures, one referenced supplemental table that was not parsed, no retracted references, no prior-scrutiny notice, and no clone, terminal-digit, or non-PSD leads. The reference lookup returned HTTP 429, so the citation-integrity layer was not run. No values in this report were read from figure images.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 test statistics and the category percentages, and their agreement with the Results text. Verbatim passages used in this report:

- Results: "6,083 unique patients experienced 7,187 hospitalizations".
- Results: "Overall, there were 281 deaths observed during hospitalization".
- Results: "260 hospitalizations vs. 475 hospitalizations".
- Methods: "variables were compared using Student’s t -tests, Wilcoxon rank sum tests, and chi-square tests, as appropriate."
- Table 1, race block: "Race 0.63 0.74".
- Table 1, mortality row: "In-hospital mortality 265 (3.8) 21 (4.4) 16 (6.2) 0.06 0.30".
- Table 1, category block: "Hospitalization category 0.22 0.34".

## Deterministic Forensic Verification

Rows run through the `contingency` kernel: 4. Rows sealed: 4. The two in-hospital mortality rows were checked by hand only (see the note after the table). Each row tests one printed p-value against the printed counts. The first p column compares January 2019 to February 2020 with March 2020, and the second compares March 2019 with March 2020. The recomputed values are derived from the printed counts using Pearson chi-square without continuity correction, the family the Methods name.

| Row | Comparison | Printed p | Recomputed p | Rounds to |
|---|---|---|---|---|
| Race (3 categories) | Jan 2019 to Feb 2020 vs Mar 2020 | 0.63 | 0.6346 | 0.63 |
| Race (3 categories) | Mar 2019 vs Mar 2020 | 0.74 | 0.7371 | 0.74 |
| Hospitalization category (4 categories) | Jan 2019 to Feb 2020 vs Mar 2020 | 0.22 | 0.22496 | 0.22 |
| Hospitalization category (4 categories) | Mar 2019 vs Mar 2020 | 0.34 | 0.3368 | 0.34 |

The two in-hospital mortality p-values (printed 0.06 and 0.30; recomputed 0.0572 and 0.3043) also reproduce by hand. Their survivor counts (6,662 and 244; 454 and 244) are derived, not printed, so the kernel cannot bind them to source cells, and they are not sealed.

The hospitalization-category row for the first comparison sits close to the rounding edge: 0.22496 is just below 0.225, so the printed 0.22 is reproduced but with almost no margin.

Printed percentages also reproduce from the printed counts and denominators to one decimal. Examples: 2,133 of 6,927 is 30.8%, 2,842 of 6,927 is 41.0%, 1,502 of 6,927 is 21.7%, and 450 of 6,927 is 6.5%. For March 2020, 84 of 260 is 32.3%, 91 of 260 is 35.0%, 64 of 260 is 24.6%, and 21 of 260 is 8.1%. Race and mortality percentages reproduce in the same way.

Count sums are derived, not counted as separate checks. The category rows sum to 6,927, 475, and 260. The race rows sum to 5,852, 404, and 231. The race and category blocks were reconciled for each column, and no sibling split failed. The sex and discharge rows are not partitions of the cohort, so no sum was taken for them. The 281 deaths in the text equal 265 plus 16 in Table 1. The 6,083 patients equal 5,852 plus 231. The analytic-cohort counts in the text (HF 2,933, chest pain 2,217, stroke 1,566, other 471) equal the sums of the table columns and total 7,187, which equals 6,927 plus 260.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is simple: the printed counts go into a Pearson chi-square, and the resulting p-value is compared with the printed value at two decimals. All four sealed rows match, and the two hand-checked mortality rows also match, so no counterfactual count is needed.

Rows that were checked by hand and did not reproduce are listed here and were not sealed as checks:

- Sex, Jan 2019 to Feb 2020 vs Mar 2020: printed p = 0.56. Recomputed p = 0.29 (Pearson), 0.32 (Yates), and 0.31 (Fisher). Excluding March 2019 from the first column gives 0.28. None of these reproduce 0.56. Both values are above 0.05, so the significance decision is unchanged.
- Discharge home, Jan 2019 to Feb 2020 vs Mar 2020: printed p = 0.13. Recomputed p = 0.137 (Pearson, using 6,927 and 260) and 0.149 (Fisher). The row excludes discharges to hospice, so its denominator is not printed and the calculation may not match the authors'. The significance decision is unchanged.
- Discharge home, Mar 2019 vs Mar 2020: printed p = 0.21. Recomputed p = 0.2115. This row reproduces and is noted only.

Rows within rounding of the printed value: the age comparisons. From the printed means, SDs, and n, Welch t-tests give p = 0.62 (printed 0.60) and p = 0.51 (printed 0.51). The one-decimal means widen the first comparison to a p range of about 0.55 to 0.69, which contains 0.60. These are tests on rounded summaries, so they are not counted.

Discrepancy in the text: the Results state a "significant decline of 43.4%" in March 2020 compared with March 2019, followed by "(260 hospitalizations vs. 475 hospitalizations; p < 0.001)". From these printed counts, the decline is 1 minus 260/475, which is 45.3%. That is 1.9 points from the printed 43.4%, far outside the 0.05-point rounding half-unit. Written as a denominator, the printed 43.4% (range 43.35% to 43.45%) corresponds to a March 2019 denominator of about 459 or 460 admissions instead of 475. The abstract describes the 43.4% as "estimated daily hospitalizations", and the Methods name negative binomial models, which the printed counts alone cannot reproduce, and no kernel mode computes a percent change from counts. It is reported here and was not counted.

## Falsification Checks & Alternative Explanations

- Correction term: the Methods name chi-square tests without a continuity correction. Yates-corrected values for the 2x2 mortality rows are 0.082 and 0.395, which do not round to the printed 0.06 and 0.30. The uncorrected form is the only tested variant that reproduces both printed mortality p-values, and it is the one used for the sealed rows.
- Denominator alternatives: the sex and discharge rows were recomputed with alternative denominators (a first column excluding March 2019, and a hospice-excluded discharge count not printed). Neither reproduces the printed value for sex. The discharge row is non-decisive under all tested versions.
- Model-based explanation for 43.4%: the paper labels the figure as an estimate from negative binomial models with restricted cubic splines. Raw counts give 45.3%. The model output is not printed and cannot be recomputed from the table.
- Whole-row duplication: no two Table 1 rows are identical in value, and no test statistic is repeated across rows, so no cloned-tuple finding arises.
- Figures: the six figures were not read, and no value was taken from them. The Central Illustration and the weekly and daily hospitalization curves are not used in any count.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers six recomputed chi-square p-values from Table 1, the printed percentages for the race, mortality, and hospitalization-category rows, and the table's count sums. It does not cover the negative binomial rate estimates, the Wilcoxon p-values for length of stay, the STEMI percentages (no counts are printed), the Student t-test p-values except as rounded-summary notes, or the figures. The supplemental table was referenced but not available for parsing. The sex, discharge, and decline discrepancies are reported and not counted. This report does not assert that any of them is an error, and it does not assert that they are correct.
