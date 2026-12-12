# Audit Report: Discovery Stack Pilot demonstrates the feasibility and outcomes of a scientist-designed peer-review model that separates quality and impact.

- Work ID: `psyc-pmc13614658`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pbio.3003986`
- PMCID: `PMC13614658`
- Journal: PLoS Biology

## Target Work & Canonical Source Anchors

The target is a meta-research article describing a 2026 feasibility pilot of a peer-review model in which Quality and Impact are scored separately. The canonical source is the PMC JATS XML recorded in `source_snapshot.json` (source `pmc_pmc13614658`, kind `jats_xml`, efetch URL https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13614658&retmode=xml, SHA-256 `ed1e7e9433458c30dab75c5c8fe275ac77d3bcaa7f8b4797342645ac7c3941ca`). Every quote and locator in this bundle was produced by `python tools/desk.py quote` against that cached file.

The paper reports 18 enrolled manuscripts in immunology and cancer biology, 164 completed reviews (50 Quality and 114 Impact, both printed in the Results and Figure 1 text), and 86 completed survey responses (printed). The precheck found zero `<table>` elements and ten figures in the cached XML. The per-review composite scores that drive the Quality and Impact statistics are in supplementary table S1 Table, which is listed in the XML but was not present in the cache. Composite means and standard deviations therefore could not be recomputed from raw scores.

The cached XML also contains editorial and reviewer text from a prior review round. That text was not used as evidence and is not quoted in this report.

## Audited Claims & Verbatim Quotes

Five printed statistics were entered as checks. Each is quoted from the cached source through the quote tool.

1. Quality versus Impact composite scores, Results: "Pearson’s correlation showed a significant positive association between Quality and Impact (r = 0.73, p = 0.0006)".
2. Quality versus journal impact factor (JIF), Results: "Quality scores did not significantly correlate with JIFs (Fig 4E; r = -0.42, p = 0.11)".
3. Impact versus JIF, all reviewer scores, Results: "Impact r = -0.57, p = 0.021" (the sentence reads "including all reviewer scores yielded comparable results").
4. Odds ratio for the DSP-enrolled comparison, Figure S5 legend: "OR=15.2, 95% CI: 7.1-32.7, p < 0.0001, adjusted".
5. Odds ratio for the email-outreach comparison, Figure S5 legend: "OR=12.2, 95% CI: 5.8-25.7, p < 0.0001, adjusted".

The methods statements used as falsification context are these. For the Quality-Impact correlation: "Associations between Quality and Impact scores were tested using Pearson’s correlation and linear regression models in GraphPad Prism." For the JIF correlations, the Figure 4 legend states "Pearson’s correlation was used to evaluate the relationship between Quality (E) or Impact (F) scores and the JIF of the journal to which each manuscript was submitted." For the odds ratios, the Figure S5 legend states "Odds ratios (ORs) and 95% CIs were calculated from the contingency table."

## Deterministic Forensic Verification

Values are labelled as follows. Printed values are taken from the text or legends. Derived values were computed by me from printed values with SciPy-based Student t and chi-square functions. No value was read off a figure image.

The Pearson checks use the two-sided t statistic t = r * sqrt(df) / sqrt(1 - r^2) with df = n - 2. The sample sizes are taken from the paper: n = 18 for the Quality-Impact analysis (the text says "Ten of 18 manuscripts"), and n = 16 for the JIF analyses (the Figure 4 legend says the submission journal of D165 and D173 was unknown and excluded them).

Results of the entered checks:

- Quality-Impact, r = 0.73, n = 18. Derived p = 0.00058. Printed p = 0.0006. Consistent. Verifier outcome REPRODUCED_CLEAN.
- Quality-JIF, r = -0.42, n = 16. Derived p = 0.1053. Printed p = 0.11. Consistent at two decimals. Verifier outcome REPRODUCED_CLEAN.
- Impact-JIF (all reviewer scores), r = -0.57, n = 16 (assumed to match the other JIF analyses). Derived p = 0.02115. Printed p = 0.021. Consistent. Verifier outcome REPRODUCED_CLEAN.
- Odds ratio 15.2 with interval 7.1 to 32.7. The geometric midpoint is 15.24, which rounds to the printed 15.2. Verifier outcome REPRODUCED_CLEAN.
- Odds ratio 12.2 with interval 5.8 to 25.7. The geometric midpoint is 12.21, which rounds to the printed 12.2. Verifier outcome REPRODUCED_CLEAN.

Discrepancies seen but not counted toward the verdict:

- Kruskal-Wallis, Figure 4D legend: H = 10.4 with p = 0.0043. For three tertiles the reference distribution has 2 degrees of freedom, and H = 10.4 gives a derived p of 0.00552 (0.00538 to 0.00566 across H rounded to one decimal). The printed p would require H of about 10.90. The verifier's drift threshold is 0.005 in absolute p, so it classes this 0.0012 gap as clean. The gap is reported here as unresolved and is not entered as a check.
- Abstract and Results review counts: the abstract says 162 reviews were completed, while the Results say 164 reviews (50 Quality plus 114 Impact). The breakdown sums to 164.
- Better-experience rating: the Results give 83% and then 82% for the same group of 86 participants. Derived counts give 71 of 86 (82.6%).
- Author Quality item: the text gives 72% for the author item on Quality ratings, with an author sample of n = 11. Eight of 11 is 72.7%, which rounds to 73%.
- Reviewer Impact item: the text gives 86% for reviewers, with n = 75 reviewers. No integer count out of 75 rounds to 86%. The denominator for this item is not stated.
- Odds ratio 1.25 with interval 0.64 to 2.4 (Figure S5 legend). The geometric midpoint is 1.2394, and the rounding range for the midpoint is 1.2332 to 1.2455, which excludes the printed 1.25. The interval method is not stated, so these values are not entered.

Derived values reported for context but not entered as checks:

- Quality-Impact, all reviewer scores, r = 0.78 with n = 18 gives a derived p of 0.00013, consistent with the printed 0.0001.
- Quality-JIF, all reviewer scores, r = -0.44 with n = 16 gives a derived p of 0.0881, with rounding range 0.0841 to 0.0922, which contains the printed 0.092.
- Impact-JIF, r = -0.51 with n = 16 gives a derived p of 0.0436, with rounding range 0.0412 to 0.0460, which contains the printed 0.045. At three decimals the point estimate does not match the printed p, because the printed r is rounded. The rounding interval does contain the printed p, so this line was not entered as a check.
- The printed R-squared of 0.53 matches the derived r squared of 0.5329 for r = 0.73.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked here is the step from a printed correlation and sample size to a printed p-value. The diagram shows the chain. The sample size is the only free quantity, and the printed p-values pick out a unique sample size for each correlation.

For the Quality-Impact correlation at the printed r = 0.73, the derived two-sided p is 0.00058 for n = 18, 0.00088 for n = 17, and 0.00133 for n = 16. Only n = 18 reproduces the printed 0.0006. Rounding the correlation over the interval 0.725 to 0.735 moves the derived p between 0.00051 and 0.00066, which still contains the printed value.

For the Quality-JIF correlation at the printed r = -0.42, the derived p is 0.1191 for n = 15, 0.1053 for n = 16, 0.0933 for n = 17, and 0.0827 for n = 18. The printed 0.11 at two decimals corresponds to n = 16, the count implied by the exclusion of D165 and D173.

For the odds ratios, the printed intervals are log-symmetric about the printed ratios to the precision printed. The counterfactual is that an asymmetric interval, such as an exact interval, would generally break this symmetry. Neither listed ratio shows that break.

For the Kruskal-Wallis line, the counterfactual is explicit. If the printed H = 10.4 were the true statistic, the chi-square p with 2 degrees of freedom would be 0.0055. The printed p of 0.0043 would be consistent only with an H of about 10.90 under the same reference distribution. No value in the cached text resolves this difference.

## Falsification Checks & Alternative Explanations

For the correlations, the main alternative is that the printed p-values were computed on a different set of manuscripts or on pooled review-level data rather than on manuscript means. The n = 18 and n = 16 choices reproduce every printed p-value in the entered set, which argues against a different count for those analyses, but it does not rule out a different unit of analysis for the all-reviewer comparisons. Those analyses are reported with derived values only.

For the Kruskal-Wallis discrepancy, alternative explanations include a tie correction applied differently from the textbook formula, a permutation-based p-value, or a transcription error in one of the two printed numbers. The cached text does not state which reference distribution was used, so none of these can be confirmed or excluded from the source alone.

For the odds ratios, the symmetry check is consistent with a Wald-type interval on the log scale. It does not establish that the Wald method was used, and the methods do not name the interval method for these comparisons. The Figure S5 legend states that Fisher exact tests produced the p-values, and an exact interval would generally not be log-symmetric, which is why the symmetry check is reported as consistent rather than as proof of method.

The findings here concern only whether the printed numbers agree with each other under stated formulas.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the five entered checks only. It does not assess the study design, the validity of the composite scoring, the survey results, or the argument about journal impact factors.

The following were not recomputable from the cache: composite Quality and Impact means and standard deviations (S1 Table not cached), the paired and unpaired score comparisons, the variability tests in S3 Table, the regression slope of 0.70, the residual standard deviation of 0.41, the Dunn post-hoc results, the Mann-Whitney and Wilcoxon results, the Fisher exact p-values, and the survey percentages beyond the derived counts listed above.

The Kruskal-Wallis discrepancy and the other items under "not counted" are open and are not resolved by this bundle. A reader who needs the Kruskal-Wallis result should consult the authors' supplementary analysis files, which were not available here.
