# Audit Report: FACETS OF SPEAKING PROFICIENCY

- Work ID: `huma-jong-2012-55d0a4`
- Track: `humanities`
- DOI: `10.1017/s0272263111000489`
- Journal: Studies in Second Language Acquisition

## Target Work & Canonical Source Anchors

The target is a 2012 article by de Jong, Steinel, Florijn, Schoonen and Hulstijn in Studies in Second Language Acquisition. It reports a componential analysis of speaking proficiency in adult second-language (L2) speakers of Dutch, using structural equation models. The L2 sample is 181 speakers, from whom the 40% highest and 40% lowest on functional adequacy (n = 73 each) were selected for a group comparison. The L1 control group is 54 native speakers. Speaking was rated on eight tasks with four raters each. Nine latent predictors were used: vocabulary and grammar knowledge, four speed-of-processing measures, and three pronunciation ratings.

The canonical source is the open-access PDF pinned in `source_snapshot.json`: `pdf_huma-jong-2012-55d0a4` (`oa_pdf`), SHA-256 `19de7e0d3261c2603cdda87e6091e57c08d34959ebe59c33d2bd0846c4f6e7f8`. The cached PDF has 31 pages. The article text is in the PDF layer, and the tables are typeset as columns that interleave in plain text extraction, so table cells were read by word position where possible.

No PMC record exists for this work. No registry or supplementary data were pinned. The analysis data, the model syntax and the latent-variable covariance matrices are not in the cached PDF, so no structural-equation output can be recomputed from it.

## Audited Claims & Verbatim Quotes

Three groups of printed test statistics were audited. The first group is the six significance-marked chi-square values for the difference in slopes between the high and low L2 groups in Table 3, each marked with footnote c, p < .05, and footnote b, Df = 1. The second group is the four model-fit chi-square statistics in the Results: chi-square(456) = 647.5 for the measurement model of speaking, chi-square(369) = 531 for the measurement model of the independent variables, chi-square(1776) = 2,380 for the structural model, and chi-square(1783) = 2,388 for the pruned model. Each is printed with p ≤ .001. The third group is the verbal description in the Results that all group differences in regression weights are significant except for three predictors.

The verbatim locators for all ten sealed checks are stored in `proof.json`, each located with `desk.py quote` against the PDF. The methods sentences used as falsification quotes are the fit-criteria sentence (for the model-fit checks) and the sentence introducing the multigroup analysis with Table 3 (for the slope checks).

## Deterministic Forensic Verification

Rows run: ten. Six Table 3 rows were run as chi-square decision checks with df = 1, a printed bound of p < .05, and a printed statistic to one decimal (vocabulary 4.3, grammar 13.3, sentence building 3.9, speech sounds 5.3, word stress 5.0, intonation 7.6). Four model-fit rows were run as chi-square p-bound checks with the printed degrees of freedom (456, 369, 1776 and 1783).

Recomputed two-tailed p-values for the six Table 3 values, using the chi-square survival function with df = 1, are: vocabulary 0.038, grammar 0.0003, sentence building 0.048, speech sounds 0.021, word stress 0.025, intonation 0.006. Each is below .05, which matches the printed marks. For the one-decimal rounding of each statistic, the sentence-building value is the closest to the threshold, with a range of 0.047 to 0.050 across the rounding interval of its printed statistic (3.85 to 3.95). The range stays below .05 across the whole interval, so the mark is reproduced.

Recomputed p-values for the model-fit statistics are: chi-square(456) = 647.5 gives p of about 8e-9; chi-square(369) = 531 gives about 6e-8; chi-square(1776) = 2,380 gives about 2e-20; chi-square(1783) = 2,388 gives about 2e-20. Each is below the printed bound of .001, so the printed bounds reproduce.

Sealed checks: 10 of 10 rows run. Substantive verified checks: 10. Overall verdict REPRODUCED_CLEAN.

The statement that all differences in regression weights were significant except for lexical retrieval, articulation latency and response duration matches Table 3. The chi-square values for those three rows are 1.8, 0.9 and 0.7, and their recomputed p-values are 0.18, 0.34 and 0.40. These three rows carry no significance mark and were not sealed, because a non-significance decision is not printed as a bound that a decision check can test.

