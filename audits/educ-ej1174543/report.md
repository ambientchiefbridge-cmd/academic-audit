# Audit Report: Early Childhood General and Special Educators: An Examination of Similarities and Differences in Beliefs, Knowledge, and Practice

- Work ID: `educ-ej1174543`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Journal of Teacher Education

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1174543` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1174543.pdf` (SHA-256: `c0e88c7d60f45b08928998e812a545206f6128856baa9c7bfe0da500a818b323`)

The target paper is a 2018 cross-sectional comparison of educators in preschool classrooms, published in Journal of Teacher Education (69(3), 263-277 per the page header). It compares 147 early childhood general educators (ECEs) with 78 early childhood special educators (ECSEs), as printed in the Table 1 header. Table 1 reports descriptive statistics and between-group comparisons on the PDF page 5. The Results text on PDF page 7 prints chi-square and t statistics. The paper also reports a correlation matrix (Table 2) and structural equation models (Figure 1). Those were not recomputed here. The cached PDF has 15 pages and about 11,900 words, and its hash matches the anchor above.

## Audited Claims & Verbatim Quotes

Two printed group comparisons were audited as sealed checks. Each binds a count table printed in Table 1 to the chi-square statistic and p-value printed in the Results text.

1. Race, White/Caucasian versus other race/ethnicity, ECE versus ECSE. Table 1 prints ECE 102 White and 43 other (n = 145), and ECSE 77 White and 1 other (n = 78). The Results text prints chi-square 25.78 with N = 223 and p < .001 (`chk-1`).
2. Education-related degree, ECE versus ECSE. Table 1 prints ECE 105 of 143 and ECSE 68 of 77. The Results text prints chi-square 6.60 with N = 220 and p = .010 (`chk-2`).

The Table 1 note states that between-group differences were examined with t tests for continuous variables and chi-square tests for categorical variables. That sentence is the methods quote for both checks. Other printed statistics are listed under the falsification section below.

## Deterministic Forensic Verification

Rows run: 2 kernel checks, both `contingency`. Rows sealed: 2. Both returned REPRODUCED_CLEAN.

`chk-1` (race). The 2 by 2 table has row totals 145 and 78 and column totals 179 and 44, so N = 223. The recomputed Pearson chi-square without continuity correction is 25.78 (kernel value 25.7796), with p = 3.8e-07. The printed value 25.78 lies inside its rounding interval, and the printed p-decision holds. The four printed percentages reproduce to the nearest integer from their counts and denominators: 102/145 = 70.3, 43/145 = 29.7, 77/78 = 98.7, and 1/78 = 1.3. The Yates-corrected variant gives chi-square 24.02 and p = 9.5e-07, so the printed p-decision holds under both variants.

`chk-2` (degree). The table has row totals 143 and 77, so N = 220. The recomputed uncorrected chi-square is 6.60 (kernel value 6.601), with p = 0.0102, which rounds to the printed .010. The printed percentages reproduce: 105/143 = 73.4 and 68/77 = 88.3. The Yates-corrected variant gives chi-square 5.74 and p = 0.0165, which does not round to the printed .010. The printed p therefore matches only the uncorrected Pearson test. The paper does not name the variant, so this check assumes the uncorrected test.

Table 1 percentages. I checked all 16 printed percentages in Table 1 against their counts and denominators. Fifteen reproduce to the nearest integer. The exception is the ECE "Less than a BA" cell, printed as 52 where 70/133 = 52.6. The three printed values in that column sum to 99. This pattern looks like printed truncation, so it is listed here and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sealed checks. Each takes counts printed in Table 1, recomputes a chi-square with no continuity correction, and compares the result with the statistic and p-value printed in the Results text. Rounding sensitivity: the kernel value 25.7796 lies inside the interval for a printed 25.78, and 6.601 lies inside the interval for a printed 6.60. The recomputed values are derived from printed counts, and the printed statistics are read from the text. No value was read off a figure image.

Education split (N = 205), reviewer recomputation. The printed chi-square is 66.90 with df printed as 1. Table 1 prints three education categories (less than a BA 70 and 4; BA 27 and 6; more than a BA 36 and 62). The uncorrected Pearson chi-square on that 2 by 3 table is 66.90 (66.899, df 2, p = 3.0e-15), which matches the printed statistic. A 2 by 2 collapse (more than a BA versus not) gives 65.26, which does not. The printed df of 1 does not match the 2 by 3 table's df of 2; the p-decision is unchanged under either df. This row was not sealed.

Discrepancies I did not count. Each of the two chi-square values below has a printed p-decision that still holds under the recomputed value.

