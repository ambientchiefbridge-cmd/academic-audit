# Audit Report: Is cognitive control of perception and action via attentional focus moderated by motor imagery?

- Work ID: `psyc-pmc9841651`
- Track: `psych-behavior`
- DOI: `10.1186/s40359-023-01047-z`
- PMCID: `PMC9841651`
- Journal: BMC psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9841651` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9841651&retmode=xml` (SHA-256: `fd10aecb4b4b2f6a78d2803a9f295fd9f549e8833c084b20c8bbde4c69d18680`)

The study is a single-session laboratory experiment with 92 young adult novice 10-metre air-pistol shooters, as printed in the Abstract and Methods. Each participant shot under three attentional-focus conditions (control, internal focus, external focus), in 10 trials per condition. The outcomes are shot accuracy, performance time and aiming trace speed. Moderation by the MIQ-3 motor imagery scores is tested with twelve simple-model repeated-measures analyses.

The Methods state that a few incomplete datasets were excluded, and footnote 1 gives the counts: 6 participants lacked accuracy data and 4 more lacked time and speed data, so "the total sample size reduced to 86, 82, and 82". The printed second degrees of freedom, 85 and 81, are one less than those sample sizes. Table 1 (descriptive statistics of the three MI subscales and total MI) prints no counts. The supplementary material, including the motor imagery dominance analysis, was not downloaded. Figure values were not read from the figure images; all numbers below are printed in the text or Table 1, or derived from them.

## Audited Claims & Verbatim Quotes

The Results report three omnibus repeated-measures F tests on the attentional-focus factor. The accuracy test reads: "difference in participants’ performance accuracy between attentional focus conditions ( F (1, 85) = 4.45, p = .015, η = 0.046)". The performance-time test reads: "Performance time was different between conditions ( F (1, 81) = 21.47, p = .019, η = 0.21)". The aiming trace speed test reads: "the effect of attentional focus conditions on aiming trace speed was significant ( F (1, 81) = 3.38, p = .046, η = 0.041)".

The Methods describe the analysis as "repeated measure analyses of variance were performed to investigate if shot accuracy was different among the attentional focus conditions", with "alpha level of p < .05", and Bonferroni adjustments for "post-hoc analyses".

The sample description in the Abstract reads "ninety-two young adult novice air-pistol shooters (age: M = 21.87, SD = 2.54)". The Methods read "Ninety-two young adult university students (M age = 21.84 ± 2.25 years; 29 females)". Table 1 is headed "Mean ± SD".

## Deterministic Forensic Verification

Five kernel rows were run and all five failed. Three were nhst rows on the printed omnibus F statistics with their printed numerator and denominator df, two-sided. Two were matched claim_consistency rows comparing the participant age mean and SD between the Abstract and the Methods. Each failing row is sealed as a FINDING_CONFIRMED check. Counted from the bundle after the final seal: 5 rows run, 0 reproduced, 5 sealed.

| Row | Printed | Recomputed (derived) | Result |
| --- | --- | --- | --- |
| Accuracy F(1, 85) = 4.45 | p = .015 | p = 0.0378 | Mismatch, significance unchanged |
| Performance time F(1, 81) = 21.47 | p = .019 | p = 0.0000136 | Mismatch, significance unchanged |
| Trace speed F(1, 81) = 3.38 | p = .046 | p = 0.0697 | Mismatch, above .05 at the printed df |
| Age mean, Abstract 21.87 vs Methods 21.84 | 0.03 gap | tolerance 0.01 | Mismatch |
| Age SD, Abstract 2.54 vs Methods 2.25 | 0.29 gap | tolerance 0.01 | Mismatch |

The recomputed p values come from the F distribution with the printed df. The F statistic is printed to two decimals, so the F rounding bounds are plus or minus 0.005. Over those bounds the p values are 0.03774 to 0.03795 for accuracy, 1.353e-5 to 1.359e-5 for performance time, and 0.06946 to 0.06986 for trace speed. Under the kernel's half-unit rounding at three decimals, the printed p values would require F values between 6.10 and 6.23 (accuracy), 5.68 and 5.78 (performance time), and 4.09 and 4.13 (trace speed).

Table 1 was checked by arithmetic only. The Total MI mean of 5.83 equals the mean of the three subscale means, (5.81 + 5.81 + 5.87) / 3 = 5.83, and the half-unit bounds 5.825 to 5.835 include it. The subscales are measures on the same participants rather than subgroups that partition the sample, so no subgroup conservation check applies. The External visual MI cell in Table 1 is printed "5.81 ± 0.0.75"; it is malformed, was read as an SD of 0.75, and was not tested by a kernel check.

