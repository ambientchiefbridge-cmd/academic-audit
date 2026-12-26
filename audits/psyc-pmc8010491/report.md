# Audit Report: Online learning satisfaction in higher education during the COVID-19 pandemic: A regional comparison between Eastern and Western Chinese universities.

- Work ID: `psyc-pmc8010491`
- Track: `psych-behavior`
- DOI: `10.1007/s10639-021-10519-x`
- PMCID: `PMC8010491`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central full-text XML for PMC8010491 (efetch, SHA-256 `fe970ba9ada2ef44ce1d7fc929900d448885fbafe021d417296eee8f19046200`). The study is a questionnaire survey of university students using an adapted technology satisfaction model. The Methods report 936 recruited students, 8 invalid questionnaires removed, and group sizes of 491 (Eastern universities, n1) and 437 (Western universities, n2). The sum 928 matches the abstract. Printed values are taken from the four tables and the Results text. The five figures were not used for any number in this report. Supplementary files are not linked in the source and none were retrieved. Raw survey responses were not retrieved, so no re-execution was possible.

## Audited Claims & Verbatim Quotes

The audited claims are the chi-square, degrees of freedom and RMSEA values in the Results text, the chi-square with p value for the indirect effects, the composite reliability and average variance extracted values in Table 2, the chi-square change in Table 4, and the sample and percentage arithmetic in the Methods. Verbatim quotes for each sealed check are stored in the proof file with their source locators. Quotes were obtained by exact-match extraction from the cached XML.

## Deterministic Forensic Verification

Rows run: four closed-form RMSEA recomputations (measurement model, structural model, Eastern group, Western group), hand recomputations of the four composite reliability and four average variance extracted values from the Table 3 loadings, the four square roots of AVE, the Table 4 chi-square change, the Table 1 item sum, the sample sums, and the percentages. Sealed: four checks (three REPRODUCED_CLEAN and one discrepancy).

Sealed results:

- Measurement model RMSEA. Printed 0.062. Recomputed 0.06250 (N-1 form) and 0.06246 (N form) from chi-square 443.609, df 96, N 928. Reproduces.
- Structural model RMSEA. Printed 0.076. Recomputed 0.06026 (N-1 form) and 0.06023 (N form) from chi-square 436.654, df 100, N 928. Difference 0.01574. Sealed as a discrepancy.
- Eastern group RMSEA. Printed 0.082. Recomputed 0.08158 with n1 = 491. Reproduces.
- Western group RMSEA. Printed 0.084. Recomputed 0.08360 with n2 = 437. Reproduces.
Hand checks that were not sealed, with reasons:

- Indirect-effect chi-square 8.425 (PCUN), printed p = .000. The paper prints a chi-square label and no degrees of freedom, and it names a Sobel test. The closed-form p is 0.00370 at df 1, 0.01481 at df 2 and 0.03800 at df 3, and it rises with df, so no degrees of freedom of at least 1 gives a value that prints as .000. The nhst kernel needs a bound df, and the printed text has none, so the check was not sealed. The decision at alpha 0.05 is unchanged in every reading.

- Table 2 average variance extracted from the Table 3 loadings. Each loading is printed to two decimals, so each lies within 0.005. Over that range, AVE for CMSLE is 0.7577 to 0.7752 (printed 0.773, inside). For STISF it is 0.6960 to 0.7128 (printed 0.713, inside). For PCEU it is 0.6763 to 0.6928, and the printed 0.674 lies outside the window implied by its own rounding. For PCUN it is 0.7360 to 0.7532, and the printed 0.731 lies outside. The point values from the loadings are 0.6845 for PCEU and 0.7446 for PCUN. No kernel mode computes AVE or composite reliability from loadings, so these are listed here as unsealed.
- Table 2 composite reliability. Corner-value bounds are 0.9259 to 0.9323 for CMSLE (printed 0.931, inside), 0.8926 to 0.8997 for PCEU (printed 0.892, the lower bound is 0.0001 above the printed window), 0.9176 to 0.9242 for PCUN (printed 0.916, outside), and 0.9012 to 0.9081 for STISF (printed 0.908, inside). Corner enumeration is not a proof of the full range, so these bounds are reported as indicative.
- Table 2 square roots of AVE on the diagonal (0.879, 0.855, 0.844, 0.821) reproduce from the printed AVE values within rounding.
- Fornell-Larcker rule as stated in the Results text. The text says the square root of each AVE should exceed the covariances among the factors. For PCEU, the square root of AVE is 0.821 and the printed CMSLE-PCEU correlation is 0.831. The text nevertheless reports that discriminant validity was confirmed. This is a comparison of printed values with a stated rule, not a kernel check.
- Table 4. The change 851.066 minus 830.820 is 20.246, the df change 204 minus 200 is 4, and the critical value 9.49 matches the chi-square distribution at df 4 and alpha 0.05 (9.488). The closed-form p for 20.246 at df 4 is 0.00045. No printed p value exists to bind.
- Configural identity. The two group chi-squares sum to 830.817 against a printed 830.820, a difference of 0.003. The printed rounding allows at most 0.0015. The identity depends on the group and configural models sharing one specification and estimator, which the paper does not state in full. Not sealed.
- Sample arithmetic. 936 minus 8 is 928, and 491 plus 437 is 928. Eastern 491 of 928 is 52.91 percent and Western 437 of 928 is 47.09 percent, matching the printed 52.9 and 47.1 percent. Reproduces by hand; not sealed as a contingency check.
- Age shares 8.0, 47.5, 38.6, 5.1 and 0.9 percent sum to 100.1. The five one-decimal values can differ from 100 by at most 0.25, so this is within rounding. Gender shares (33.8 and 66.2 percent) and undergraduate and postgraduate shares (82.80 and 17.20 percent) sum to 100 but have no printed counts, so they cannot be tested.
- Table 1 item counts 10, 10, 8 and 5 sum to the printed total of 33. This is a count-only sum and is not counted as substantive.
- Item flow. The Rasch section reports 33 items with three removed, leaving 30. The measurement model contains 16 items (Table 3). The text says several further items were removed for multicollinearity, but it does not list them or give the number. The count from 30 to 16 cannot be reconciled from the printed content.
- Table 3 means, standard deviations and factor alphas cannot be recomputed because item-level correlations are not printed.
- Path coefficients, critical ratios and group-level explained variances cannot be recomputed because group-level path estimates are not printed.