Values that were not recomputed: the variance-explained percentages (75.3% pruned, 75.7% full), the standardized regression coefficients in Table 2, the unstandardized B values and percentages of variance in Table 3, and the means, standard deviations and partial eta-squared effect sizes in Table 1. Table 1 was tested for one derived identity only, and that check is listed in the inventory and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each chi-square decision row is the printed mark. A different reading of the printed statistic would change the decision only where the recomputed p-value sits near .05. Two rows are near the threshold: sentence building (3.9, p = 0.048) and vocabulary (4.3, p = 0.038). For sentence building, the rounding interval of the printed statistic (3.85 to 3.95) gives p from 0.047 to 0.050, so a statistic printed exactly at 3.84 would give p = 0.050 and flip the mark. The printed value is 3.9, so the mark is reproduced under the printed precision.

For the model-fit rows the counterfactual is the printed df. A different df convention changes the p-value only by orders of magnitude far beyond the bound, since each chi-square is about four to six times its df. The bound of .001 is therefore insensitive to any plausible df change.

Chi-square values that would reproduce a non-marked row: for lexical retrieval (1.8) a value of at least 3.84 would be needed to reach p < .05, which the printed value does not approach. No counterfactual was needed for any failing row, because no row failed.

## Falsification Checks & Alternative Explanations

Alternative explanation for the Table 3 chi-square values: they could be F-statistics or Wald statistics rather than chi-square. The footnote b says Df = 1, and the caption describes a "chi2-test for different slopes", so the chi-square reading is the one the paper states. Under an F(1, large df) reading the p-values would be similar for these magnitudes, so the decisions do not depend on the reading.

Alternative explanation for the model-fit chi-square values: the models may have been estimated with a robust or scaled chi-square. The paper does not state an estimator in the cached text, so the recomputed p-values assume the reported chi-square is the standard statistic. A scaled statistic would change the value, but the printed bound of .001 is insensitive to moderate scaling at these degrees of freedom.

Text-table consistency checks were run for the predictors named in the Results. The text reports standardized coefficients of .305 for vocabulary and .341 for intonation. The Table 2 cell positions were not verified by word position, so this comparison was not counted as a check.

Discrepancies listed but not counted. First, the Results say that the weight of each predictor was always larger for the more successful group. In Table 3 the unstandardized weights for lexical retrieval (-.002 in both groups), articulation latency (-.000 in both) and response duration (.001 in both) are equal at the printed three decimals, so the statement "always larger" does not hold for those three rows at printed precision. This is a text-table difference about equal values, not a kernel failure, so it is listed here and not sealed. Second, the Table 1 partial eta-squared for functional adequacy (low vs high L2, .684) is consistent with the printed group means and standard deviations under a Cohen d to eta-squared identity (d of about 2.9 gives eta-squared of about .69). This was derived by the audit author and is not a kernel check, so it is not counted.

The Discussion range of correlation coefficients (.49 to .75) for the five predictors named there was checked against Table 2 and is consistent with the printed correlations for those predictors. The vocabulary (.79) and intonation (.78) correlations are the two highest, which matches the Results statement that those two are the most parsimonious pair.

## Limitations & Scope of Verdict

The verdict covers ten chi-square checks: six Table 3 significance marks and four model-fit p-bounds. The model-fit checks test only whether the printed chi-square exceeds a very small threshold at the printed df, so they carry little discriminating power on their own. The six Table 3 checks carry more weight, because each tests a printed significance mark against the recomputed p-value.

The verdict does not cover the structural equation estimates, the standardized coefficients in Table 2, the variance-explained figures, the unstandardized weights and percentages in Table 3, or the Table 1 means and standard deviations. These depend on latent-variable covariance structures and on raw data that are not in the cached PDF, so they cannot be recomputed deterministically from the printed text. No supplementary material was cached, and the model syntax was not available.

No pre-audit retraction, expression of concern or PubPeer notice was flagged for this paper by precheck. The cached PDF is labelled as the final published version.
