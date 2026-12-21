# Audit Report: Implications of Designing Instructional Video Using Cognitive Theory of Multimedia Learning

- Work ID: `educ-ej1047003`
- Track: `education-policy`
- Author: Mohamed Ibrahim (Arkansas Tech University, per the PDF title block)
- Journal: Critical Questions in Education (ISSN 2327-3607), published 2012 per the work metadata
- Source: open-access PDF from ERIC, `https://files.eric.ed.gov/fulltext/EJ1047003.pdf` (SHA-256: `268876a2e7b7d0082c42584bf3d7f273c23e831250fe23fe2a4e950f1e2f9f84`)

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1047003` (`oa_pdf`): the ERIC full-text PDF, 22 pages, about 12,148 words, cached at the path recorded in the snapshot.

The article is a quasi-experimental, between-subjects study. It compares an instructional video built on a three-principle multimedia design model, called the SSW model in the paper, with a no-SSW version. The participants are 226 undergraduates in an introductory entomology course at a Midwestern university. The text states 110 students in the SSW group and 116 in the no-SSW group, and that each group was an intact course section. Learning was measured by four outcomes: perceived video difficulty, overall knowledge, retention, transfer, and structural knowledge. Prior knowledge is stated to have been included as a covariate in all analyses. The PDF contains no abstract, no table and no figure. Every statistic audited here is printed in running text on pages 12 to 14.

## Audited Claims & Verbatim Quotes

The audited claims are the printed F statistics and p-values for the group comparisons, and the printed MANCOVA result. Each quotation below was located with `desk.py quote` from the PDF text.

- MANCOVA main effect (page 13): "Wilks' Lambda = .84, F(1,223) = 8.345; p< .01, eta squared =. 16".
- Overall knowledge (page 14): "statistically significant, F(1, 223) = 7.235, p= .008)".
- Retention test (page 14): "statistically significant, F(1, 223) = 7.477, p= .007)".
- Knowledge transfer test (page 14): "statistically significant F(1, 223) = 19.506, p<.001)".
- Structural knowledge test (page 14): "statistically significant, F(1, 223) = 14.614, p<.001)".
- Analysis method (page 12): "Learners' prior knowledge was included in all statistical analyses as covariates".
- Sample (page 12): "There were 110 students in the SSW model group and 116 students in the no -SSW group" and "Males totaled 132 (58.4 percent) and females 94 (41.6 percent)".

## Deterministic Forensic Verification

Rows run: 5 printed F and p pairs, 5 printed eta-squared values, 1 printed Wilks' Lambda, 3 unadjusted group-mean F values derived from printed means, SDs and group sizes, and 4 count and percentage statements. Rows sealed as `nhst` checks (test type F, with printed numerator and denominator df, F(1, 223)): 5 of 5 F and p pairs.

Each sealed check recomputes the two-sided p-value of F(1, 223) with the F distribution. The printed F is used at three decimals, and the rounding interval is the range of p-values produced by plus or minus half a unit in the third decimal of F. All of these values are derived by the desk kernel. The F, df and p values are printed.

| Check | Printed F(1, 223) | Printed p | Recomputed p | Result |
|---|---|---|---|---|
| Overall knowledge (chk-1) | 7.235 | .008 | 0.00769 | reproduces |
| Retention (chk-2) | 7.477 | .007 | 0.00675 | reproduces |
| Knowledge transfer (chk-3) | 19.506 | < .001 | 0.000016 | reproduces |
| Structural knowledge (chk-4) | 14.614 | < .001 | 0.000171 | reproduces |
| MANCOVA main effect (chk-5) | 8.345 | < .01 | 0.00425 | reproduces |

Sealed checks: 5. Substantive checks therefore number 5, which exceeds the 2 required for REPRODUCED_CLEAN. Each sealed check uses the same method-level statement about covariates, quoted under `methods_quote`.

Rows run but not sealed, with reasons:
- Eta-squared values. Each printed value reproduces as F divided by (F + 223) to its printed decimals: 0.0314 (printed .031), 0.0324 (.032), 0.0804 (.080), and 0.0615 (.062). No kernel check type handles eta squared, so these are recorded only.
- Wilks' Lambda. The printed Lambda of .84 does not convert to the printed F(1, 223) = 8.345. Under a one-hypothesis-df reading the Lambda implies F(1, 223) of about 42.5. Under a four-outcome reading (the paper lists four outcomes) the exact transform gives F(4, 220) of about 10.5. Neither reading gives the printed value, and the paper does not state the number of outcomes or the transform. No Wilks check type exists in the kernel, so this is recorded as inconclusive.
- Unadjusted group-mean F values. Using the printed means, SDs and group sizes (110 and 116), the unadjusted F values are 8.509 for retention, 20.419 for transfer and 15.714 for structural knowledge. The printed values are 7.477, 19.506 and 14.614. The paper states that prior knowledge was used as a covariate, and it does not say whether the printed means are adjusted, so the gap is not counted.
- Count and percentage statements. 110 + 116 = 226 and 132 + 94 = 226. 132 / 226 = 58.41 percent and 94 / 226 = 41.59 percent, which reproduce the printed 58.4 and 41.6 percent. These are text counts, not a table, and are not counted as substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five sealed rows reproduce at the printed precision with df of 1 and 223. The significance decision for each matches the printed decision: each printed p is below .05, and each recomputed p is also below .05.

Counterfactual values that would have changed the reproduction: a df2 of 222 or 221 would imply two or three covariates, not one. Under the one-covariate reading that the printed df supports, df2 = 223. The paper says "covariates" in the plural and does not name them, so the reading that one covariate was used is an assumption, and the sealed checks are conditional on it only in the sense that the printed df is taken as given. No value was changed to make a check pass.

Derived versus printed values: the F, df and p values, the eta-squared values, the means, SDs and group sizes are printed. The recomputed p-values, the eta-squared quotients, the unadjusted F values and the implied Wilks F values are derived. No value was read from a figure, because the PDF has no figures.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, covariate adjustment. The gap between the unadjusted and printed group-comparison F values is consistent with the covariate adjustment the paper describes. The paper does not state whether the printed means are adjusted or unadjusted, so the printed F values are taken as the paper's own adjusted tests and the gap is not treated as a finding.

Alternative explanation 2, degrees of freedom. The printed df of 223 equals 226 minus 2 groups minus 1 covariate. If the study used more than one covariate in each test, the printed df would not match. The paper does not name the covariates, so this is recorded as an open question and not as a mismatch.

Alternative explanation 3, multivariate reading. The MANCOVA result reports a Wilks' Lambda with a univariate-style df. The printed F(1, 223) reproduces as a p-value, so the significance decision is unchanged. The statistic-level inconsistency with Lambda is recorded as inconclusive, because the number of outcomes and the transform are not stated. Under either standard reading the implied F does not match the printed F, and this is reported without being counted.

Alternative explanation 4, eta squared. The printed eta-squared values match F divided by (F + df error) for the four univariate tests. For the MANCOVA row the printed value of .16 equals 1 minus the Lambda of .84, which is a multivariate effect size rather than the univariate quotient. This is consistent with the paper's own definition and is not a discrepancy.

Prior scrutiny and citation integrity. No retraction, correction, or external scrutiny was surfaced by the precheck. The precheck counted 25 unquoted analytical candidates, which are narrative passages rather than statistics, and no reference-level integrity check was run for this work.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, based on 5 sealed `nhst` checks in which each printed F(1, 223) and p-value pair reproduces at its printed precision. The verdict does not assess the study design, the instructional materials, the measurement instruments, or whether the SSW model causes the reported differences. The paper states that the design is quasi-experimental, and that bears on the strength of any causal reading. Those points are outside a deterministic recomputation and are not assessed.

The audit used only the ERIC PDF. The paper contains no abstract, table, figure or supplement, so the table and supplement roles are recorded as untested with reasons. The Wilks' Lambda inconsistency is recorded as inconclusive and is not counted. The verdict makes no statement about which Lambda or F value the authors intended, and it does not resolve the number of outcomes or the transform used for the MANCOVA.