Effect sizes were examined and left unsealed. The text calls the values "η" without naming the measure. Partial eta squared from the printed F and df2 gives 0.050, 0.210 and 0.040, against printed values 0.046, 0.21 and 0.041. The 0.046 matches only if df2 = 92 (the stated sample size), not the printed df2 = 85. The 0.21 matches df2 = 81. The 0.041 would need df2 between 78 and 80, not the printed 81.

Rows that print no test statistic were not tested. The pairwise Bonferroni p values (accuracy p = .017; performance time p < .001, p = .001 and p = .03; trace speed pairwise not localised) print means and SDs but no test statistic or df. The twelve moderation p ranges and the simple-regression p values print no coefficients, standard errors or df, so they cannot be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in each failing row is the same. The printed F statistic and its df determine a p value that does not match the printed p. Three alternatives were tested for each F. A one-tailed p is half the two-sided value (0.0189, 6.8e-6, 0.0348). Bonferroni multiplication by 2 or 3 gives 0.0757 or 0.1135 for accuracy, 2.7e-5 or 4.1e-5 for performance time, and 0.1393 or 0.2090 for trace speed. None of these reproduces the printed p at three decimals.

The focus factor has three conditions, so an uncorrected test would have df1 = 2 and df2 = 170 or 162, not the printed 1 and 85 or 81. At those df the accuracy F gives p = 0.0131, the trace speed F gives p = 0.0365, and the performance-time F gives a p below 0.0001. A sphericity correction multiplies both df by an epsilon between 0.5 and 1. The paper states no correction, but one would reproduce two of the three printed p values: an epsilon of 0.920 to 0.951 gives .015 for accuracy, and an epsilon of 0.815 to 0.832 gives .046 for trace speed (derived). No epsilon gives .019 for performance time, where every p is below .0001.

The printed df may therefore be the misprinted element for accuracy and trace speed. The rows are sealed because the printed F, df and p cannot all be right together. The loss of significance for trace speed holds only at the printed df; with df for three conditions, that effect stays below .05.

For the age comparison, the sensitivity value is the tolerance itself. The two values differ by 0.03 years for the mean (tolerance 0.01) and by 0.29 years for the SD (tolerance 0.01). A mismatch of this size cannot come from rounding.

## Falsification Checks & Alternative Explanations

Alternative explanations were tested for each row and are listed with the result.

For the three F tests, an adjusted p from a correction the paper does not state was considered. The only stated adjustment is Bonferroni for post-hoc pairwise comparisons, which does not apply to an omnibus F. An unstated sphericity correction would explain the accuracy and trace speed p values only if the printed df were also wrong, as shown in the previous section; it does not explain the performance-time p value. A full correction to df of 1 and n minus 1 is what the printed df describe, and the p values fail at those df. The printed df match the 86 and 82 analysed participants given in footnote 1. The df2 values that would reproduce the printed p values at df1 = 1 are 3 (performance time only), which is not consistent with the sample, so the unstated-df explanation does not clear any row.

For the age rows, an alternative sample was considered. The Abstract and Methods both refer to the 92 participants of the one study. The exclusions in footnote 1 apply to the analyses, and no different age figure is printed for any subset. The ± symbol in the Methods was read as SD, following the Table 1 heading. If the Methods' ± were a standard error, the implied SD would be about 21.6 (2.25 × √92, derived), which still does not match the Abstract's 2.54, so that reading does not remove the mismatch.

The remaining printed values were not sealed as findings because no kernel check can test them from the printed information. These are listed in the Deterministic Forensic Verification section, together with the malformed Table 1 cell.

## Limitations & Scope of Verdict

The verdict covers the statistics printed in the Results text, the Abstract and Table 1 of the cached full-text XML for this paper. It does not cover raw data, which are not published with the article. The supplementary material (the motor imagery dominance analysis and any data file) was not downloaded, so any result reported only there is outside the scope of this audit. Figure images were not read.

The five failing rows show that the printed p values and the printed F and age statistics do not reproduce from the printed information. They do not establish the cause of the mismatch, which could be a typing or transcription error, a different df or a different analysis. The change in significance for trace speed is a property of the printed df and disappears if the df are those of a three-condition factor. The Abstract's headline results, accuracy and performance time under the two focus conditions, remain significant at alpha .05 under the recomputed omnibus p values, although the omnibus p values themselves do not reproduce.

The absence of a moderation effect for motor imagery is not tested here, because the regression and moderation p values print no statistics that the kernel can recompute. The audit therefore says nothing about whether the null moderation findings are correct, only that the printed omnibus statistics for the attentional-focus factor do not reproduce at their printed df.
