# Audit Report: Inherited determinants of Crohn's disease and ulcerative colitis phenotypes: a genetic association study

- Work ID: `nutr-pmc4714968`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(15)00465-1`
- PMCID: `PMC4714968`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is an international genotype-phenotype association study of inflammatory bowel disease (29,838 patients after quality control) published in The Lancet (DOI `10.1016/s0140-6736(15)00465-1`, PMCID `PMC4714968`, 2016), indexed under `nutrition-epi`. The canonical source anchor is the JATS XML full text (`pmc_pmc4714968`), verified by SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov ID applies because the work is a genetic association study.

All numbers audited here are taken directly from Tables 1 and 3 and the Methods and Results sections of the JATS XML.

## Audited Claims & Verbatim Quotes

Four claims were verified against the deterministic kernels:

1. Results HLA-DRB1*01:03 ileal versus colonic Crohn's disease odds ratio: "location was a colonic association with HLA-DRB1*01:03 (p=1·47 × 10 −23 ; ileal vs colonic odds ratio [OR] 0·32, 95% CI 0·29–0·41; ileocolonic vs colonic OR 0·47, 0·39–0·57)".
2. Results HLA-DRB1*01:03 ileocolonic versus colonic odds ratio in the same clause: "ileocolonic vs colonic OR 0·47, 0·39–0·57".
3. Table 3 NOD2 rs2066847 (p.L1007fsX) ileal versus colonic odds ratio: "2·50 (2·14–2·92)".
4. Table 1 non-missing sex counts by diagnosis: "Male 7227 (44%) 6339 (51%) ... Female 9257 (56%) 6027 (49%)".

## Deterministic Forensic Verification

Four kernel checks were run:

1. `chk-res-hla-drb1-ileal-or` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). The geometric midpoint of 0.29 and 0.41 is `sqrt(0.29 * 0.41) = 0.3448`. Across the printed rounding intervals `[0.285, 0.295]` and `[0.405, 0.415]`, the feasible geometric midpoint spans `0.3397` to `0.3499`, which does not overlap the rounding interval `[0.315, 0.325]` for the printed OR of `0.32` (asymmetry z = 0.8456). Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-res-hla-drb1-ileocolonic-or` (`table_ratio_and_subgroup`). The geometric midpoint of `[0.39, 0.57]` is `0.4715`, matching `0.47`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-nod2-l1007fsx-ileal` (`table_ratio_and_subgroup`). The geometric midpoint of `[2.14, 2.92]` is `2.4998`, matching `2.50`. All remaining Table 3 odds and hazard ratio intervals also satisfy log-scale symmetry. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-sex-by-diagnosis` (`contingency`). Non-missing sex counts sum to 16,484 for Crohn's disease and 12,366 for ulcerative colitis, and all four printed percentages (44%, 56%, 51%, 49%) reproduce at 0 decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In multinomial logistic regression with Wald confidence intervals (`exp(beta +/- 1.96 * SE)`), the log-scale distance from the lower bound to the OR equals the log-scale distance from the OR to the upper bound. For `0·32 (95% CI 0·29–0·41)`, `ln(0.32/0.29) = 0.0984` whereas `ln(0.41/0.32) = 0.2478`, a 2.52-fold asymmetry. Keeping `OR = 0.32` and `CI_high = 0.41`, exact log symmetry requires `CI_low = 0.32^2 / 0.41 = 0.250`, indicating that `0·29` is most plausibly a digit transcription error for `0·25` (or `0·32` / `0·41` was miscopied).

## Falsification Checks & Alternative Explanations

We checked the Methods section for any mention of profile-likelihood, Firth, or exact confidence interval construction that could yield asymmetric CIs on the log scale; none is disclosed, and all other multinomial and binary logistic ORs in Table 3 and the Results text (including `0·47 [0·39–0·57]` in the same sentence and `0·70 [0·64–0·76]` in the next sentence) are strictly log-symmetric. Given the cohort size (`3,878` ileal vs `2,933` colonic Crohn's disease cases), finite-sample profile-likelihood asymmetry would be negligible.

Three minor discrepancies in Table 1 were also observed: (a) ulcerative colitis age at diagnosis prints `Median (quartiles) 31 (22–24)`, placing the median `31` outside its own interquartile range `22–24` (likely a typo for `22–44`); (b) Crohn's disease missing sex prints `418 (3%)`, where `418/16,902 = 2.47%` (rounds to 2%) while `418/16,484 = 2.54%` (non-missing denominator, rounds to 3%); and (c) Crohn's disease colorectal (L2) prints `2933 (24%)`, where `2933/12,485 = 23.49%`. In Table 4, `Year of birth` (`beta = -0.010, SE = 0.005, p = 6.94e-2`) is consistent with 3-decimal rounding (for example `beta = -0.0098, SE = 0.0054` yields `p = 0.0695`) and is not flagged.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict rests on the deterministic log-scale CI impossibility of `0·32 (0·29–0·41)` for `HLA-DRB1*01:03` in the Results text, alongside the printed Table 1 IQR typo `31 (22–24)`. All primary genetic associations at `NOD2`, `MHC`, and `3p21 (MST1)`, all Table 3 confidence intervals, and the three-group continuum findings remain unaffected.
