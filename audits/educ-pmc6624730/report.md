# Audit Report: Understanding the Relationship Between Grit and Foreign Language Performance Among Middle School Students: The Roles of Foreign Language Enjoyment and Classroom Environment

- Work ID: `educ-pmc6624730`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.01508`
- PMCID: `PMC6624730`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a survey study of 832 middle school students in China, published in Frontiers in Psychology in 2019. It tests whether grit predicts foreign language performance (FLP), with foreign language enjoyment (FLE) as a mediator and classroom environment (CE) as a moderator. The analysis is correlation (Table 1) and three regression equations with a moderated mediation and simple-slope tests (Table 2 and the Results). The canonical source is the cached PMC full-text XML for PMC6624730. No supplementary file is listed in the source, and none was downloaded. Figures were not used in any check. The Results give a bootstrap interval for the indirect effect of 0.12 to 0.26, which is printed without a point estimate and was not recomputed.

## Audited Claims & Verbatim Quotes

- Sample and method: "Participants in this study were 832 middle school students aged 11-16 years (M = 13.27; SD = 1.01); 463 were female, and 369 were male."
- Analysis: "Correlation and regression analyses were used to evaluate the relationship between grit, FLE, CE, and FLP. All analyses were conducted using SPSS 22.0."
- Table 1 footnote: "Age and gender were considered as control variables. ∗∗∗ p < 0.001; * p < 0.05."
- Table 2 footnote: "∗∗∗ p < 0.001; ∗∗ p < 0.01; * p < 0.05."
- CE effects (Results): "CE can also significantly and positively predict FLP and FLE (β = 0.32, p < 0.001; β = 0.20, p < 0.001)."
- Simple slopes (Results): "simple slope = 0.62, t = 13.34, P < 0.001 ... (simple slope = 0.29, t = 5.43, P > 0.05)"; "simple slope = 0.28, t = 5.31, P < 0.001 ... (simple slope = 0.11, t = 1.72, P < 0.01)".

## Deterministic Forensic Verification

Rows run: 12 Table 1 correlations and 9 Table 2 coefficients with printed stars, the two CE betas in the Results against Table 2, and the four simple-slope statements in the Results. The Table 1 gender mean was checked by hand. Checks sealed: 27. Of these, 22 are REPRODUCED_CLEAN and 5 are discrepancies: two star levels (Table 1 gender with CE; Table 2 Equation 2 gender), two simple-slope significance statements (low-CE FLE and low-CE FLP), and one text-versus-table beta (CE on FLE).

Each correlation check uses the printed r, N = 832 (df = 830, bound as 832 minus the constant 2) and the printed footnote threshold, recomputed two-tailed. Each coefficient and simple-slope check uses the printed t and the footnote or text threshold, with the normal reference described under falsification checks. Equation 3 is listed for FLE only, because its gender t repeats the Equation 1 pair.

Star levels that fail (recomputed two-tailed p):

| Statistic | Printed | Recomputed p | Level implied by the printed value |
|---|---|---|---|
| Table 1, Gender with CE, r = 0.12 | one star (0.001 to 0.05 under the Table 1 footnote) | 0.00052 | three stars (p < 0.001) |
| Table 2, Equation 2, Gender, t = 3.51 | two stars (0.001 to 0.01) | 0.00047 | three stars (p < 0.001) |
| Results, low-CE FLE slope, t = 5.43 | P > 0.05 | 0.0000000741 | p < 0.0001, significant |
| Results, low-CE FLP slope, t = 1.72 | P < 0.01 | 0.086 | not significant at 0.05 |

Text against table. The Results print CE's beta on FLE as 0.20. Table 2 Equation 2 prints 0.22 for the same term. The gap is 0.02, larger than the 0.01 matched tolerance. The Results print CE's beta on FLP as 0.32, and Table 2 Equation 1 prints 0.31; that gap of 0.01 is within tolerance and was sealed as consistent.

Values are printed (counts, t, r, betas, stars, thresholds, N) or derived (recomputed p values, degrees of freedom, the gender mean 1.5565). None were read from a figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two low-CE simple slopes the printed statement and the printed t point in opposite directions. The FLE slope (t = 5.43) recomputes to p = 7.4 x 10^-8 at df 826, far below 0.05 under either tail convention. The FLP slope (t = 1.72) recomputes to p = 0.086 two-tailed or 0.043 one-tailed. The one-tailed value is below 0.05 but not below 0.01, so the printed P < 0.01 is not supported under either convention. At df 826 the two-tailed critical values are 1.96 (p = 0.05), 2.59 (p = 0.01) and 3.30 (p = 0.001). The printed P > 0.05 on the FLE slope needs a t below 1.96, but the printed t is 5.43, above 3.30. The printed P < 0.01 on the FLP slope needs a t above 2.59, but the printed t is 1.72. In each case the printed label and the printed statistic cannot both stand. Exchanging the two labels would fit both t values (P < 0.01 for t = 5.43 and P > 0.05 for t = 1.72), which suggests a swap, but the paper does not say so.

For the two star levels, the recomputed p values sit a full star level away from the printed label under either tail convention. Table 1 defines only one star (p < 0.05) and three stars (p < 0.001), so a single star there means 0.001 to 0.05, which at this df needs a t between 1.96 and 3.30; the gender-CE correlation (r = 0.12, t = 3.48, p = 0.00052 two-tailed, 0.00026 one-tailed) would need three stars. A double star means 0.001 to 0.01, which needs a t between 2.59 and 3.30; the Equation 2 gender coefficient (t = 3.51, p = 0.00047, 0.00024) would need three stars rather than two.

For the text-table gap, the printed Table 2 value 0.22 cannot round to the printed text value 0.20 under any rounding rule at two decimals. The only other reading is a different model term or a different equation, and the sentence names neither, so no alternative was accepted. The sensitivity result is therefore a single gap of 0.02.

## Falsification Checks & Alternative Explanations

- Degrees of freedom. Table 2 lists every model term, and the sample is kept at N = 832 by full-information maximum likelihood imputation, so df = 826 (or 825 with FLE) is the only df the paper's model supports. A listwise-deletion N would change the degrees of freedom and the p values, but the paper states that full-information maximum likelihood imputation was used, so N = 832 throughout.
- Reference distribution. The kernel needs a bound degrees-of-freedom value for a t test, and the model df is not printed, so the coefficient and simple-slope checks use the normal reference. Across the 13 t statistics checked, the normal and t(826) two-tailed p values differ by less than 0.0004 (largest for t = 1.72), so no conclusion depends on the choice.
- Tails. The paper names no tail convention. Each sealed discrepancy was recomputed both ways; the conclusions are the same under both.
- Correction for multiple tests. The paper names no correction, and the simple-slope tests are reported unadjusted.
- Regression F values. The F statistics in Table 2 cannot be reproduced from the printed R-squared values for N = 832 and the listed terms (Equation 1: F = 33.8 against 17.77 printed; Equation 2: 97.0 against 48.40; Equation 3: 41.1 against 20.90). No kernel mode checks F from R-squared in a multiple regression, so these three values are listed as inconclusive and not sealed. All three printed F values would fit a residual df near 420, about half the stated sample. That smaller sample does not rescue the star findings: at N near 426 the one star on r = 0.12 would fit, but the three stars on r = 0.14 and r = 0.15 in the same table would not, and t = 3.51 would still give p below 0.001.
- Scale scoring. The text says grit is the average of eight items, but the printed grit mean is 27.47. An average of eight 1-to-5 items cannot exceed 5, so the printed mean must be a sum. The paper does not say which was used, so no check is sealed.
- Bootstrap interval. The 0.12 to 0.26 interval for the indirect effect contains the product of the printed Equation 2 and Equation 3 coefficients (0.49 x 0.31 = 0.15), so the point estimate is consistent with the printed interval. No standard error is printed, so the interval itself was not recomputed.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 correlations, the Table 2 coefficients, and the Results statements on the simple slopes and CE effects. It does not cover the item-level data, the Table 1 means and SDs beyond the gender mean, the bootstrap interval, the Cronbach alphas, or the 91.4 percent ethnicity figure, none of which can be recomputed from the paper. The sealed discrepancies rest on the printed statistics and the paper's own df rule; if the authors used a different model or df, the recomputed p values would change. The findings do not affect the headline. The Abstract concludes that grit predicts performance, that enjoyment mediates the effect, and that grit matters more in a positive classroom environment; the printed slopes (0.62 against 0.29, and 0.28 against 0.11) keep that order. One statement in the Discussion is affected: it says grit had no significant effect on enjoyment in a negative classroom environment, and the printed t = 5.43 contradicts that. The Discussion's parallel statement on performance agrees with t = 1.72 but not with the printed P < 0.01.
