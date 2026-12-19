# Audit Report: Your Morals Depend on Language

- Work ID: `psyc-pmc3997430`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0094842`
- PMCID: `PMC3997430`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The target paper (Costa et al., 2014) reports two experiments in which participants answered moral dilemmas in a native or a foreign language. Experiment 1 used the footbridge dilemma with four native/foreign language populations; the paper states N = 317 analysed, of whom 158 were assigned to the native tongue and 159 to a foreign language. Experiment 2 used the footbridge and switch dilemmas with 725 participants analysed, split into native Spanish speakers (397) and native English speakers (328). The paper has three tables and three figures.

The canonical source is the PMC JATS full text, retrieved as `pmc_pmc3997430` (`jats_xml`, SHA-256 `8720061036b2bf0a0155d6e284044870dfe1e1b0e0d45be47c5abc0790056173`). The JATS record lists one handling editor and dates of receipt 2013-12-11, acceptance 2014-03-04 and publication 2014-04-23. Precheck found no retracted references, no correction or retraction notices, and no supplementary files. The reference-integrity lookup returned an HTTP 400 response, so reference checks were not run.

## Audited Claims & Verbatim Quotes

The primary claim is the Experiment 1 pooled comparison. The paper states: "decisions in a foreign language was increased by more than half compared to the native tongue (from 20% to 33%; χ 2 (1, N = 317) = 6.9, p <.01, φ = .148)." The group sizes are stated as: "participants were randomly assigned to either their native tongue (N = 158) or a foreign language (N = 159)."

The Experiment 2 language-subgroup comparison is stated as: "more utilitarian decisions in English (47%) than Spanish (19%) when English was foreign ( χ 2 (1, N = 397) = 37.14, p <.0001; Figure 2 )." The same sentence states the Spanish-foreign comparison as "(40%) than English (18%) when Spanish was foreign ( χ 2 (1, N = 328) = 20.90, p <.0001)." The Figure 2 caption gives the group sizes: "Native Spanish speakers using Spanish (N = 200) or English (N = 197); native English speakers using English (N = 168) or Spanish (N = 160)."

## Deterministic Forensic Verification

Table 2 gives percentages without cell counts, and the paper does not print the native and foreign counts for each population. The audit therefore ran two kinds of check. The sealed kernel rows (chk-1 and chk-2) recompute each printed chi-square p-value from its printed statistic and degrees of freedom. A separate scratch computation derived whole-number counts from the printed percentages and group sizes and recomputed the chi-square values from those counts. The second kind is reported below as narrative only, because the contingency kernel requires printed cell counts as bound inputs and this paper does not print them.

Two kernel rows were run and sealed as `nhst` chi-square checks:

- chk-1 (Experiment 1 pooled, chi-square 6.9, df 1, printed p < .01): the kernel recomputes p = 0.0086 from the printed statistic, which satisfies the printed p < .01. Passes.
- chk-2 (Experiment 2 English-foreign subgroup, chi-square 37.14, df 1, printed p < .0001): the kernel recomputes p of about 1.1e-9, which satisfies the printed p < .0001. Passes.

Derived-count narrative (not sealed). For the Experiment 1 pooled comparison, the native count is 31 or 32 of 158 and the foreign count is 52 or 53 of 159, both implied by the printed 20% and 33%. The uncorrected Pearson chi-square for the pair (32, 53) is 6.909, matching the printed 6.9. For the English-foreign subgroup, the counts 37 of 200 and 93 of 197 reproduce the printed 37.14 exactly (Pearson, p about 1.1e-9). The paper does not name a continuity correction; under Yates correction the (32, 53) pair gives 6.26 and p = 0.0124, which would not satisfy the printed p < .01.

Rows examined but not sealed, with reasons:

- Experiment 2 Spanish-foreign subgroup, chi-square 20.90 (printed). Derived counts are 64 of 160 (40%) and 30 or 31 of 168 (18%). The uncorrected Pearson chi-square over the two candidates is 18.49 to 19.65, and the Yates-corrected range is 17.46 to 18.59. The printed 20.90 lies outside both ranges. The printed p < .0001 holds for every candidate, so the significance decision is unchanged. This is recorded as a discrepancy and not counted.
- Experiment 2 footbridge, chi-square 57.3 (printed, N = 725, derived counts 65 to 68 of 368 native and 156 to 158 of 357 foreign). The printed value lies inside the 53.98 to 60.18 range but no integer pair reproduces 57.3 to one decimal; the nearest pair (67 of 368, 158 of 357) gives 57.46. The printed p < .001 holds. Not counted.
- Experiment 2 switch dilemma, chi-square 0.03 and p = .85 (printed). A chi-square of 0.03 at df 1 gives p of about 0.86. The difference is 0.01 in p and does not change the decision. Not counted.
- Experiment 1 without the Hebrew group, 21% vs 31%, chi-square 4.0, N = 299. The per-cell counts for the 18 Hebrew participants are not printed, so this row was not recomputed (status unavailable).
- Experiment 1 Table 2 per-population rows and weighted averages. Per-cell counts are not printed and the weighting scheme is not stated, so these rows were not recomputed (status unavailable).
- Table 3 header gives "Native Spanish Speakers (N = 197)", while the text and Figure 2 caption give 397 native Spanish speakers (200 using Spanish, 197 using English). Recorded as a header discrepancy and not counted.

Rows ran: 2 kernel rows (chk-1, chk-2), both sealed. Rows examined in total: 8 claim rows with inventory entries (the 2 sealed, 4 inconclusive entries not counted, 2 unavailable entries), plus the abstract and supplement, which were untested. No conservation or sibling-split check was counted, so the sibling-variable rule for conservation checks does not apply.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the paper's stated mechanism, reduced emotional response in a foreign language leading to more utilitarian choices. It is a restatement of the paper's argument. The audit did not test the mechanism; it tested only whether the printed statistics follow from the printed percentages and group sizes.

Sensitivity to the count choice is the main bound. For the Experiment 1 pooled comparison, the native count is 31 or 32 of 158 and the foreign count is 52 or 53 of 159, which gives Pearson chi-square values from 6.31 to 7.65 and p values from 0.0057 to 0.0120. The printed 6.9 falls inside that range and matches (32, 53) at the printed precision. The pair (32, 52) gives p = 0.0120, above the printed threshold of .01, so the printed p < .01 depends on the count choice as well as the test variant.

For the Experiment 2 English-foreign subgroup, the Spanish-native count is 37 or 38 of 200 (37 is 18.5% and sits on the rounding boundary) and the foreign count is 92 or 93 of 197. The Pearson range is 34.58 to 37.14. The printed 37.14 matches (37, 93) at the printed precision.

For the Spanish-foreign subgroup, the printed 20.90 is outside the derived range, as stated above. The audit did not derive any count pair that reproduces it.

## Falsification Checks & Alternative Explanations

Alternative count pairs. The count-based narrative was tested over every integer pair consistent with the printed percentages. For the Experiment 1 pooled comparison, three of the four candidate pairs give p < .01 under the uncorrected test, and only the pair (32, 53) reproduces the printed 6.9. For the English-foreign subgroup, the printed 37.14 is reproduced by (37, 93), and the p-value holds across all candidates.

Alternative test variants. The Yates-corrected p for the Experiment 1 pooled comparison is 0.0124 under (32, 53), which does not satisfy the printed p < .01. The paper does not state whether a continuity correction was used. The printed 6.9 is reproduced by the uncorrected Pearson value for (32, 53) and not by any Yates-corrected candidate (5.69 to 6.96, none of which rounds to 6.9), and the printed phi of .148 equals the square root of 6.9 divided by 317 (0.1475), so the printed statistic is read as the uncorrected chi-square. The sealed nhst rows use the printed statistic directly and do not depend on the count choice.

Alternative explanations in the paper, such as random responding, a cultural-norms account, and a proficiency effect, were not tested by this audit. The paper's own switch-dilemma result and its cross-language design bear on those explanations, but recomputing them requires per-cell counts that are not printed. They are outside the scope of this verdict.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to two sealed checks, which are the minimum required for that verdict. Both sealed checks recompute p from the printed statistic and degrees of freedom and do not depend on derived counts or on the test variant. Reading the printed statistics as uncorrected Pearson chi-square values rests on the derived-count narrative, because the paper does not name its chi-square variant; under a Yates correction with the reproducing counts, the Experiment 1 pooled p would be 0.0124 rather than below .01. The Experiment 2 Spanish-foreign chi-square of 20.90 is recorded here as a discrepancy and is not counted; the audit did not determine whether it reflects a typographical error or a different analysis. The supplementary files were not available (precheck found none). The reference-integrity lookup failed with HTTP 400, so no citation checks were run. Table 2 cell counts and the Hebrew-group split are not printed, which limits recomputation for Experiment 1.
