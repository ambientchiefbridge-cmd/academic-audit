# Audit Report: Development and validation of the Chinese Acceptance Scale (CAS) for university students in Hong Kong, China

- Work ID: `educ-pmc13713284`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1965526`
- PMCID: `PMC13713284`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13713284` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13713284&retmode=xml` (SHA-256: `8a0c53d42877c0a0717a37e9fa6dd8d5ac07b43b12d0b54ad80d226847ad913d`)

The paper reports two studies. Study 1 is an expert content-validity review (10 experts, 25 items reduced to 20). Study 2 is a two-wave validation in which 963 students who completed more than 70 percent of Wave 2 (July to October 2025, about one year after Wave 1 in July to October 2024) are analysed with confirmatory factor analysis, longitudinal invariance, convergent and discriminant validity, and reliability. The paper prints 11 tables, two figures and one supplementary file. Precheck found no retraction notices, no PubPeer or prior-scrutiny notices, no trial registry identifiers and no code repository. The Methods sentence "A two-wave longitudinal analytical sample (N = 963) was used to examine the factor structure of the CAS and its psychometric properties" anchors the sample size used for the recomputations below.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the retained three-factor longitudinal model. The Results state that the model "showed acceptable model fit ( χ 2 (328) = 3501.52, p < 0.001; CFI = 0.90, TLI = 0.88, RMSEA = 0.085, and SRMR = 0.056)". The Table 5 row reads "Three-factor model 3501.517 328 10.675 0.900 0.883 0.085 0.056 86926.146 87682.741". The Methods define acceptable RMSEA as "lower than 0.10 and 0.08, respectively" for RMSEA and SRMR.

Claim 2 concerns configural invariance. Table 7 prints "Configural 2758.18 324 0.900 0.883 0.085 [0.082, 0.089] 0.056" and the text reports the same CFI, TLI, RMSEA and SRMR values for the configural model.

Claim 3 concerns the other two fit rows in Table 5. The four-factor row reads "Four-factor model 3562.735 328 10.862 0.859 0.836 0.101 0.061 87722.707 88457.049", and the one-factor row reads "One-factor model 4279.579 338 12.661 0.827 0.806 0.109 0.065 85279.433 85953.890".

Claim 4 concerns the estimator and the grouping. The Methods state that "Parameters were estimated via robust maximum likelihood (RML)" and that "Data from both waves were combined into a single model, treating time as a grouping variable". The second quote fixes the two groups used for the RMSEA denominator.

Claim 5 concerns reliability. The Results state that "the total scale ranged from 0.46 to 0.48 across both waves" for mean inter-item correlation, and Table 11 prints total Cronbach alpha 0.94 in both waves ("Total 20 0.94 0.94 0.46" for Wave 1 and "Total 20 0.94 0.94 0.48" for Wave 2).

Claim 6 concerns the choice between models. The text says the three-factor model was retained "Given the principle of parsimony and these information criteria". Table 5 prints AIC and BIC for every model.

## Deterministic Forensic Verification

Six sealed rows were run through the `clinical_psych_algebra` kernel. Four used the `sem_cfa_fit_consistency` mode with chi-square, df, N and the number of groups; two used the `cronbach_alpha_bounds` mode with item count, printed alpha and mean inter-item correlation. Each recomputation used only printed values. The sample size was set to N = 1926 (963 respondents in each of two time groups) with `n_groups` = 2, which the paper's combined-data, time-as-grouping description supports. Every row was also run under N = 963 with one group and with two groups as a sensitivity test.

| Row | Printed RMSEA or alpha | Recomputed | Kernel verdict |
|---|---|---|---|
| Table 5, three-factor (chi-square 3501.517, df 328) | RMSEA 0.085 | 0.10029 (N minus G), 0.10024 (N) | PSYCHOMETRIC_OR_SURVEY_IMPOSSIBILITY |
| Table 5, four-factor (chi-square 3562.735, df 328) | RMSEA 0.101 | 0.10125 (N minus G) | REPRODUCED_CLEAN |
| Table 5, one-factor (chi-square 4279.579, df 338) | RMSEA 0.109 | 0.11010 (N minus G) | REPRODUCED_CLEAN |
| Table 7, configural (chi-square 2758.18, df 324) | RMSEA 0.085 (CI 0.082 to 0.089) | 0.08837 (N minus G) | REPRODUCED_CLEAN |
| Table 11, Wave 1 total alpha (k = 20, mean r 0.46) | alpha 0.94 | 0.9446 (standardized) | REPRODUCED_CLEAN |
| Table 11, Wave 2 total alpha (k = 20, mean r 0.48) | alpha 0.94 | 0.9486 (standardized) | REPRODUCED_CLEAN |

Rows run: six sealed kernel rows. Four further Table 7 rows (metric, scalar and strict RMSEA) were run without sealing: recomputed values 0.08616, 0.08417 and 0.08416 against printed 0.083, 0.081 and 0.081, each within the kernel bound. Of the six sealed rows, one is a confirmed mismatch (the three-factor RMSEA) and five reproduce. Rows sealed: six.

The three-factor mismatch is the only sealed row whose gap exceeds the kernel materiality bound of 0.015 under the paper's grouping. The gap is 0.01524 under N = 1926 with two groups and also under N = 963 with one group. Under N = 963 with two groups the recomputed value is 0.14190. Under N = 1926 with one group the recomputed value is 0.07088, a gap of 0.01410 that clears the bound, but that reading contradicts the paper's two-group description and is treated as the less plausible convention. The other three RMSEA rows in Table 5 reproduce within 0.0010 under the two-group reading, which points to the three-factor row rather than to the grouping convention as the outlier.

The alpha rows pass the kernel tolerance of 0.03. For Wave 1 the rounding intervals overlap the printed value. For Wave 2 the standardized alpha implied by the printed mean inter-item correlation (0.9476 to 0.9496 over the rounding interval) does not overlap the printed alpha interval, so the Wave 2 row is the weaker of the two passes.

Values in this section are printed (chi-square, df, RMSEA, alpha and mean inter-item correlation), or derived (every recomputed RMSEA and standardized alpha, and the implied chi-square 2607.7 for a printed RMSEA of 0.085 at df 328 and N = 1926). No value was read from a figure image; the two figures were not used.

Other printed values were recomputed for the discrepancy list and were not sealed. Standardized loadings from Table 6 give average variance extracted of 0.5098 for factor DC (diversity of contact), 0.4584 for CD and 0.4650 for IA, all within rounding bounds of the printed values. Composite reliability for DC (0.8379) and CD (0.8084) is within rounding bounds; composite reliability for IA Wave 1 (0.8957, bounds 0.8932 to 0.8983) is not within bounds of the printed 0.88. Table 2 percentages reproduce on the non-missing denominators (959, 953, 957, 962, 948, 957, 961 and 957) except one cell, the birth-place non-local percentage, printed 36.9 where 356 of 957 gives 37.2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a single arithmetic relation. The RMSEA for a two-group model is the square root of (chi-square minus df) times the number of groups, divided by df times (N minus groups). Holding df at 328, N at 1926 and groups at 2, a printed RMSEA of 0.085 corresponds to a chi-square of 2607.7 (derived). The printed chi-square for that row is 3501.517, which is 893.8 higher and produces an RMSEA of 0.10029. This is a reproducibility statement about the printed row, not a claim about the fitted model.

Sensitivity to the N convention is limited to two levels. Under N = 963 with one group the recomputed RMSEA is 0.10029, identical to the N = 1926 two-group reading, so the mismatch does not depend on whether the two waves are counted as one sample or two. Under N = 963 with two groups it is 0.14190. Only the one-group reading at N = 1926 clears the bound.

A second sensitivity test concerns the chi-square basis. The Methods say the model was estimated with robust maximum likelihood, so the printed chi-square could be the scaled statistic while the RMSEA was computed from a different basis. The other three Table 5 rows, all reported under the same estimator, reproduce with the printed chi-square, which argues against a row-independent basis mismatch. A row-specific basis mismatch remains possible and cannot be excluded from the printed values.

The Table 7 configural row is the same model class as the three-factor row by the paper's own description, yet its df is 324 rather than 328. That difference is the main reason the two rows are not interchangeable. The configural row reproduces at 0.08837 against the printed 0.085, which sits inside the printed interval [0.082, 0.089].

## Falsification Checks & Alternative Explanations

Alternative one is a transcription slip in the three-factor row. A single-digit slip would not move the chi-square from 2607.7 to 3501.5, so a simple typo does not account for the gap. The printed chi-square would have to be wrong by roughly 900 units, which is not a one-cell slip.

Alternative two is a different N convention. Two of the three plausible readings produce a gap above the bound (N = 1926 with two groups, and N = 963 with one group), and the third (N = 963 with two groups) produces a larger gap. The only clearing reading is one group at N = 1926, which the paper's time-as-grouping design does not support.

Alternative three is a different model specification for the three-factor row. The paper reports five residual covariances for the final model. The df for that model is not printed directly in the text, and the configural row in Table 7 carries df 324. A specification difference would explain a different chi-square and df, but the paper does not say which specification the Table 5 row uses, so this explanation is open.

Alternative four is that the retained model's headline fit claim is unaffected. The text also rests the choice on comparisons of CFI, TLI, RMSEA and SRMR with the one-factor and orthogonal models, which the three-factor row still wins at its printed values and at the recomputed value. The text's appeal to information criteria, however, compares only the four-factor model: Table 5 prints an AIC of 85279.433 and a BIC of 85953.890 for the one-factor model, lower than the three-factor AIC 86926.146 and BIC 87682.741. The quote "Given the principle of parsimony and these information criteria" is therefore not supported by the printed criteria for the one-factor comparison.

Discrepancies seen but not counted, because they are rounding-level, significance-decision-neutral, or typo-like under the brief:

- Table 7 metric and strict chi-square differences. Naive differences from the printed chi-square values are 18.25 (df 17, printed 15.33) and 155.62 (df 20, printed 84.91). The scalar difference (21.51) matches exactly. The printed significance decisions are unchanged under either reading, and a robust scaled difference test is a plausible cause, so these are not counted.
- Table 7 configural RMSEA printed 0.085 against 0.08837 recomputed. Inside the printed interval and inside the kernel bound.
- Table 11 Wave 2 alpha. The kernel passes it, but the rounding intervals do not overlap.
- Table 11 Wave 1 composite reliability for IA, printed 0.88 against 0.8957 recomputed (bounds 0.8932 to 0.8983). No kernel mode covers CR. A residual-covariance scheme is a plausible cause because the final model carries five residual covariances, so not counted.
- Table 9 and Table 10 star levels at n = 963. The value 0.09 is starred p < 0.001 but gives p = 0.0052. The value 0.08 is starred p < 0.01 but gives p = 0.0130. The value -0.07 is starred p < 0.01 but gives p = 0.0299. The value 0.16 in Table 10 carries no star though p is below 0.001. Significance at alpha 0.05 is unchanged in each case, so these are not counted. The unsure point is whether the paper's own star convention should be read as an alpha 0.01 decision.
- Results sentence on SSE. The text says the total score "significantly correlated" with SSE at p < 0.01 with |r| in [0, 0.05], while Table 9 prints no stars there and the Discussion says the association is "non-significant". The table and the Discussion are consistent with each other, so the Results sentence is treated as a prose discrepancy and not counted.
- Attrition counts. 963 stayers plus 1,008 leavers gives 1,971, against 1,973 Wave 1 eligible responses. The t-test df of 1,969 matches 1,971. Not counted.
- Table 2 birth-place cell. The non-local percentage printed 36.9 against 37.2 from 356 of 957, with the printed local percentage 62.8 summing to 99.7. Treated as a single-cell transcription discrepancy and not counted.
- Table 2 degrees of freedom. The attrition chi-square for father's education is printed with df 7 for a variable with four categories in Table 2. Its printed p (0.50) matches df 7, so the collapsed categories are a plausible explanation. Not counted.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of this paper only. The Data availability statement says the raw data will be made available by the authors, so no value was checked against microdata. The supplementary file (s001) was not retrieved, so the convergent item content in Table 9 could not be checked. The figures were not read and no value was taken from a figure image.

The single finding is provisional. Its materiality rests on a kernel bound of 0.015 that sits close to the observed gap of 0.01524, and the N convention is inferred from the paper's description rather than printed. The paper does not state which chi-square basis it printed for each row, and the impact on the headline claim is recorded as unclear.

This audit does not evaluate the psychometric theory, the sampling, the expert panel, or the substantive conclusions beyond the recomputations listed above. The finding concerns the arithmetic relation between printed chi-square, df, N and RMSEA in one row of one table, and the discrepancy list records items that were seen but not counted. No claim is made about the intent behind any printed value.
