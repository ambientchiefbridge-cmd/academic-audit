# Audit Report: Reading fluency as the bridge between decoding and reading comprehension in Chinese children

- Work ID: `educ-pmc10497962`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1221396`
- PMCID: `PMC10497962`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited article reports a cross-sectional study of 342 Cantonese-speaking children in grades 3 to 5 in Hong Kong (mean age 10.04 years, 163 girls). It tests whether reading fluency is a separate factor from decoding within the Simple View of Reading, using confirmatory factor analysis (Table 2, models 1A and 1B) and structural equation models (Table 2, models 2, 3A, 3B and 3C). Table 1 reports means, standard deviations and correlations for eight measures, stated to be computed after controlling for grade level and IQ.

The canonical source is the JATS XML retrieved from the NCBI E-utilities endpoint for PMC10497962. Its SHA-256 digest is recorded in `source_snapshot.json` (`2986675ceb2b59e00ba1c2264065435bf51fd7e61bcacf2606a2da572d6d3d82`). The precheck found two tables, three figures, one handling editor, no registered trial numbers, no supplement files and no linked code repositories.

## Audited Claims & Verbatim Quotes

The audit recomputed every printed chi-square statistic that carries a p-value statement in the text or in Table 2. Each claim is short and is reproduced here only as the statistic and its p-value statement. The full verbatim source windows are stored in the `source_locator` field of each check in `proof.json`, extracted with `desk.py quote`.

1. Model 1A: chi-square (17) = 310.43, p < 0.001.
2. Model 1B: chi-square (14) = 20.61, p > 0.05.
3. Model 2: chi-square (6) = 5.60, p > 0.05.
4. Model 3B: chi-square (15) = 23.11, p > 0.05.
5. Model 3C: chi-square (15) = 140.44, p < 0.001.
6. Model 3A versus 3B: delta chi-square = 2.50, delta df = 1, p > 0.05.

All six values are printed. The degrees of freedom were also checked by counting free parameters for each model structure, which gives 17, 14, 6, 14, 15 and 15 for models 1A, 1B, 2, 3A, 3B and 3C. These counts are derived by me from the described model structures (eight observed indicators, two per latent factor, and the paths named in the text), and they agree with the printed values. The delta df of 1 is the difference between models 3B (15) and 3A (14), which is also derived.

## Deterministic Forensic Verification

I ran six `nhst` checks in chi-square mode, one for each claim above, and sealed all six. Six of six were run and six of six were sealed. Each check recomputes the upper-tail chi-square probability from the printed statistic and printed degrees of freedom, then compares it with the printed inequality. The recomputed values are derived by me with scipy's chi-square survival function.

| Claim | Printed statistic | df | Printed p statement | Recomputed p (derived) | Result |
|---|---|---|---|---|---|
| Model 1A | 310.43 | 17 | < 0.001 | 7.9e-56 | consistent |
| Model 1B | 20.61 | 14 | > 0.05 | 0.1121 | consistent |
| Model 2 | 5.60 | 6 | > 0.05 | 0.4695 | consistent |
| Model 3B | 23.11 | 15 | > 0.05 | 0.0818 | consistent |
| Model 3C | 140.44 | 15 | < 0.001 | 1.9e-22 | consistent |
| Delta 3A vs 3B | 2.50 | 1 | > 0.05 | 0.1138 | consistent |

Every printed p statement agrees with the recomputed value, and no decision at the 0.05 level changes. Each of the six checks is a distinct printed statistic. Model 3A reports the same chi-square value and degrees of freedom as Model 1B (20.61, 14), so I did not count it as a separate check.

Two further relations in Table 2 reproduce exactly from printed values. The AIC difference between models 1A and 1B (18,369.54 minus 18,085.72 = 283.82) equals the chi-square difference (310.43 minus 20.61 = 289.82) minus twice the df difference (3), which is 283.82. The same identity holds for the pairs 3A and 3B (0.50), 3A and 3C (117.83) and 3B and 3C (117.33), all derived by me from the printed values. The text value of 2.50 for the chi-square difference between 3A and 3B is also reproduced (23.11 minus 20.61).

The mediated effect in Model 3B is stated in the text as beta = 0.08, with a bootstrap 95% CI of [0.01, 0.15]. The product of the printed paths (0.62 for decoding to reading fluency, and 0.13 for reading fluency to reading comprehension) is 0.0806, which rounds to the printed 0.08. The confidence interval is a containment-only statement, so it was not run as a substantive check. The moderation coefficients with confidence intervals are likewise containment-only and were not run as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the Model 3B structure as described in the text. The decoding path to reading comprehension is mediated through reading fluency, and the direct paths from linguistic comprehension and decoding are retained. No value in the paper was changed in the diagram; it is a schematic drawn from the text.

Two further items were examined, and neither fails a kernel check.

First, the RMSEA printed for Model 1A is 0.23. Using the printed chi-square (310.43), df (17) and sample size of 342, the derived RMSEA is 0.22465 with denominator N and 0.22498 with N minus 1. The second value is 0.00002 below 0.225, the lowest number that rounds to 0.23. I ran the kernel check for this relation (`clinical_psych_algebra`, mode `sem_cfa_fit_consistency`) and it returns REPRODUCED_CLEAN: the error is 0.00502, and the check flags only errors above 0.015. An effective sample of 341 or fewer would also give 0.23. No kernel check fails, so there is no finding to seal. The other printed RMSEA values (0.04, below 0.01, 0.04, 0.04 and 0.16) reproduce at two decimals.

Second, Models 1B and 3A share the same chi-square (20.61), degrees of freedom (14), RMSEA (0.04), SRMR (0.02) and CFI (above 0.99), yet their AIC values differ by 12,052.24 (18,085.72 against 6,033.48). Chi-square does not depend on the units of the variables, but the likelihood behind the AIC does. Dividing each of the eight measures by its standard deviation would lower the AIC by 2 times N times the sum of the log standard deviations, which is 12,133.9 using the printed Table 1 values and N = 342. That is within 1 percent of the printed gap, so fitting the later models to standardized scores would account for it. The paper does not say whether scores were standardized, and I cannot confirm it. No kernel check tests an AIC across models, and equal AIC values are not required here, so this is not a finding.

Neither item changes the six substantive checks above, which depend only on the chi-square statistics and degrees of freedom.

## Falsification Checks & Alternative Explanations

I considered whether the Table 1 correlations and means could be checked. The paper states that these values are computed after controlling for grade and IQ. Partial correlations cannot be recomputed from the printed means and standard deviations alone, and the raw data are not published. For that reason no GRIM or GRIMMER test was run on the means, and the correlation matrix was not used as a substantive check.

Alternative explanations for the chi-square results were considered. The degrees of freedom match the parameter counts of the described models, so an unstated degrees-of-freedom explanation does not account for the matches. The p-value statements are inequalities, so a small difference in the printed statistic could not change any decision; none of the six statistics lies close to its threshold. Model 3B has p of 0.0818 against a threshold of 0.05, the nearest case, and it still lies on the non-significant side.

The precheck recorded no retraction, expression of concern or PubPeer notice for the target DOI. The precheck citation-integrity lookup returned HTTP 429 (too many requests) and checked no references, so this audit does not rule out a reference-level problem. The precheck found no fabrication, fragility, terminal-digit or randomization leads.

The required falsification fields for REPRODUCED_CLEAN, `methods_quote`, are recorded for each check in `proof.json`. The methods sentence used is the one stating that model fits were compared using chi-square tests and AIC values.

## Limitations & Scope of Verdict

The verdict covers only the six printed chi-square statistics (models 1A, 1B, 2, 3B, 3C and the 3A versus 3B difference). It does not cover the Table 1 correlations, which are partial correlations after covariate control and cannot be recomputed without raw data, nor the bootstrap confidence intervals, the moderation coefficients, the reliability coefficients or the Cronbach alpha values. The Figures 1 to 3 path diagrams were not read from their images; every path coefficient mentioned here is taken from the text.

The RMSEA of 0.23 for Model 1A passes the kernel check. The AIC gap between Models 1B and 3A has a plausible explanation in variable scaling that the paper does not state. Neither is a kernel failure.

The verdict makes no statement about the correctness of the theoretical claims, the sampling, the measures or the interpretation of the results. It is limited to whether the printed fit statistics and their p-value statements reproduce from the printed degrees of freedom. The six checks reproduced. The count of substantive checks is six, which meets the threshold of two.
