# Audit Report: Research Science in the Learning Gardens (SciLG): a study of students' motivation, achievement, and science identity in low-income middle schools

- Work ID: `educ-pmc6310407`
- Track: `education-policy`
- DOI: `10.1186/s40594-018-0104-9`
- PMCID: `PMC6310407`
- Journal: International Journal of STEM Education (2018), Williams, Brule, Kelley and Skinner

## Target Work & Canonical Source Anchors

The canonical source is the cached JATS full text for PMC6310407 (`pmc_pmc6310407`, source kind `jats_xml`, file `PMC6310407_fullText.xml`). The tables are native XML table elements, so every quotation in this audit is read from the XML table body. The study reports a longitudinal correlational analysis of 113 students from two Title I middle schools, with garden motivation measured in spring of sixth grade and four science outcomes measured in spring of sixth grade and in fall of seventh grade. The analysis uses full-information maximum likelihood (FIML) for missing data, and every regression controls for the spring science teacher.

The audit covers Table 3, which prints the standardized coefficient (beta), standard error (SE), t value and pairwise n for eight regressions, and the Results text that refers to it. Table 1 (descriptives and alphas) and Table 2 (inter-correlations) were examined but not entered as kernel rows; the reasons are given in the examination inventory and in the limitations section.

## Audited Claims & Verbatim Quotes

Claim 1 (Results, concurrent predictors). The text states that "motivational processes in the garden in the spring were significantly and positively connected with each of the four spring-term science outcomes (see Table 3)." Table 3 prints four positive spring coefficients, beta .65, .70, .29 and .59, each marked significant.

Claim 2 (Results, later predictors). The text states that garden experiences in spring of sixth grade "positively and significantly predicted all four science outcomes in the fall of seventh grade (see Table 3)." Table 3 prints four positive fall coefficients, beta .57, .56, .23 and .52.

Methods quote used for all eight checks: "Standardized regression coefficients are shown from regressions conducted in MPlus 6.0, using FIML to estimate missing data." This is the Table 3 footnote. It establishes that the coefficients are standardized and that the SE and t are from the same MPlus run.

## Deterministic Forensic Verification

Rows run: 8 kernel checks (`regression_consistency`, one per Table 3 row). Rows sealed: 8. Rows released: 0.

For each row the kernel compared the printed t with the printed beta divided by the printed SE, using two-decimal rounding bounds on beta and SE (`beta_decimals` = 2, `se_decimals` = 2). Derived t = beta / SE; printed t in parentheses.

- chk-1, engagement in science class, spring: derived 10.83 (printed 10.05). REPRODUCED_CLEAN.
- chk-2, science learning, spring: derived 11.67 (printed 10.98). REPRODUCED_CLEAN.
- chk-3, science grades, spring: derived 2.90 (printed 2.75). REPRODUCED_CLEAN.
- chk-4, science identity, spring: derived 7.38 (printed 7.76). REPRODUCED_CLEAN.
- chk-5, engagement in science class, fall: derived 5.70 (printed 5.60). REPRODUCED_CLEAN.
- chk-6, science learning, fall: derived 5.09 (printed 5.01). REPRODUCED_CLEAN.
- chk-7, science grades, fall: derived 2.09 (printed 2.12). REPRODUCED_CLEAN.
- chk-8, science identity, fall: derived 5.20 (printed 5.21). REPRODUCED_CLEAN.

Every printed t lies inside the window that the rounding of its beta and SE allows. The window is wide, because the SE is printed to two decimals. For example, the first row's SE of .06 admits any true SE from .055 to .065, so the admissible t runs from 9.92 to 11.91. The check therefore establishes arithmetic consistency at the precision the table permits. It does not discriminate finely between values.

The R-squared column was not entered. Each row has covariates, so R-squared cannot be recovered from beta alone. For the grades row in spring, beta .29 gives beta squared .084, against a printed .08, but that identity holds only without covariates, and the other rows (for example beta .65 with R-squared .61) show that covariates contribute, so no check was run on R-squared.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding windows for the printed t, derived from the printed beta and SE, each rounded to two decimals (derived values, not printed):

