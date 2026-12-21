# Audit Report: Stereotype Threat, Inquiring about Test Takers' Race and Gender, and Performance on Low-Stakes Tests in a Large-Scale Assessment. Research Report. ETS RR-15-02

- Work ID: `educ-ej1109678`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: ETS Research Report Series

## Target Work & Canonical Source Anchors

The target is ETS Research Report RR-15-02 (Stricker, Rock, and Bridgeman, June 2015), a report on math and reading scores from the Education Longitudinal Study of 2002 (ELS). The canonical source is the PDF cached from `https://files.eric.ed.gov/fulltext/EJ1109678.pdf` (`pdf_educ-ej1109678`, `oa_pdf`, SHA-256 `f3f05ca2d16d2b8a15b3ed93488bfd29b43e336719a993ab56b9c81d0330d2d3`), 14 PDF pages and about 4,560 words of extracted text.

The design compares each student's routing-test score with a second-stage test score taken after a questionnaire that asked about race and gender. The sample is about 8,260 Black and White sophomores from about 670 schools. Analyses were run separately for low-, middle-, and high-difficulty second-stage tests, with gender, race, and domain identification (DI) as between-subjects factors. Table 1 gives cell Ns, Table 2 gives math F tests, and Table 3 gives reading F tests. Each F test has one numerator degree of freedom, and the error degrees of freedom are printed in the table notes (602, 620, and 526 for math; 431, 633, and 594 for reading). The paper states that regressions used robust standard errors clustered by school.

## Audited Claims & Verbatim Quotes

The audited claims are the printed F, p, and error-df triples in Tables 2 and 3, and the prose sentences that cite them. Verbatim sources were extracted with `desk.py quote`. Selected sources:

- Table 2, page 6: "Pretest-posttest (P-P) × Race 5.58 .018 .009 11.39 .001 .018 6.00 .015 .011"
- Table 2 notes, page 6: "602, 620, and 526 for the error terms for the low-, middle-, and high-difficulty groups"
- Table 3, page 9: "P-P × Gender 1.86 .173 .004 45.65 <.001 .067 7.69 .006 .013"
- Table 3 notes, page 9: "431, 633, and 594 for the error terms"
- Prose, page 6: "Once more, race was the only significant interaction (F = 6.00, p = .015"
- Methods, page 3: "Regression analyses with robust standard errors that adjusted for clustering of students within schools"

Eight printed F tests were sealed as checks `chk-1` through `chk-8`: the math pretest-posttest by race effects at low, middle, and high difficulty (chk-1, chk-3, chk-4); the math pretest-posttest by gender effect at low difficulty (chk-2); the reading pretest-posttest by gender effect at middle and high difficulty (chk-5, chk-8); and the reading race-by-gender and three-way interactions at low difficulty (chk-6, chk-7). Every number in this report is either printed in the paper (F, p, df, N, schools), derived by my own computation (recomputed p-values, rounding ranges, cell sums, and partial eta-squared), or stated in the prose. No value was read off a figure image.

## Deterministic Forensic Verification

Rows run: 42 of 42 printed F tests in Tables 2 and 3 (21 math, 21 reading) were recomputed with the F survival function, 1 numerator df, and the printed error df. For each row the printed F, at two-decimal precision, was given a rounding range of plus or minus 0.005, and the recomputed p-values over that range were compared with the printed p. All 42 rows agree with the printed p within the kernel's half-unit tolerance on p (plus or minus 0.0005). Two rows sit near a three-decimal rounding edge and are noted here rather than sealed as exact reproductions. For chk-1 (F = 5.58, df 602), the printed .018 requires the unrounded F to be at least about 5.5785, so the printed value is reproduced only in the upper part of the F range. For chk-6 (F = 6.79, df 431), the printed .010 requires the recomputed p to be at least .0095, which needs the unrounded F to be at most about 6.787; the recomputed p-value for F = 6.79 is 0.00948, which rounds to .009. Both differences are within the kernel's half-unit p tolerance and neither changes a significance decision. The two printed "<.001" values are in the reading-middle (gender) and reading-high (DI) rows, and the recomputation gives p below .00001 and below .0001 respectively. I also recomputed the partial eta-squared values as F/(F + error df) for all 42 rows; each agrees with the printed three-decimal value.

