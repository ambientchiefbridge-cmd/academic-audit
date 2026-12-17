# Audit Report: Microbiota alteration is associated with the development of stress-induced despair behavior.

- Work ID: `appl-pmc5339726`
- Track: `applied-econ`
- DOI: `10.1038/srep43859`
- PMCID: `PMC5339726`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc5339726` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5339726&retmode=xml` (SHA-256: `6d53e0c42989845cf648fa0b68da5f00f3bcd0cb4f8efb9b5a18e06dbcda89b5`)

The target is a 2017 Scientific Reports article on a mouse model of unpredictable chronic mild stress. It reports forced-swim behavior, fecal 16S sequencing, Lactobacillus qPCR and culture, small-intestine measures, kynurenine pathway metabolites, and H2O2 measurements in vitro and in vivo. The canonical source is the PMC JATS XML listed above, read from its cached body and abstract. The article contains no printed table; precheck counted zero tables and four figures. The supplementary figures are cited in the text but no numeric supplementary data were available to this audit.

Labels used throughout this report. Printed values are the test statistics, degrees of freedom and p-values as they appear in the Results text. Derived values are the two-tailed p-values for t tests and upper-tail p-values for F tests, recomputed with scipy 1.18.1, together with the rounding intervals implied by the printed decimals. No value in this report was read off a figure image. The three Spearman correlations are printed but were not recomputed, because their sample sizes are not printed.

## Audited Claims & Verbatim Quotes

The abstract states that reduced Lactobacillus and increased circulating kynurenine levels were the most prominent changes in stressed mice, that restoring Lactobacillus improved metabolic and behavioral measures, and that maintaining elevated kynurenine levels during Lactobacillus supplementation diminished the treatment benefits. Each printed test that bears on those statements was extracted with `desk.py quote` and recorded in `proof.json` with its verbatim source locator. The eleven sealed checks are listed below by their printed statement.

| Check | Printed statement | Location | Recomputed p | Printed-rounding interval | Result |
| --- | --- | --- | --- | --- | --- |
| chk-1 | t(19) = 3.343, p = 0.0034 | Results, Fig. 1b | 0.003417 | [0.00335, 0.00345) | matches |
| chk-2 | t(19) = 4.103, p = 0.0006 | Results, Fig. 2a | 0.000606 | [0.00055, 0.00065) | matches |
| chk-3 | t(19) = 4.275, p = 0.0004 | Results, Sup. Fig. 4a | 0.000409 | [0.00035, 0.00045) | matches |
| chk-4 | t(16) = 2.861, p = 0.0113 | Results, Fig. 4h | 0.011320 | [0.01125, 0.01135) | matches |
| chk-5 | t(22) = 3.574, p = 0.0017 | Results, Sup. Fig. 4b | 0.001694 | [0.00165, 0.00175) | matches |
| chk-6 | t(22) = 2.248, p = 0.0349 | Results, Sup. Fig. 4c | 0.034929 | [0.03485, 0.03495) | matches |
| chk-7 | t(8) = 3.330, p = 0.0104 | Results, Fig. 3b | 0.010384 | [0.01035, 0.01045) | matches |
| chk-8 | F(2, 53) = 12.13, p < 0.0001 | Results, Fig. 3f | 0.0000460 | upper bound 0.0001 | matches |
| chk-9 | t(4) = 208.2, p < 0.0001 | Results, Fig. 4b | 3.19e-9 | upper bound 0.0001 | matches |
| chk-10 | F(2, 25) = 9.907, p = 0.0007 | Results, Fig. 4d | 0.000679 | [0.00065, 0.00075) | matches |
| chk-11 | F(2, 18) = 8.632, p = 0.0024 | Results, Fig. 4i | 0.002352 | [0.00235, 0.00245) | matches |

The abstract sentence on kynurenine levels has no printed statistic of its own. The pathway F test (chk-8) concerns tryptophan-kynurenine pathway metabolites, and the kynurenine supplementation result (chk-4) concerns escape behavior, so neither was counted as a direct test of circulating kynurenine. The method statements used as falsification context are quoted in `proof.json` (two-tailed t-tests for two-group comparisons, a Welch correction when variances differ, a two-way ANOVA for stress-by-treatment designs, and a one-way ANOVA for the three-group metabolomics comparison).

## Deterministic Forensic Verification

Rows run: 13 printed test statistics with degrees of freedom were recomputed with the nhst check. Eleven were sealed as substantive checks, all matching within printed rounding. Two were not counted (rows listed below). Three Spearman correlations were not run because no sample size is printed. Precheck reported no fabrication leads, no retracted references, no correlation-matrix problems, and no prior-scrutiny notices. The citation-integrity lookup returned HTTP 400 and was not completed, so reference status was not checked.