- Row 1: 9.92 to 11.91, printed 10.05. Printed value near the lower bound by 0.13.
- Row 2: 10.69 to 12.82, printed 10.98.
- Row 3: 2.71 to 3.11, printed 2.75. Printed value near the lower bound by 0.04. This row sits near a threshold.
- Row 4: 6.88 to 7.93, printed 7.76.
- Row 5: 5.38 to 6.05, printed 5.60.
- Row 6: 4.83 to 5.38, printed 5.01.
- Row 7: 1.96 to 2.24, printed 2.12. Printed value inside the window by 0.12 from the upper bound.
- Row 8: 4.90 to 5.53, printed 5.21.

Significance stars in Table 3 correspond to t thresholds at the sample sizes shown, under the usual t approximation. Row 3 (t 2.75, star **) requires two-sided p below .01, which holds at df near 100. Row 7 (t 2.12, star *) requires p below .05, which holds at df near 100. These star consistencies were derived by hand and are not sealed, because the degrees of freedom for each regression are not printed.

Table 2 correlations at n = 113 were also checked by hand against their printed stars. Derived two-sided p values: r = .22, p = .019 (printed *); r = .24, p = .011 (printed *); r = .31, p = .001 (printed **); r = .15, p = .113 (printed ns); r = .07, p = .461 (printed ns); r = -.02, p = .834 (printed ns). Each star agrees with its derived p. The matrix layout in the XML does not show which cells lie above or below the diagonal, so these correspondences were not entered as kernel rows.

## Falsification Checks & Alternative Explanations

Alternative 1, a different degree-of-freedom or reference distribution. Each check used only beta, SE and t, so no degree of freedom enters the arithmetic. The result would not change with a different residual df.

Alternative 2, covariates changing the coefficient. The coefficients are standardized partial coefficients from regressions that include the spring science teacher. The arithmetic relation between beta, SE and t holds for any regression coefficient, so the covariates do not affect the consistency test.

Alternative 3, a different SE rounding. Under SE rounding to one decimal, the rounding windows would be much wider and every row would pass trivially. The two-decimal reading is the one printed, so the bounds used are the strictest reasonable reading of the table.

Alternative 4, missing data. Pairwise n varies from 68 to 111 across rows, consistent with FIML on incomplete data. The check does not depend on the sample size except through the printed SE, so the variation in n does not alter the consistency result.

## Discrepancies Not Counted

No discrepancy beyond rounding was found in the Table 3 rows that were entered. Every printed t lies inside its derived window. Two rows are near a boundary: row 3 (science grades, spring) by 0.04 and row 1 (engagement, spring) by 0.13 on the lower side. These are reported here as near-threshold rows, not as discrepancies.

The text states that inter-correlations among garden self-system perceptions and engagement ranged from .58 to .75, and that correlations with teacher re-engagement ranged from .33 to .42. These ranges are in the Results text and are not reproduced in any printed table, so they could not be checked against a table value. They are noted here and were not entered.

The Table 1 alpha values are described in the text as "at least .90." All printed alphas are .90 or higher, so the statement agrees with the table.

## Limitations & Scope of Verdict

This verdict covers the internal arithmetic of the eight Table 3 coefficients, read from the JATS table body. It does not cover the R-squared values, the printed significance stars except as derived above, Table 1 descriptives and alphas, the Table 2 matrix as a whole, the inter-correlation ranges quoted in text, the supplementary Additional files 1 and 2, or the causal or longitudinal interpretation of the results. The two-decimal SE limits the discriminating power of each row, as stated above.

The source is the JATS full text. No raw survey data were available, so no check tests the analysis from data. The REPRODUCED_CLEAN verdict is limited to arithmetic consistency of the printed Table 3 values. It is not a statement that the paper is free of other issues.

Counts: 8 kernel rows run, 8 sealed, 0 released. Rows near a threshold: chk-3 (science grades, spring) and chk-1 (engagement, spring) on the lower side of their rounding windows.