Rows sealed: 8 of 42, as `nhst` checks (`test_type` f, `df1` 1, `df2` as printed, `stat_decimals` 2, `p_decimals` 3, two-sided). Every sealed check passed the kernel and carries `REPRODUCED_CLEAN`. Recomputed values and rounding ranges for the sealed rows:

| Check | Table row | F | Printed p | Error df | Recomputed p | p range from F ± 0.005 |
|---|---|---|---|---|---|---|
| chk-1 | Math low, P-P × Race | 5.58 | .018 | 602 | 0.01848 | 0.01843 to 0.01854 |
| chk-2 | Math low, P-P × Gender | 9.37 | .002 | 602 | 0.00230 | 0.00230 to 0.00231 |
| chk-3 | Math middle, P-P × Race | 11.39 | .001 | 620 | 0.00078 | 0.00078 to 0.00079 |
| chk-4 | Math high, P-P × Race | 6.00 | .015 | 526 | 0.01463 | 0.01459 to 0.01467 |
| chk-5 | Reading middle, P-P × Gender | 45.65 | <.001 | 633 | below 0.00001 | below 0.00001 |
| chk-6 | Reading low, P-P × Race × Gender | 6.79 | .010 | 431 | 0.00948 | 0.00946 to 0.00951 |
| chk-7 | Reading low, P-P × Ethnicity × Gender × DI | 7.30 | .007 | 431 | 0.00717 | 0.00715 to 0.00719 |
| chk-8 | Reading high, P-P × Gender | 7.69 | .006 | 594 | 0.00573 | 0.00571 to 0.00574 |

Table 1 count sums were checked by adding cells. The math-low, math-middle, reading-low, and reading-high totals match the cell sums exactly (2,830; 3,300; 1,120; 3,330). Three sums differ from the printed figures by 10 or 20: the math-high cells sum to 2,150 against a printed 2,130; the reading-middle cells sum to 3,820 against a printed 3,810; and the math-group White young men cells sum to 3,360 against 3,340 in the Sample paragraph. The paper's footnote states that each N is rounded to the nearest 10. With eight cells in the math-high column, the rounding bound on the cell sum is plus or minus 40, which contains the printed total. Table 1 prints no percentages, so none of these is a denominator check that could be substantive; they are listed below and not counted.

Sibling-row review: each sealed row was checked alongside the other rows in its own table. The other reading-low and reading-high rows that the prose does not discuss are consistent with their printed p-values, so the decision to seal the eight rows above does not depend on which rows the prose emphasizes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a direct recomputation. A printed F with 1 numerator df and a printed error df fixes a p-value. The sensitivity question is how far the printed F or error df would have to move to change the printed p.

For the eight sealed checks, moving the F value across its full printed rounding range of plus or minus 0.005 changes the recomputed p-value by at most about 0.00006 for chk-1 through chk-4 and by less than 0.00003 for the reading checks chk-5 through chk-8. Moving the error df by plus or minus 10 changes the recomputed p-value by at most one unit in the fifth decimal place for every sealed check; for chk-1 the value is 0.01849 at df 592 and 0.01848 at df 612. These results come from my own computation. The printed p-values are therefore insensitive to the df alternatives examined.

The two rows that sit near a rounding edge show the largest sensitivity. For chk-1, the printed .018 is reproduced only if the unrounded F is at least about 5.5785. For chk-6, the printed .010 is reproduced only if the unrounded F is at most about 6.787. A printed F that drifted outside these sub-ranges would print a different third decimal of p, but no such drift is required by the printed values, and neither row changes a significance decision.

