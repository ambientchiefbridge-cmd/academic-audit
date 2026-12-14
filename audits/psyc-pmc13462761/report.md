# Audit Report: Early-Stage Corticostriatal Hyperactivity Impairs Cognitive Flexibility Alongside Striatal Cholinergic Dysfunction in an Alzheimer's Disease Model.

- Work ID: `psyc-pmc13462761`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-026-74817-z`
- PMCID: `PMC13462761`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

This audit covers a 2026 Nature Communications article on 5xFAD mice. The paper reports instrumental reversal learning, Barnes maze and radial-arm behavior, ArcTRAP activity tagging with c-Fos co-labelling, whole-cell recordings in the medial prefrontal cortex (mPFC) and dorsomedial striatum (DMS), acetylcholine sensor imaging, chemogenetic inhibition of DMS-projecting mPFC neurons with C21, and EEG with pilocarpine challenge.

Canonical source anchor: the PMC efetch JATS XML recorded in the snapshot as `pmc_pmc13462761` (kind `jats_xml`), SHA-256 `1913c20b1c3a9c519d5ce5ffeae9cebe5c9ded3d80aed61b7664f802cf763806`. The XML contains no table elements (the precheck count is zero), so every checkable number comes from figure legends in the JATS XML and from Results sentences. The media manifest lists seven figure images and four supplementary items, and the legends refer to a Source Data file that is not in the cache. None of these were read, and the Results citations to Supplementary Figures 1 to 15 are outside this audit. The precheck counted 36 candidate test expressions; 22 were significant tests, and the kernel recomputation of those statistics is reported below.

Sample sizes are printed in the legends and vary by panel. Behavioral panels use 12 WT and 10 5xFAD mice (Fig. 1C to G) and 22 and 16 mice (Fig. 1I to O). Several electrophysiology panels state neuron counts rather than mouse counts, for example "n = 15 neurons from 3 mice (WT) and 16 neurons from 5 mice (5xFAD)" (Fig. 3B).

## Audited Claims & Verbatim Quotes

The audit tested the statistics that carry the main claims. Four of them are quoted here.

1. Reversal deficit in young 5xFAD mice (Fig. 1E, 1G). The legend prints "Genotype: F (1,20) = 5.434, p = 0.0303" for the reversal pressing rates and "interaction: F (1,20) = 8.518, p = 0.0085" for the reversal index.
2. Greater mPFC and DMS reactivation (Fig. 2C, 2E). The legends print "Two-way ANOVA, interaction: F (1, 18) = 12.40, p = 0.0024" and "F (1, 18) = 21.63, p = 0.0002" for the reversal-session comparisons.
3. Rescue by inhibition (Fig. 7F). The legend prints "Two-way RM ANOVA, group: F (1,23) = 37.974, p < 0.001".
4. Striatal AMPA/NMDA ratio (Fig. 3H). The Results state: "The AMPA/NMDA ratio was also elevated in 5xFAD mice (Fig. 3H )". The legend for the same panel prints "AMPA/NMDA ratio was higher in 5xFAD mice. Unpaired t-test, t 13 = -2.160, p = 0.0501."

A printed Wilcoxon value is quoted here because it is discussed under discrepancies: "Wilcoxon Signed Rank Test, W = 55, p = 0.057 for mCherry" (Fig. 7E).

## Deterministic Forensic Verification

Thirteen t and F statistics with printed degrees of freedom were recomputed with the `nhst` kernel. All thirteen returned REPRODUCED_CLEAN with no decision flip and no degrees-of-freedom mismatch. Where a stated sample size was given, the kernel's check that the second-degree-of-freedom term equals N minus the number of groups also passed. Recomputed two-sided p values, against the printed values, are:

- chk-1, F(1,20) = 5.434 (Fig. 1E, mixed-effects model): recomputed 0.03032; printed 0.0303.
- chk-2, F(1,20) = 8.518 (Fig. 1G interaction): recomputed 0.00849; printed 0.0085.
- chk-3, F(1,36) = 0.9137 (Fig. 1I): recomputed 0.34551; printed 0.3455.
- chk-4, t(11) = 3.942 (Fig. 1D, WT paired): recomputed 0.00230; printed 0.0023.
- chk-5, t(11) = 2.954 (Fig. 1F, WT paired): recomputed 0.01312; printed 0.0131.
- chk-6, F(1,18) = 12.40 (Fig. 2C interaction, four groups): recomputed 0.00244; printed 0.0024.
- chk-7, t(11) = 4.042 (Fig. 2I unpaired): recomputed 0.00194; printed 0.0019.
- chk-8, F(1,29) = 13.10 (Fig. 3B genotype): recomputed 0.00111; printed 0.0011.
- chk-9, t(13) = -2.160 (Fig. 3H AMPA/NMDA; the kernel uses the absolute value): recomputed 0.05003; printed 0.0501.
- chk-10, F(1,45) = 10.02 (Fig. 5D genotype): recomputed 0.00278; printed 0.0028.
- chk-11, t(19) = 2.656 (Fig. 5K unpaired): recomputed 0.01560; printed 0.0156.
- chk-12, F(1,23) = 37.974 (Fig. 7F): recomputed 2.75e-06; printed p < 0.001.
- chk-13, F(1,28) = 4.621 (Fig. 6C genotype): recomputed 0.04037; printed 0.0404.

The stated sample sizes that generate these degrees of freedom are consistent with the legends when the legend counts are read as units of analysis. For example, Fig. 1E has 12 plus 10 mice, giving 22 minus 2 equals 20; Fig. 2C has 6, 7, 5 and 4 mice, giving 22 minus 4 equals 18; Fig. 3B has 15 plus 16 neurons, giving 31 minus 2 equals 29.

Hand recomputations of nonparametric tests (not kernel checks, not counted): the Mann-Whitney U of 0 with n = 6 and 7 (Fig. 2H) has an exact two-sided p of 2 divided by C(13,6) = 0.001166, printed 0.0012. The Wilcoxon statistics of -91 with n = 13 (Fig. 7C, mCherry) and -78 with n = 12 (Fig. 7C, hM4Di) have exact two-sided p values of 2 divided by 2^13 = 0.000244 and 2 divided by 2^12 = 0.000488, printed 0.0002 and 0.0005. The Mann-Whitney U of 37 with n = 13 and 12 (Fig. 6B) gives a normal-approximation two-sided p of 0.0257, matching the printed value.

The remaining nonparametric values reproduce only approximately from the printed statistics under a normal approximation without tie correction. Fig. 3C (U = 112; approximately 0.752, printed 0.7625), Fig. 3E (U = 20; approximately 0.0205, printed 0.0199), Fig. 5H (U = 72; approximately 0.0211, printed 0.022), Fig. 6G (U = 31; approximately 0.0312, printed 0.0317), and Fig. 6H (U = 221 with n = 25 and 34 slices; approximately 0.0018, printed 0.0014). The Fig. 3D Kolmogorov-Smirnov statistic D = 0.05046 with 2520 and 5414 events gives an asymptotic p of 0.000315, printed 0.000297. Tie structure and the exact test variant are not reported, so these are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The paper's proposed mechanism is a chain: mPFC hyperexcitability, increased mPFC-to-dMSN drive, enhanced dMSN-to-CIN inhibition, reduced CIN firing and ACh release, and impaired reversal. The counterfactual test in the paper is chemogenetic inhibition of the same projection. Under the paper's account, inhibition should reverse the downstream changes. The printed reversal-index comparison (Fig. 7F, F(1,23) = 37.974) is far from the decision boundary, so rounding of the statistic cannot change its conclusion.

Sensitivity at the 0.05 boundary is tighter for two results. For the AMPA/NMDA comparison (Fig. 3H), a t value of 2.160 on 13 degrees of freedom gives a two-sided p of 0.05003. Allowing the printed t to vary within its rounding interval of 2.1595 to 2.1605 gives p values between 0.04999 and 0.05008. The printed 0.0501 lies at the upper edge of that range, so the printed values are consistent with each other but barely. The Results text nonetheless describes this ratio as "elevated". The printed p is above the paper's own alpha of 0.05.

For the Wilcoxon comparison in Fig. 7E (mCherry), the printed W is read as the sum of signed ranks (positive rank sum minus negative rank sum), the convention under which the Fig. 7C values reproduce: W = -91 with n = 13 and W = -78 with n = 12 are the largest possible magnitudes for those n and give exact two-sided p values of 0.000244 and 0.000488 (derived), printed 0.0002 and 0.0005. Under the same convention, W = 55 with n = 13 means rank sums of 73 and 18 (73 + 18 = 91, 73 - 18 = 55). The exact two-sided p for a smaller rank sum of 18 with n = 13 is 0.0574 (derived), which matches the printed 0.057. Reading W = 55 as a single rank sum instead would give an exact two-sided p of about 0.54, which the Fig. 7C values rule out as the convention used. The value is close to the 0.05 boundary but on the same side as printed.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the statistics is unit-of-analysis inflation. Several panels give neuron, slice, or event counts as n (for example Fig. 3D uses 2520 and 5414 events from 3 mice per genotype; Fig. 3B uses 15 and 16 neurons from 3 and 5 mice). The reported degrees of freedom match the neuron or slice counts, so the printed statistics are internally consistent with that unit. A mouse-level analysis would have fewer degrees of freedom and would give different p values. The audit cannot determine from the printed values which unit the authors intended to test at, and this is recorded as a limitation rather than a discrepancy.

A second explanation concerns the AMPA/NMDA claim. The printed p of 0.0501 does not meet the paper's stated threshold of 0.05, yet the Results and the legend describe the ratio as higher or elevated. The alternative reading, that the comparison is non-significant at the stated alpha, is supported by the printed statistic itself.

A third point concerns the legend wording for Fig. 4D, 4H and 4I, which gives one combined count such as "n = 10 neurons from 4 mice (Ctrl and 5xFAD)". The degrees of freedom (for example F(1,18) for Fig. 4H) match 10 neurons per group, not 10 in total, so the combined wording is ambiguous but consistent with the per-group reading.

Fig. 7E is discussed under discrepancies below. The paper's conclusions about cause, circuit specificity and rescue depend on pharmacology, viral specificity and controls that this arithmetic audit does not evaluate.

## Limitations & Scope of Verdict

The verdict covers only the statistics printed in figure legends and Results sentences that the kernel could recompute. It does not re-analyse any raw data, because the Source Data file was not in the cache. It does not evaluate the GLMM and mixed-effects analyses (Fig. 1E is named as a mixed-effects model and Fig. 4D as a GLMM), the Greenhouse-Geisser epsilon values, the adjusted post-hoc P values, or the multiple-comparison adjustments that the legends mention without printing. The Results sentences about devaluation indices and reversal indices are not recomputable without the underlying values.

Discrepancies noted but not counted: (1) Fig. 7E, mCherry Wilcoxon W = 55 with n = 13: an earlier reading of W as a single rank sum gave an exact two-sided p of about 0.54; under the signed-rank-sum convention that reproduces Fig. 7C, W = 55 gives an exact two-sided p of 0.0574 (derived), matching the printed 0.057, so this is not a discrepancy. (2) Fig. 3H, the AMPA/NMDA comparison is described as elevated at a printed p of 0.0501; this is a wording question, not a p mismatch. (3) Fig. 4E, the interaction F(1.639, 37.70) = 4.298 gives an exact p of 0.02726, printed 0.0272, a difference of about 0.00006. (4) The nonparametric approximations listed above differ from the printed values by about 0.01 for Fig. 3C and by less than 0.001 for the others, under a normal approximation without tie correction.

REPRODUCED_CLEAN here means that the thirteen printed t and F statistics reproduce from their printed degrees of freedom at the printed precision, and that no confirmed arithmetic impossibility was found. It does not state that the biological conclusions follow.
