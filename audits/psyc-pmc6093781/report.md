# Audit Report: Low-frequency cortical activity is a neuromodulatory target that tracks recovery after stroke.

- Work ID: `psyc-pmc6093781`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-018-0058-y`
- PMCID: `PMC6093781`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6093781` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6093781&retmode=xml` (SHA-256: `8f2fa1ea218d85eb7afa683cc343d05cd3d0b633437941df996ad6caa30a9541`)

The paper reports neural recordings in rats (primary motor cortex, before and after distal and photothrombotic stroke), a human electrocorticography comparison of one stroke subject with two non-stroke subjects, and a stimulation study in rats under anesthesia and on a skilled reach task. The paper prints no tables. Its statistics appear in the running text and in figure legends. The audit used the cached JATS full text. The supplementary figures were not retrieved.

## Audited Claims & Verbatim Quotes

The paper's central claims concern low-frequency oscillations in motor cortex after stroke, their relation to recovery, and the effect of stimulation on skilled reaching. The statistical claims were checked because they can be recomputed from printed statistics and degrees of freedom. The one sealed item is the comparison of day-to-day variability between stimulation and sham conditions, quoted as "(t(6) = 1.37, p = 0.21)". The text describes this as not significant.

The stimulation-sham comparison of improvement is quoted as "(t(6) = 4.91, p = 0.003)" and recomputes to the printed value. The stated one-tailed tests for stimulation and LFP power are consistent with their printed p-values at the stated tails.

## Deterministic Forensic Verification

Every printed t statistic with its degrees of freedom and p-value was recomputed as a two-tailed or one-tailed p-value, with the rounding of the printed t taken into account. Thirty-three t-value entries were checked, counting repeats in figure legends. Thirty reproduce at the printed precision, with the tails the paper states or with two tails where none is stated. Two are the Bonferroni-Holm adjusted entries for t(3) = 9.035, which are discussed below. One does not reproduce: the day-to-day comparison with t(6) = 1.37 and printed p = 0.21, where the two-tailed p is 0.2197 (derived, 0.218 to 0.221 across rounding) and the one-tailed p is 0.1099 (derived). This is sealed as MINOR_NHST_DRIFT with a tier-3 severity, because the decision is unchanged.

The number of units in the healthy-rat spike-field coherence (SFC) analysis is printed two ways. The Results sentence gives 170 units, while the legends of Figures 1c, 1e and 2g and the Methods give 171. The printed degrees of freedom, t(170), fit 171 units under the rule the power model follows (118 channels, t(117)). This is not sealed: a difference of one is inside the whole-number tolerance of the matched-value check, and the degrees-of-freedom rule of the mixed model is not stated.

Two F-values and seven correlation coefficients were also examined. Both F-values reproduce at their printed degrees of freedom. The Figure 3l legend prints n = 72 sessions for the power correlation, and r = 0.576 then reproduces its printed p of 1.18e-7. The paper prints no sample size for the other six coefficients.

Row counts from the final analysis: 33 t-value entries and 2 F-values were run against their printed p-values; 1 was sealed and 2 Bonferroni-adjusted entries were left unsealed. Seven correlation p-values were examined: 1 reproduces at its printed n, and 6 have no printed n. Three ECoG mean-and-spread rows were examined; 1 explained, 2 unsealed. One count comparison (170 against 171 units) was examined and left unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed comparison, the printed value would be reproduced by two changes: the degrees of freedom would need to be 7 (two-tailed p 0.2130, derived), or at 6 degrees of freedom the printed statistic would need to lie between 1.39 and 1.42 (derived), rather than 1.37. The paper prints df = 6 and t = 1.37, so neither alternative is the printed result. The decision does not change under any of these values, since each is above 0.05.

The Bonferroni-Holm adjusted p-value for the time-point analysis (t(3) = 9.035, p = 0.0458, in the text and as p = 0.046 in the legend) is not sealed. The unadjusted two-tailed p is 0.00286 (derived), and 16 times that is 0.0458 (derived), which matches the printed adjusted value. The nhst check tests unadjusted p-values, so this row is explained rather than sealed.

## Falsification Checks & Alternative Explanations

The test used for the sealed comparison is not named. The statistic and degrees of freedom are printed, and any t-test with those values yields the same p-value under the two tails. The only alternative tested that reproduces 0.21 is 7 degrees of freedom, which contradicts the printed df of 6. Paired and unpaired forms were considered. Both use the t distribution with the printed degrees of freedom, so neither changes the result.

For the human ECoG rows, the text does not define the plus-minus value. The Figure 4d legend says its shaded bars are SEM, without tying that to the values in the text. The stroke-subject row (-0.12 +/- 0.12, n = 91, t(90) = -1.03) reproduces as a standard error (t = -1.00 derived), whereas the two non-stroke rows do not reproduce under either a standard deviation or a standard error. NS1 (0.55 +/- 0.2, n = 18, t(17) = 7.16) gives t = 11.67 as a standard deviation or 2.75 as a standard error (both derived). NS2 (0.93 +/- 0.25, n = 16, t(15) = 5.47) gives t = 14.88 or 3.72 (derived). Because the dispersion is undefined, these two rows are listed as unsealed.

The power correlation (r = 0.576) reproduces at the n = 72 sessions printed in the Figure 3l legend. The paper does not print n for the other two bivariate correlations, the multiple regression or the three partial correlations. If the same 72 sessions are assumed, r = 0.561, the regression r = 0.737, and the partial correlations r = 0.428 and 0.339 (68 degrees of freedom) reproduce. Two would miss narrowly: r = 0.554 gives at most 4.588e-7 against the printed 4.60e-7, and the partial r = 0.398 gives at least 6.34e-4 against the printed 6.29e-4 (derived). These two are left unsealed because their sample size and degrees of freedom are not stated.

The anodal comparison is labelled ANOVA but prints a t statistic with 10 degrees of freedom, and its p-value reproduces. The label does not change the result.

## Limitations & Scope of Verdict

The verdict covers the text statistics of the cached JATS full text. The paper prints no tables, so no tabular check applies. The supplementary figures (Supplementary Figures 1 to 6) and the supplementary data were not retrieved, and statements that depend on them were not tested. The sealed item is a tier-3 discrepancy of 0.01 in a p-value; it does not affect the headline findings on low-frequency activity, recovery, or stimulation. The unsealed items depend on information the paper does not print: the dispersion definition for the human rows and the sample size for six of the seven correlation and regression results.