Rows that miss or sit near a threshold:

- t(9) = 2.993, p = 0.0157 (Results, Sup. Fig. 3a,b). Recomputed p at the printed df 9 is 0.015127. The printed value sits 0.057 percentage points above the recomputed value, and the recomputed value sits 0.052 percentage points below the lower rounding bound of 0.01565. The paper states that Welch's correction was applied, and the printed p matches at a non-integer df of about 8.70. The gap is below 0.2 point and does not change the significance decision. Not counted.
- t(33) = 0.4447, p = 6594 (Results, Fig. 1c). The printed p reads as 6594, which cannot be a probability. Read as 0.6594, it matches the recomputed two-tailed p of 0.659440 exactly. This is treated as a single-cell typo and not counted.
- F(2, 25) = 9.907, p = 0.0007 (Results, Fig. 4d). Recomputed p is 0.000679, inside the printed-rounding interval [0.00065, 0.00075). Reviewer re-run of the nhst kernel returns p_consistent true and REPRODUCED_CLEAN for this row (p interval 0.000678 to 0.000679), so it is sealed as chk-10.
- F(2, 18) = 8.632, p = 0.0024 (Results, Fig. 4i). Recomputed p is 0.002352, inside [0.00235, 0.00245) but close to the lower edge. The reviewer re-run of the nhst kernel returns REPRODUCED_CLEAN, so it is sealed as chk-11.
- t(22) = 2.248, p = 0.0349 (Sup. Fig. 4c). Recomputed p is 0.034929, close to the upper rounding edge of 0.03495. It is inside the interval and sealed as chk-6.

Spearman correlations (r = 0.5246, p = 0.0122; r = 0.4682, p = 0.0012; r = 0.7818, p = 0.0105) were not recomputed because n is not printed. They are recorded as unavailable in the examination inventory.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the sequence the article describes, with each printed statistic attached to its node. It is not a tested causal model, and no mediation analysis was run.

For each sealed t test, the printed p-value fixes a range of t-values that would reproduce it at the printed df. For t(19) = 3.343 with p = 0.0034, the reproducing range is t in [3.3388, 3.3518], which contains the printed statistic. For t(19) = 4.103 the range is [4.0720, 4.1452], and for t(19) = 4.275 it is [4.2331, 4.3434]. For t(9) = 2.993 with printed p = 0.0157, the reproducing t-value at df 9 is in [2.9681, 2.9721], so the printed statistic would need to be about 0.02 lower to match at integer df. Equivalently, the printed statistic matches at a df of about 8.70. These are the only counterfactual values derived here, and they are numeric bounds, not evidence about the biology.

The sensitivity of the sealed results to the printed rounding is small. Each recomputed p falls inside its printed-rounding interval, so no sealed result depends on the rounding of the printed decimals.

## Falsification Checks & Alternative Explanations

Welch correction. The Results state that a Welch correction was applied when variances differed, but every printed df is an integer. Welch df are generally non-integer, so a printed integer df is a rounding of the true value. This is why the t(9) row was not counted: its printed p matches at a non-integer df, which the paper does not print.

Outlier exclusion. The methods state that outliers beyond two standard deviations were excluded. The exclusions are disclosed, but the number excluded per group is not printed. The printed statistics for the sealed rows reproduce at their printed df, which is consistent with the stated analysis but does not confirm group sizes. Raw data were not available, so exclusions cannot be verified.

Multiple comparisons. The article reports many tests across genera, metabolites and cohorts. The methods do not state a multiplicity correction for the printed tests. This is noted as a scope condition, not as a recomputed discrepancy, since the rule for correction is not printed.

The eleven sealed results reproduce under the t and F families that the methods name. This audit did not test rank-based or other alternative test families, because the methods do not mention them.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers eleven printed test statistics in the Results text. It says those eleven reproduce within printed rounding from their printed degrees of freedom. It does not assess the 16S sequencing pipeline, the taxonomic assignments, the metabolomics preprocessing, the in vitro and in vivo H2O2 assays, or the causal interpretation of the mechanism. No table exists in the article, and the supplementary figures were not available as numeric data, so claims that rest only on supplementary panels were checked only where the text prints the statistic.

The three Spearman correlations and the figure-only effect sizes were not recomputed. The t(9) row and the t(33) typo were not counted, as stated above. No finding is confirmed.

The scaffold lists the track as applied-econ, which does not match a mouse wet-lab article. The generic nhst kernel was applied as the only deterministic check family that the printed statistics support.