- Publicly funded (N = 225 printed). The printed chi-square is 14.65. Table 1 row totals are 145 and 78, so N = 223, and the counts of 115 of 145 and 76 of 78 give 13.56 uncorrected (p = 0.00023) and 12.12 with Yates. Scaling the uncorrected value to N = 225 gives 13.68. The printed N does not match the printed row totals.
- NAEYC accreditation (N = 220). The printed chi-square is 17.89. Counts of 51 of 144 ECE and 8 of 76 ECSE give 15.70 uncorrected (p = 7.4e-05) and 14.46 with Yates.

Seven printed t statistics were recomputed from the Table 1 means, SDs, and n values, using the pooled variance. The printed df equals n1 + n2 - 2 in every case, which indicates the pooled variant. Each printed value was compared with the range implied by two-decimal rounding of the means and SDs.

- DAP basic skills, printed t = 2.64 (df 217). Pooled t = 2.67, range 2.53 to 2.82. Inside the range.
- Modernity, printed t = 2.22 (df 221). Pooled t = 2.19, range 2.04 to 2.34. Inside the range.
- Emotional support, printed t = -2.50 (df 221). Pooled t = -2.50, range -2.37 to -2.62. Inside the range.
- Classroom organization, printed t = -2.36 (df 223). Pooled t = -2.51, range -2.39 to -2.64. The printed value lies 0.03 outside. Not counted: the printed significance decision is unchanged.
- Disciplinary content knowledge, printed t = -5.15 (df 213). Pooled t = -5.04, range -5.00 to -5.07. The printed value lies 0.08 outside. Not counted: the printed significance decision is unchanged.
- Early childhood knowledge, printed t = -5.48 (df 214). Pooled t = -5.30, range -5.26 to -5.33. The printed value lies 0.15 outside. Not counted: the printed significance decision is unchanged.
- Knowledge in practice, printed t = -4.96 (df 220). Pooled t = -4.57, range -4.56 to -4.59. The printed value lies 0.37 outside. Not sealed. No kernel check recomputes a two-sample t from summary means, and the printed p (below .001) is unchanged. Not counted: the printed significance decision is unchanged.

Welch-variant values do not reproduce the printed values either (for example, -4.65 for knowledge in practice and -5.48 for disciplinary content knowledge), and the printed df does not match the Welch df, so the pooled variant is the stated one.

Sample-size note. The Table 1 note says that n values are complete-case counts and that descriptive variables were not imputed. The Results text says the SEM analyses used ten multiply imputed datasets. The checks here use the printed complete-case counts only.

## Falsification Checks & Alternative Explanations

The two sealed checks were tested under the benign alternatives the paper leaves open. For `chk-1`, both the uncorrected and Yates chi-square variants reproduce the printed p-decision, so the check passes under either. For `chk-2`, only the uncorrected variant reproduces the printed p, so the pass is recorded with the uncorrected assumption stated.

The printed chi-square values in the Results text that were not counted (publicly funded, NAEYC) do not change any printed significance decision under any variant tested here. They are recorded as discrepancies only.

The printed Table 1 percentages reproduce under the printed denominators. One alternative denominator was also tested for the sentence "Sixty percent (n = 131) of educators had at least a bachelor's degree." The count 131 over 205 gives 63.9 percent, over 225 gives 58.2 percent, and over 220 gives 59.5 percent, which rounds to 60. The paper does not name a denominator, and the 220 denominator matches the degree-in-education sample. This statement is therefore not counted.

Possible explanations for the printed t values that did not reproduce include imputed data in some analyses, an unstated Welch or variant test, or a different sample for the comparison. The paper does not state any of these. None of the variants tested here reproduces the four rows outside the rounding interval, so those rows remain open for review.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers two sealed checks on Table 1 counts. It does not extend to the Table 2 correlations, the SEM paths and fit indices in Figure 1, the CLASS reliability coefficients, or any Discussion claim. Those were not run, and no statement about them is made here.

The verdict also carries three limits. First, `chk-2` depends on the uncorrected chi-square, which the paper does not name. The printed race statistic in `chk-1` (25.78) and the printed education statistic (66.90) also match only the uncorrected variant (Yates gives 24.02 for race), so the paper's printed statistics point to that variant. Second, four of seven printed t statistics and two of five printed chi-square statistics did not reproduce within rounding from the printed summaries. Their printed significance decisions are unchanged, so under the audit rules they were listed and not counted. Third, one of those t statistics (knowledge in practice) lies well outside its rounding interval and was not sealed because the kernel has no two-sample summary-statistic check. The difference does not change the printed significance decision, and the Table 1 note states that the printed n values are complete-case counts while other analyses used imputed data, so it is not counted. Rows run: 2 kernel rows sealed, 10 printed t and chi-square statistics recomputed by hand and not sealed, and 16 printed Table 1 percentages checked. Rows near a threshold: classroom organization (0.03 outside), disciplinary content knowledge (0.08 outside), and early childhood knowledge (0.15 outside).
