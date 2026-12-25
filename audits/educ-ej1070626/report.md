# Audit Report: Contact Disturbances, Self-Esteem and Life Satisfaction of University Students: A Structural Equation Modelling Study

- Work ID: `educ-ej1070626`
- Track: `education-policy`
- Journal: Eurasian Journal of Educational Research (2015)
- Source: a cached open-access PDF of the article (20 pages).

## Target Work & Canonical Source Anchors

The target is a single-sample structural equation model linking three scales in 414 university students: the Gestalt Contact Disturbances Scale (GCDS, 24 items in four sub-scales), the short form of Coopersmith's Self-Esteem Inventory (25 yes/no items) and a five-item Life Satisfaction Scale. The canonical source is the cached PDF. Before any check, its first page was compared with the cached work title, and the title and journal match. The cached PDF was read in full, including Tables 1 to 3, Figures 1 and 2, and the Methods, Results and Discussion. The figures were not rendered as images; figure values are reported only as printed in the text.

## Audited Claims & Verbatim Quotes

One check was sealed. It binds two printed reliability values for the same instrument: the Methods sentence "In this study, the KR 20 coefficient of the inventory was found to be .85." and the Results sentence "the Cronbach Alpha's coefficient of CSEI was 0.79". KR-20 and Cronbach alpha are the same statistic for dichotomous items, and the paper describes the short form as yes/no items, so the two printed values should agree within rounding.

Other printed claims were checked by hand and are listed under the deterministic section below.

## Deterministic Forensic Verification

Rows run: the sample arithmetic (290 female plus 124 male equals 414; 445 reached minus 31 excluded equals 414); item counts (GCDS items 3, 7, 14, 18, 21, 1, 2, 5, 8, 11, 17, 19, 20, 9, 10, 12, 13, 15, 16, 23, 4, 6, 22, 24, covering 1 to 24 once each; 25 self-esteem items; 5 life satisfaction items); the reliability sentences (GCDS sub-scale alphas, life satisfaction alpha and omega, CSEI alpha and omega); the measurement and structural chi-square to df ratios; and the reported structural t values against their p < .05 statements. Rows sealed: 1 (the CSEI reliability pair).

Sealed discrepancy: the CSEI internal consistency is printed as .85 (KR-20, Methods) and 0.79 (Cronbach alpha, Results). The gap of 0.06 exceeds the printed precision (two half-units at two decimals, 0.01). The check was run as a matched claim with separate locators for each value.

Not sealed, with reasons:
- GCDS sub-scale alphas: the Methods give .61, .79, .75 and .60 for contact, full contact, dependent contact and post-contact; Table 1 gives 0.69, 0.70, 0.68 and 0.53. The Methods sentence follows the citation of the scale's development paper and does not say "in this study", so its values may come from that earlier sample. The two sets are not a matched pair.
- Measurement model chi-square to df ratio: 215.76 divided by 73 is 2.956, printed as "2,95". Rounding gives 2.96, and no chi-square that rounds to 215.76 gives a ratio that rounds to 2.95. The printed value is what truncation gives. This is a 0.01 difference in a descriptive ratio that is still far below the stated cutoff of 5. The source prints it with a decimal comma, which the check format cannot bind as a number, so it is recorded here and in the inventory.
- Structural model chi-square to df ratio: 805.92 divided by 502 is 1.605, printed 1.61. Consistent with rounding.
- Path t statistics (t = -3.42, -8.96, 3.14, 2.35 and 8.81, each with p < .05): the degrees of freedom of each t test are not stated, so the p-values cannot be recomputed. The t = 2.35 result has p of about .02 under any large-sample df, which is consistent with the stated threshold. Not tested further.
- Standardised path signs: the text reports a significant negative correlation between contact and self-esteem, and between full contact and self-esteem, while the printed standardised paths (0.18 and 0.75) are positive. The paper does not state whether the sign was dropped in reporting. Not testable from printed values.
- Tables 1 to 3, column headed R2: for a standardised one-factor loading, R2 equals the squared loading. In 50 of the 54 printed rows the column instead equals 1 minus the squared loading within rounding, which is the error variance (for example Table 3 item 8, loading 0.10 and R2 0.99). The four post-contact rows in Table 1 fit neither quantity within rounding, but are closer to 1 minus the squared loading. The column therefore appears to hold error variances under an R2 heading. No kernel mode tests a loading against its R2, and the tables use decimal commas, so this is recorded without a sealed check.
- Omega values: recomputed from the printed loadings as 0.72, 0.69, 0.66 and 0.64 for the four GCDS sub-scales, 0.85 for life satisfaction and 0.80 for self-esteem. The printed values are 0.72, 0.70, 0.67, 0.62, 0.85 and 0.80. All but post-contact agree within 0.01.
- RMSEA: recomputed from chi-square, df and n = 414 as .069 and .038 for the two models, matching the printed .07 and .038.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed finding has a single explanation that the paper does not rule out: the two values refer to different computations. Because the instrument is dichotomous, KR-20 and Cronbach alpha coincide on identical data, so a different sample or item set in the Results would be the only way both values are correct. The paper states one sample of 414 and does not describe a subsample for the reliability analysis. If the Results value of 0.79 were the correct coefficient for the full sample, the Methods value of 0.85 would be the one in error; the reverse holds if 0.85 is correct. The check does not decide between them, although the Table 3 loadings give an omega of 0.80, which is close to the 0.79. For the structural model, the reliability difference does not change the estimated path directions in the printed text, so the headline result is unaffected by this check alone; the cause of the difference is not determinable from the printed values.

## Falsification Checks & Alternative Explanations

The matched-claim check was run with identical endpoint, time, population, arm, adjustment, scale and unit fields for both values, and only the location and the printed value differ. Alternative explanations considered:
- Different statistic: ruled out for yes/no items, since KR-20 equals alpha.
- Different sample: not stated in the paper for the Results value; the study reports one group of 414, so no subsample was assumed.
- Rounding: the 0.06 gap is far larger than rounding at two decimals.
- Typographical error: possible for either value; the check does not identify which value is wrong.

## Limitations & Scope of Verdict

The verdict covers the one matched reliability claim listed above and the printed sample, item and fit arithmetic that could be recomputed. It does not cover the structural path estimates, the standard errors, the other fit indices (RMR, GFI, AGFI, CFI, SRMR), or the figure values. The source is a PDF text layer; figure images were not rendered, so figure values are used only as printed in the text. No supplement or data file was retrieved, and no reanalysis of the raw data was possible. Derived values in this report (the 2.956 ratio, the 1.605 ratio, and the implied gap) are stated as derived. The finding is a reporting discrepancy in a descriptive reliability statement and does not, on its own, change the structural model's reported conclusions.
