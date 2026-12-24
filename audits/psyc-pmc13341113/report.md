# Audit Report: Continuous developmental changes in word recognition and language learning across early childhood.

- Work ID: `psyc-pmc13341113`
- Track: `psych-behavior`
- DOI: `10.7554/elife.109636`
- PMCID: `PMC13341113`
- Journal: eLife

## Target Work & Canonical Source Anchors

The target is the eLife article by Frank, Marchman, Bergey, Boyce and Zettersten on developmental change in word recognition and language learning, PMCID PMC13341113, published 2026-07-07 according to the JATS metadata. The canonical source is the PMC JATS XML retrieved from the eutils efetch endpoint and hashed as recorded in the source snapshot (SHA-256 `9055f4f89949da8f734a37c57abb61fa915db745b862bed5cc13ee3e91083f09`). The article has 13 tables and 15 figures. This audit used the tables and the methods text. No figure image was read or measured, and no printed value was taken from a figure.

The main analysis pools 26 Peekbank datasets. Table 1 gives 2,555 subjects and 4,124 administrations as totals. The Results text describes data from 1,963 children. In the factor-analysis robustness text, the paper states that restricting to first administrations gives N = 1963 and that the full longitudinal data give N = 3553. The main text describes the three-factor model as having comparative fit index 0.98 and RMSEA 0.06, with a pointer to Appendix 11 for alternative factor structures.

## Audited Claims & Verbatim Quotes

Main text, on the three-factor model: "Fit statistics for this model were generally good (Comparative fit index: 0.98, RMSEA: 0.06); see Appendix 11, Alternative factor structures."

Methods, on estimation: "we used confirmatory factor analysis with full information maximum likelihood to find the best set of loadings."

Methods, on software: "We used lme4 to fit linear mixed-effects models, brms to fit non-linear growth models, and lavaan to fit structural equation models."

Appendix 10 text, on sample sizes: "N = 1963 instead of N = 3553."

Appendix 10 table, no-age longitudinal row: "No age, longitudinal 0.980 0.058 0.047 0.069 0.949 0.033 50,821 50,952."

Appendix 11 table, three-factor row: "Three-factor 6 46,346.69 46,475.43 91.96."

Appendix 7 table, coefficient rows: "log age -0.251 0.072 12.851 -3.515 0.004" and "linear age 0.132 0.078 13.232 1.697 0.113."

## Deterministic Forensic Verification

Kernel checks run: four. Sealed: four. Verdict: REPRODUCED_CLEAN, based on four nhst recomputations of printed p-values, all of which the kernel reproduces.

Appendix 7 table 2, log age row (sealed as chk-t7-logage-t-p). Printed t = -3.515, df = 12.851, p = 0.004. The recomputed two-sided p is 0.0039 (derived). Rounding bounds from the printed estimate (-0.251) and standard error (0.072) allow |t| between 3.455 and 3.518, so the printed 3.515 is consistent with rounding but sits near the upper bound.

Appendix 7 table 2, linear age row (sealed as chk-t7-linage-t-p). Printed t = 1.697, df = 13.232, p = 0.113. The recomputed two-sided p is 0.1131 (derived). Rounding bounds on t from the printed estimate and standard error are 1.675 to 1.710, which contain 1.697.

Appendix 11 table 1, vocabulary row (sealed as chk-t10-vocab-chisqdiff-p). Printed chi-square difference 55.05, df difference 2, p < 0.0001. The difference equals the printed chi-square values 147.01 minus 91.96, and the recomputed p is 1.1 x 10^-12 (derived). The other chi-square differences in the table (89.22, 49.14, 1.39) and the AIC differences also reproduce arithmetically. 

Appendix 11 table 1, one-factor row (sealed as chk-t10-onefactor-chisqdiff-p). Printed chi-square difference 1.39, df difference 1, p = 0.24. The recomputed p is 0.238 (derived).

Three-factor RMSEA (examined, not sealed). Appendix 11 table 1 prints chi-square 91.96 with df 6. With N = 3553 that gives an RMSEA of 0.0635 (derived), while Appendix 10 table 1 prints 0.058 for the no-age longitudinal model. The two rows cannot be treated as one fit. Their AIC values are 46,346.69 and 50,821. BIC minus AIC equals k(ln N - 2), and the three-factor model with means has k = 21 parameters (27 observed moments minus df 6). The Appendix 11 table 1 gap of 128.74 implies N of about 3,396 (derived). The Appendix 10 table 1 gap of 131 implies N between about 3,606 and 3,966 after rounding (derived). A check that takes chi-square from one row and RMSEA from the other would therefore not test a single model, so none was sealed.