No "would be flagged" threshold is asserted. Under the kernel's rule that a row flags only when the derived and printed values differ by more than the half-unit tolerance, all eight sealed checks pass, so there is no flagged row to describe.

## Falsification Checks & Alternative Explanations

For each sealed check, the falsification field is the paper's methods sentence: "Regression analyses with robust standard errors that adjusted for clustering of students within schools." The alternative explanations considered were:

1. A different error df than the table note prints. Checked with df shifted by plus or minus 5 and plus or minus 10; the recomputed p-values do not change at the printed precision for any sealed check.
2. A different tail count. The paper reports unsigned F tests, so one-tailed interpretation does not apply to F, and none was used.
3. A different F rounding convention, such as truncation. Under truncation the true F lies up to 0.01 above the printed value; a shift of 0.01 in F moves the recomputed p-value by about 0.0002 for chk-1 through chk-4 and by about 0.00005 for the reading checks, which keeps every sealed check inside the kernel's half-unit p tolerance. Under truncation chk-1 would still print .018 and chk-6 would still print .010 only within the edge ranges noted above.

Discrepancies seen and not counted (no kernel check type in this repo tests text counts against table rows, and none of the items below is a kernel-failing p-value):

- Text count of significant interactions. Reading low-difficulty says "Two interactions were significant." Table 3 shows three rows below .05 in that column: P-P × DI (F = 8.07, p = .005), P-P × Race × Gender (F = 6.79, p = .010), and the three-way interaction (F = 7.30, p = .007). The DI row is not discussed.
- Reading middle-difficulty says "One interaction was significant: gender." Table 3 also shows P-P × DI at F = 6.79, p = .009.
- Reading high-difficulty says "Three interactions were significant" and names gender and gender × DI. The third significant row in that column is the DI term (F = 19.70, p < .001), which is not named.
- Table 3 labels the rows "Ethnicity" where Table 2 and the prose say "race."
- Typesetting: "p .001" lacks an operator in the high-difficulty reading simple effect for White young men (F = 36.48); "p < .348" should read p = .348 for young women's simple effect (F = .88); the OCR form "p = <.00 l" for <.001 appears in the middle-difficulty reading text.
- Simple-effect partial eta-squared values in the prose. The paper does not print the df for simple effects, so these were not recomputed as nhst checks. Several imply an error df different from the table's error df for the same group. For example, the reading low-difficulty DI-split effects for young men (F = 8.70, printed 2p = .014) and for White young men (F = 36.48, printed 2p = .057) imply error df of about 591 to 636 and about 598 to 609, not 431. The p-values for these effects are consistent with the printed F values at any df in those ranges, so no significance decision is affected.
- Table 1 count-sum gaps of 10 to 20 (listed above under Deterministic Forensic Verification). The paper attributes these to rounding to the nearest 10.

Alternative explanation for the text-count items: the text may restrict "significant" to the interactions it chooses to analyze, rather than to every row. This cannot be confirmed from the paper alone.

## Limitations & Scope of Verdict

The verdict covers only what the printed numbers allow me to recompute: 42 printed F tests with their printed p-values and error df, the partial eta-squared values printed beside them, and the Table 1 count sums. The verdict does not cover the underlying ELS microdata, the multiple-imputation procedure for domain-identification items, the means and standard deviations behind the prose (for example M = -.38 and M = -.53), or the figures, which were not digitized. The routing-test and second-stage-test analyses are not independently replicable from the printed numbers because the paper does not print covariance or correlation terms between pretest and posttest, so the sealed checks test only the F-to-p mapping for the printed statistics.

Eight checks were sealed, which meets the two-check minimum for REPRODUCED_CLEAN. The verdict is a statement about printed-number consistency only. It is not a statement about whether stereotype threat occurred, which the paper itself describes as tenuous.