Count of rows: 4 closed-form RMSEA rows were run by kernel and 1 chi-square row by hand; 4 checks were sealed. Rows that miss or sit near a threshold: the AVE for PCEU and PCUN, the composite reliability for PCUN and, marginally, for PCEU, the structural-model RMSEA, and the indirect-effect chi-square 8.425 (p = .000), which is unsealed. The Table 4 text contradiction and the configural identity are listed above as unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The RMSEA is a closed-form function of the printed chi-square, the degrees of freedom and the sample size. For the structural model, the printed chi-square of 436.654 and df 100 imply 0.06026 at N = 928. The printed 0.076 would be reproduced only at N of about 584 (N-1 form 0.07599). The paper does not state a sample size for the structural model apart from the group sizes, and no printed sample size is near 584. Alternative denominators give 0.08787 at N = 437, 0.08289 at N = 491, 0.06000 at N = 936 and 0.08527 at a two-group denominator with N = 928. None of these is 0.076.

Rounding bounds: the printed RMSEA of 0.076 spans 0.0755 to 0.0765 at three decimals. The recomputed value lies 0.0093 below the lower bound, so rounding does not account for the difference. The kernel flags a discrepancy only when the gap exceeds 0.015, and this gap is 0.01574, so the flag is close to that materiality threshold.

For the indirect-effect chi-square of 8.425, the printed p of .000 requires a p below 0.0005. At df 1 that needs a chi-square above 12.12. The printed chi-square of 8.425 gives 0.00370 at df 1, and rounding of 8.425 to its three printed decimals moves the p only between 0.0036999 and 0.0037020. The z form of the same test, with z = sqrt(8.425) = 2.903, gives the same two-tailed p of 0.00370. This indirect-effect value is listed as unsealed because no degrees of freedom are printed.

## Falsification Checks & Alternative Explanations

For the structural RMSEA, the alternatives tested were the N-1 and N denominators, the sample sizes 437, 491, 928 and 936, and a two-group denominator. The N-1 form reproduces the printed Eastern and Western values, which suggests the N-1 convention was used throughout. Under that convention the full-sample value is 0.060. A reading in which the structural model was fit to a subset with about 584 cases is possible in principle, but the paper does not state such a subset and the Methods give 928 valid responses. This reading is therefore recorded as an unstated alternative, not as an explanation supported by the paper.

For the indirect-effect chi-square, the paper names a Sobel test but prints a chi-square label and no degrees of freedom. The test was recomputed at df 1, 2 and 3. All three give drift at the printed precision, and the p value rises with df, so df 1 is the reading most favourable to the paper. Under every reading the indirect effect remains significant at alpha 0.05.

For the unsealed composite reliability and average variance extracted values, possible explanations include loadings from a different solution before item removal, or a different formula. The paper states neither. The check cannot distinguish these, so no finding is sealed for them.

For the Table 4 and Discussion wording, the alternative is that the Discussion uses the term invariance loosely. The paper's own Results state a significant regional difference, and the Discussion and Conclusion state an invariance was found. These statements cannot both hold, so the report lists the contradiction without choosing between them.

## Limitations & Scope of Verdict

The verdict covers the cached JATS full text and its four tables. One sealed check is a discrepancy, and it is a closed-form recomputation from printed numbers. The structural RMSEA discrepancy rests on the sample size of 928, which is derived by adding the printed group sizes and matches the abstract. The verdict does not depend on the figures, which were not used, on supplementary files (none linked), on raw survey responses (not retrieved), or on item-level correlations (not printed).

Unsealed items are listed above with the reason for each. Several of them involve discrepancies at the level of a few thousandths or hundredths, and the verdict does not rely on them. The paper's conclusions about satisfaction determinants and the direction of path effects cannot be tested from the printed numbers alone. The fit indices that the paper reports as acceptable (RMSEA below 0.1, CFI and TLI above 0.9) remain below or above those thresholds under the recomputed RMSEA values, so the acceptability statement is unchanged by the sealed discrepancies.
