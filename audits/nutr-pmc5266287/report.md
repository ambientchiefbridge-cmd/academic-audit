# Audit Report: A Low Peripheral Blood CD4/CD8 Ratio Is Associated with Pulmonary Emphysema in HIV.

- Work ID: `nutr-pmc5266287`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0170857`
- PMCID: `PMC5266287`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5266287, registered as source `pmc_pmc5266287` (SHA-256 `acca199461edf8d78d8a7c300de9e2da37d120440c181eff379bae45a3a110ca`). The article is a cross-sectional analysis of HIV-positive veterans in the EXHALE pulmonary substudy of the Veterans Aging Cohort Study. It reports 190 HIV-positive subjects with both CD4 and CD8 counts, of whom 164 had research-read chest CT. Its primary outcome is emphysema scored as more than 10 percent lung involvement (51 subjects with more than 10 percent emphysema and 113 with 10 percent or less, per the printed Table 2 headings). The paper contains four tables and one figure.

The JATS text prints group sizes, percentages, p-values, and odds ratios, but not the cell counts of most tables. The supplementary dataset (S2) is referenced in the text, but it was not in the cached source, so no raw-data recomputation was possible. Every count used in this audit was either printed in the text or reconstructed from a printed percentage, as described below.

## Audited Claims & Verbatim Quotes

Four printed p-values were selected for recomputation. Each quote was extracted with `desk.py quote` and verified against the canonical source.

1. Emphysema by CD4/CD8 ratio group: "compared to 25% of those with CD4/CD8 ratio 0.4-1.0 and 21% of those with CD4/CD8 >1.0 (p = 0.03 for χ 2 test)". The same test is printed as p = 0.03 in the Table 2 row for the CD4/CD8 ratio.
2. Lowest ratio group against the rest: "43% of patients in this lowest category had emphysema compared to 24% of subjects with a ratio ≥0.4 (p = 0.01)". This sentence comes from the sensitivity analysis.
3. Male sex by CD4/CD8 ratio group (Table 1): "Male (%) 100 99 94 0.08".
4. Male sex by emphysema group (Table 2): "Male (%) 98 98 0.93".

The printed percentages in the text (43, 25, 21, 24) and in the tables (for example 51, 37, 12 within the emphysema group) are used as the reproduction targets for the counts.

## Deterministic Forensic Verification

Four contingency checks were sealed. Each one recomputes a Pearson chi-square test from counts and reports whether the printed p-value matches at the printed precision. All four reproduce.

- chk-1 (2 x 3 table; ratio group by emphysema status): rows are emphysema >10% (26, 19, 6; n = 51) and emphysema 10% or less (34, 56, 23; n = 113). Column totals are 60, 75 and 29 (derived). The statistic is chi-square = 6.821 with 2 degrees of freedom, p = 0.0330. The printed p = 0.03 matches. The nine printed percentages also reproduce at their printed precision: 43, 25 and 21 for the three ratio groups, 51, 37 and 12 within the emphysema group, and 30, 50 and 20 within the no-emphysema group.
- chk-2 (2 x 2 table; lowest ratio group against the rest): rows are the ratio <0.4 group (26 with emphysema, 34 without; total 60, derived) and the ratio 0.4 or more group (25 with emphysema, 79 without; total 104, derived). The uncorrected chi-square is 6.611 with 1 degree of freedom, p = 0.0101. The printed p = 0.01 matches. The Yates-corrected p (0.0166) and the Fisher exact p (0.0140) are reported by the kernel for context. The Fisher result also rounds to 0.01, and the Yates result rounds to 0.02, so the printed value matches the uncorrected test and Fisher but not Yates. The paper states a chi-square test, which is the uncorrected form.
- chk-3 (2 x 2 table; sex by emphysema status, Table 2): rows are emphysema >10% (50 male, 1 not male) and 10% or less (111 male, 2 not male). The uncorrected chi-square is 0.007, p = 0.9327. The printed p = 0.93 matches.
- chk-4 (2 x 3 table; sex by ratio group, Table 1): columns are ratio <0.4 (71 male), 0.4 to 1.0 (83 male, 1 not male), and above 1.0 (33 male, 2 not male). The uncorrected chi-square is 5.072 with 2 degrees of freedom, p = 0.0792. The printed p = 0.08 matches. Several expected cell counts are below 1 (the smallest is 0.55), so the chi-square approximation is weak here. The check reproduces the test the paper states, not an exact test.

The cell counts were reconstructed as follows. For each cell, I took the integer count whose percentage, rounded to the printed precision, equals the printed value for the stated group size. For the cells used here, that integer is unique, with one exception: in the 113-subject group, the ratio 0.4 to 1.0 count (56 or 57) is fixed to 56 by the requirement that the three counts sum to 113. The reconstructed counts were not chosen to produce a particular p-value. The kernel returned no percentage or margin anomalies for any check.

As a consistency test on the reconstruction, the unadjusted odds ratios in printed Table 3 reproduce from the same counts. For ratio <0.4 against >1.0, the odds ratio is 2.93 with a Woolf 95 percent interval of 1.04 to 8.24, against printed 2.9 (1.0, 8.2). For ratio 0.4 to 1.0 against >1.0, the odds ratio is 1.30 with an interval of 0.46 to 3.67, against printed 1.3 (0.46, 3.7). These are derived values and were not counted as checks, because the odds-ratio intervals carry no printed p-value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram lists the four contingency checks with their printed and recomputed p-values. The counterfactual question for each check is which count change would have moved the p-value across the printed value. Because the cell counts are fixed by the percentages, I tested the alternatives that stay within printed rounding. Shifting the 113-subject ratio 0.4 to 1.0 count to 57 breaks the sum to 113 and so is not admissible. Changing the 2 x 2 test from uncorrected chi-square to Yates moves the p-value from 0.0101 to 0.0166, which would round to 0.02. That alternative is a different test from the one the paper states, so the printed value is judged to match the stated test.

For the smoking-status comparison in Table 2 (printed p = 0.04), the counts that would reproduce the printed percentages are not unique, because the printed percentages imply denominators of 50 or 51 and 112 or 113. Across the integer reconstructions I could build, the recomputed chi-square p-value ranges from 0.0348 to 0.0502. That range spans the 0.05 threshold, so this comparison cannot be settled from the printed values. It is listed below and not counted.

## Falsification Checks & Alternative Explanations

For each check, the falsification question is whether a plausible alternative test, denominator, or count rule would produce a different answer. The printed p-values were compared against the uncorrected chi-square, the Yates-corrected chi-square, and Fisher's exact test where the table is 2 x 2. Chk-1, chk-3 and chk-4 match the uncorrected test. Chk-2 matches the uncorrected test and Fisher, but not Yates.

The main denominator alternative concerns Table 1's emphysema row, which is printed as 43, 25 and 21 percent. With the Table 1 group sizes (71, 84 and 35), no integer count gives 43 percent of 71 or 21 percent of 35. The printed percentages do reproduce with the emphysema-analysis denominators of 60, 75 and 29 (derived from Table 2), which the caption does not state. The mismatch therefore disappears under another plausible denominator, so it is not treated as a finding.

The reconstruction could in principle be wrong if the printed percentages were computed on different denominators from the printed group sizes. The corroborating odds ratios in Table 3, which reproduce from the same counts, argue against that explanation for the emphysema tables. I found no whole-row duplication in Tables 1 to 4, so no cloned-value finding was considered.

## Limitations & Scope of Verdict

The verdict is limited to four printed p-values that can be recomputed from contingency counts. It covers no adjusted odds ratio, no linear regression coefficient in Table 4, and no Cuzick trend test (printed p = 0.02), because none of these can be recomputed from printed summaries. The supplementary dataset was not retrieved, so no value was checked against raw data.

The verdict does not address the causal reading. The paper states that the study is cross-sectional and that it cannot determine whether a low ratio contributes to emphysema or emphysema lowers the ratio. This audit makes no inference on that question.

Each number in this report is labelled as printed (taken from the JATS text or tables), derived (computed in this audit from printed values), or reconstructed (a count inferred from a printed percentage and group size). No number was read from a figure image. Figure 1 was not used for any check.

## Discrepancies Noted But Not Counted

- Table 1, viral load above 50 copies per mL, CD4/CD8 above 1.0 group: printed 8.8 percent. With n = 35, 3 of 35 is 8.6 percent, which misses the printed value by 0.18 point, below the 0.2-point threshold.
- Table 1 and text, CD4/CD8 above 1.0 group (35 of 190 printed as 19 percent): 35 of 190 is 18.4 percent, which misses 19 percent by 0.08 point.
- Table 1, nadir CD4 below 200 in the ratio above 1.0 group: printed 32 percent. No integer count over 35 gives that value (31.4 percent for 11 of 35); the row's denominator is not printed.
- Table 2, never-smoker row in the emphysema group: printed 6.0 percent. With n = 51, 3 of 51 is 5.9 percent, a miss of 0.05 point; 3 of 50 gives 6.0 exactly.
- Table 2, airflow obstruction in the emphysema group: printed 44 percent. No integer count over 51 gives 44 percent, so the row's denominator is not printed.
- Table 2, smoking-status p-value (printed 0.04): not reproducible from a unique reconstruction, as described above. Recomputed values fall between 0.0348 and 0.0502.
- Sensitivity analysis, viral-load-suppressed subgroup (n = 105): no printed denominator in the paper reproduces this count from the printed 66 percent undetectable viral load (derived 124 of 189, or 65.6 percent).
- Table 4 and Table 3 typographic irregularities (for example "-12.%" in the FEV1 row and "(-12, 0.67)" in the DLCO row): single-cell typos, not counted.

## Unsure

I am unsure whether the reconstructed counts are an acceptable basis for a contingency check. They are the unique values that reproduce the printed percentages at the printed precision, and the odds ratios reproduce from them, but the paper does not print them. The four checks should be read with that caveat. I also cannot settle the smoking-status p-value, which is listed above and not counted.