Table 1 and Appendix 1 table 1, counts and percentages (checked by hand, not sealed). The 26 subject counts sum to 2,555 and the 26 administration counts sum to 4,124, both equal to the printed totals. The printed Pct trials column sums to 100.2 against a printed total of 100. With 26 values each carrying up to 0.05 of rounding, the tolerance is 1.3, so the difference is inside tolerance. The long-window and raw-RT trial counts in Appendix 1 table 1, divided by their column sums (54,611 and 20,183), reproduce all 52 printed percentages within 0.05. No kernel mode binds percentage-of-total columns from printed count rows, so these were not sealed.

Table 1 total row (inventoried, not sealed). The printed total mean age (25.38), total average trials (14.88) and total average RT trials (5.51) equal the unweighted means of the 26 dataset rows (25.381, 14.877 and 5.515). Subject-weighted or administration-weighted means differ (mean age 27.93 and 25.88). The paper does not state the weighting, so no weighted-mean conservation check was run. Average trials per administration equal Appendix 1 table 1 long-window trials divided by N admins for nine rows (for example row 14, 37.00), but the printed value is higher than that quotient for the other 17 rows (for example row 7 prints 5.89 against 4.01). The average-trials denominator is not stated and was not tested.

Not run or not testable. Appendix 5 table 1 (correlation matrix) was not checked for positive semidefiniteness. Appendix 6 tables 1 and 2 and Appendix 7 table 1 (AIC, BIC, log-likelihood) have no kernel mode. By hand, every AIC equals the printed REML criterion plus twice the parameter count implied by the residual df. Appendix 12 tables 1 and 2 report brms intervals, which are quantile intervals and cannot be tested from the printed estimate and error. Appendix 13 table 1 gives data-presence fractions with no denominator. Appendix 9 table 1 loadings were not checked against Appendix 5 table 1. The supplementary repository was not downloaded.

Rows near a threshold: Appendix 7 table 2 log age t (printed 3.515 against a consistent bound of 3.518); Appendix 1 table 1 RT rows 11 and 12 (deviation 0.047) and RT row 23 (deviation 0.046), all inside the 0.05 rounding tolerance.

Row count: four kernel checks run and four sealed (all nhst). Hand checks of Table 1 and Appendix 1 table 1 percentages covered 52 printed values in Appendix 1 table 1 and 26 in Table 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the open cross-table question. The Appendix 11 table 1 row gives RMSEA 0.0635 at N = 3553 and 0.0649 at the implied N of 3,396 (both derived). Appendix 10 table 1 prints 0.058. A chi-square of about 77.7 with df 6 and N = 3553 would reproduce 0.058 (derived). Appendix 10 prints no chi-square, so the Appendix 10 table 1 value cannot be recomputed from its own row.

Sensitivity of the sealed checks. For the log age row, t values over the printed rounding range at df 12.851 all give p that prints as 0.004. For the linear age row, the same holds for 0.113. For the one-factor row, chi-square differences from 1.385 to 1.395 give p from 0.2376 to 0.2393 (derived), which all print as 0.24. The vocabulary difference is far below its printed bound of 0.0001 under any rounding.

Values in this section are derived from printed chi-square, df and N, or printed directly. The implied sample sizes assume a mean structure, which full information maximum likelihood uses, and 21 free parameters. No value was read from a figure.

## Falsification Checks & Alternative Explanations

The main question is whether the Appendix 11 table 1 three-factor row and the Appendix 10 table 1 no-age longitudinal row describe one fit. The main text links the model with CFI 0.98 and RMSEA 0.06 to Appendix 11, and Appendix 11 refers to the three-factor model reported in the main text. That supports one model. The AIC values differ by 4,474.31, and the BIC minus AIC gaps imply different numbers of observations. That supports two fits, possibly on different versions of the data. The paper does not state the sample used for Appendix 11, so a matched comparison is not possible and no defect is claimed.

A second alternative is a scaled or robust chi-square. The paper does not mention one, and the printed values do not allow it to be tested.

The Appendix 11 table 1 RMSEA column has a documented meaning in standard software output. In a chi-square difference table it is the RMSEA of the difference test, the square root of (difference minus df difference) divided by (df difference times N). At N near 3,400 to 3,553 this gives 0.09 for the vocabulary row and 0.01 for the one-factor row (derived), which match the printed values. It is zero where the df difference is zero, which matches the speed and variability rows. The column is therefore consistent and is not a model RMSEA.

The chi-square differences, df differences and AIC differences in Appendix 11 table 1 reconcile with one another. These reconciliations do not depend on the open identity question.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the four sealed checks. It does not cover the cross-table AIC mismatch, the percentage columns checked by hand, or the tables that were not run. The printed tables give different AIC values for what the text treats as the same model. That is reported here for the reader to weigh and is not a sealed result.

The audit covered the printed tables and the methods text. It did not read the figures, the supplementary code repository or the underlying Peekbank data, and it did not refit any model. The paper's word-recognition claims were not tested beyond the coefficient rows sealed here, and this report makes no statement about them beyond those rows.
