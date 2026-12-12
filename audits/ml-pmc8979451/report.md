# Audit Report: Interactions between sensory prediction error and task error during implicit motor learning.

- Work ID: `ml-pmc8979451`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pcbi.1010005`
- PMCID: `PMC8979451`
- Journal: PLoS computational biology

## Target Work & Canonical Source Anchors

The target is a computational and behavioral study published in PLoS Computational Biology in 2022 (DOI 10.1371/journal.pcbi.1010005). It reports four reaching experiments on implicit motor recalibration, in which clamped visual feedback (sensory prediction error, SPE) and target jumps (task error, TE) were varied separately and together. The canonical source is the PMC JATS XML record, pinned by the SHA-256 value below. The Results text is the only source of numeric test statistics used here. Table 2 (model-free means, with printed p-values but no test statistics) and Table 4 (R-squared and AIC values without residual data) were examined but not recomputed.

- `pmc_pmc8979451` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8979451&retmode=xml` (SHA-256: `a73ddcc01a23c394f548825e4f196e1cff7046423c823a76e6a4ed98ba06f2ea`)

The study's data deposit (a public GitHub repository named in the editorial metadata) was not accessed, so no value was checked against raw data. Every value in this report is either printed in the paper or derived by the audit from a printed value. Derived values are the two-tailed and one-tailed p-values and the rounding-bound ranges. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Results report three statistics that are checked here. Each is a test statistic with degrees of freedom and a printed p-value.

- Exp 1, TE-only trials: "participants exhibited no reliable change in hand angle in response to the TE ( Fig 2D ; β = 0.0±0.0; t (212) = 0.6, p = 0.69, D = 0.1)." (Results, `sec002`)
- Exp 2, Set A TE-only trials: "Set A: β = 0.0±0.1; t (196) = 0.5, p = 0.62, D = 0.1" (Results, `sec002`)
- Exp 3, no-interaction term: "no interaction: = 0.4±0.0; F (3,294) = 0.1, p = 0.96, η 2 = 0" (Results, `sec002`)

The Methods describe the models. For Exps 2 and 3 the quote is "in Exps 2 and 3 to a linear regression with target jump size and task set as main effects. Post-hoc contrasts were performed using two tailed t-tests, and P values were Bonferroni corrected." For Exp 1 the quote is "Each participants' data were submitted to a linear regression with perturbation size (Exp 1: 0, ±4°, ±16°; Εxp 2, Set A: 0, ±4°; Exp 2, Set B: 0, ±4°, ±8°) and perturbation type".

## Deterministic Forensic Verification

Three printed statistics were examined. Two are sealed as nhst checks and reproduce. The third was examined and is reported below as an unresolved item that is not counted.

1. Check `chk-1` (F(3,294) = 0.1, printed p = 0.96). The recomputed p from the F distribution is 0.9600. Verdict: REPRODUCED_CLEAN.
2. Check `chk-2` (Exp 2 Set A, t(196) = 0.5, printed p = 0.62). The recomputed two-tailed p is 0.6176, which rounds to 0.62 at two decimals. Verdict: REPRODUCED_CLEAN.
3. Uncounted item (Exp 1 TE-only, t(212) = 0.6, printed p = 0.69). The recomputed two-tailed p is 0.5491, and the printed p is outside the rounding bounds described in the next section. This item was initially sealed as a provisional finding and was removed at review because a benign transcription explanation could not be excluded (see the falsification section).

The precheck flagged two other minor drifts. Both were examined and are reproducible within rounding bounds, so neither was sealed. For Set B, t(196) = -0.4 with printed p = 0.72 has a two-tailed p range of 0.6532 to 0.7267 across t from -0.45 to -0.35, which contains 0.72. For F(1,438) = 0.9 with printed p = 0.35, the p range across F from 0.85 to 0.95 is 0.3303 to 0.3571, which contains 0.35.

Two further observations were not counted. The Exp 2 and 3 Methods state that P values were Bonferroni corrected, but the printed t(77) = 2.6 with p = 0.01 equals the uncorrected two-tailed value of 0.0112. Under two or three comparisons, a Bonferroni value would be 0.0223 or 0.0335. The contrast family is not described, so this was not counted. The Exp 1 statistic reports df 212, while Table 1 lists 12 in-person and 87 online participants for Exp 1. The description of a per-participant regression does not explain df 212, so the test family for that statistic is not fixed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the uncounted Exp 1 item, the printed statistic t = 0.6 at df 212 gives a two-tailed p of 0.5491. If the statistic is rounded to one decimal, the true t lies between 0.55 and 0.65, and the two-tailed p lies between 0.5164 and 0.5829. The printed value 0.69 is outside that range. A two-tailed p of 0.69 at df 212 would require t = 0.3994, which would print as 0.4 rather than 0.6. Across all t between 0.55 and 0.65 and all df from 30 to very large values, the two-tailed p stays between 0.5157 and 0.5864. The one-tailed values at t = 0.6 are 0.2746 (upper) and 0.7254 (lower). The lower-tail range over the rounding bounds is 0.7086 to 0.7418, which also excludes 0.69.

For chk-1 and chk-2, the rounding bounds include the printed p-values. For chk-1, F between 0.05 and 0.15 gives p between 0.9296 and 0.9852. For chk-2, t between 0.45 and 0.55 gives p between 0.5829 and 0.6532. The sensitivity analysis therefore supports these two values as printed.

## Falsification Checks & Alternative Explanations

For the uncounted Exp 1 item, the alternative explanations were examined in turn. The model description for Exp 1 is a linear regression on each participant's data, with no multiplicity adjustment stated for that statistic. The Bonferroni statement is limited to Exps 2 and 3, so an adjusted value would not explain the printed p-value unless a factor near 1.26 were applied to the two-tailed value, which the paper does not describe. The one-tailed explanation was tested and does not match. The df of 212 is not explained by the printed participant counts.

The most likely explanations are a transcription or typesetting error in the printed statistic or p-value, or a different test or df than the one described. A printed t of 0.4 at df 212 gives a two-tailed p of 0.6896, which matches the printed 0.69, so a one-digit slip in the statistic would account for the whole difference. Because that benign explanation cannot be excluded from the printed text, and the df of 212 leaves the test family unfixed, the item is not counted as a defect. The author data deposit might resolve the question, but it was not accessed in this audit.

For chk-1 and chk-2 the methods quote covers the linear regression with two-tailed post-hoc t-tests. Alternative explanations such as a different model for the interaction term were not separately tested, because the printed values reproduce under the standard test.

## Limitations & Scope of Verdict

The verdict is a clean reproduction of two printed tests, F(3,294) = 0.1 and t(196) = 0.5. It does not certify the Exp 1 statistic t(212) = 0.6 with p = 0.69, which remains an unresolved internal inconsistency: the printed p cannot be reproduced from the printed statistic under any rounding or df tested, but a transcription slip (t = 0.4) fits exactly and was not ruled out. The Bonferroni observation for t(77) = 2.6 is also left open. Neither item changes a significance conclusion.

The audit covered three Results statistics, plus the rounding bounds of two precheck flags. It did not recompute the model-based Table 4 values, the model-free Table 2 p-values (which lack test statistics), or any bootstrap confidence interval. No raw data were used.
