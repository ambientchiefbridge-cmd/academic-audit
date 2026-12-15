# Audit Report: Morphological suitability for endovascular repair, non-intervention rates, and operative mortality in women and men assessed for intact abdominal aortic aneurysm repair: systematic reviews with meta-analysis

- Work ID: `nutr-pmc5483509`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30639-6`
- PMCID: `PMC5483509`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the three systematic reviews and random-effects meta-analyses published by Ulug and colleagues in The Lancet (2017; 389: 2482-2491, DOI `10.1016/s0140-6736(17)30639-6`), registered with PROSPERO (`CRD42016043227`). Because this work is a systematic review and meta-analysis rather than an interventional clinical trial, no ClinicalTrials.gov trial registration discrepancy applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc5483509`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical values audited here are extracted directly from the Abstract, Results, and Table 1 of the JATS XML. Forest plots (Figures 1-4) and the supplementary appendix were not digitized or retrieved, so study-level effect weights inside the forest plots were not re-pooled.

## Audited Claims & Verbatim Quotes

Five primary quantitative claims were verified:

1. Pooled EVAR morphological suitability odds ratio (women vs men): "odds ratio [OR] 0·44, 95% CI 0·32-0·62" (`.//abstract`).
2. Pooled non-intervention rate odds ratio (women vs men): "OR 2·27, 95% CI 1·21-4·23" (`.//abstract`).
3. Pooled 30-day EVAR operative mortality odds ratio (women vs men): "OR 1·67, 95% CI 1·38-2·04" (`.//abstract`).
4. Pooled 30-day open-repair operative mortality odds ratio (women vs men): "OR 1·76, 95% CI 1·35-2·30" (`.//abstract`).
5. Neck-length relaxation counts in 251 women: "increased the suitability for EVAR from 63 (25%) women to 113 (45%) women" (`.//sec[@id='cesec60']`).

## Deterministic Forensic Verification

All five checks executed cleanly under the repository's deterministic kernels:

1. `chk-evar-suitability-or` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `0.32` and `0.62` is `0.445`, consistent with `0.44` within rounding. Verdict: `REPRODUCED_CLEAN`.
2. `chk-non-intervention-or` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.21` and `4.23` is `2.262`, consistent with `2.27` (`asymmetry_z < 0.02`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-evar-mortality-or` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.38` and `2.04` is `1.678`, consistent with `1.67`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-open-mortality-or` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.35` and `2.30` is `1.762`, overlapping the printed `1.76` rounding interval. Verdict: `REPRODUCED_CLEAN`.
5. `chk-evar-neck-relaxation-counts` (`contingency`). For `n = 251`, `63/251 = 25.10%` (`25%`) and `113/251 = 45.02%` (`45%`), matching both printed percentages. Verdict: `REPRODUCED_CLEAN`.

In addition, the pooled 30-day mortality probabilities reported in Results (`2.31% [1.99-2.68]`, `5.37% [4.18-6.88]`, `1.37% [1.12-1.68]`, and `2.82% [1.88-4.22]`) reproduce on the log-odds scale as described in Methods (`2.310%`, `5.372%`, `1.372%`, and `2.824%`), and the five woman-count subsets in the operative mortality review (`765 + 5421 + 2304 + 2438 + 148`) sum exactly to the stated `11 076` women.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the Methods' DerSimonian-Laird pooling on the log-OR scale, back-transformed pooled estimates must equal the geometric mean of their symmetric 95% confidence bounds apart from rounding of the bounds. Bound-rounding widths for the four pooled ORs are `0.019` (`0.436-0.455`), `0.012` (`2.256-2.268`), `0.014` (`1.671-1.685`), and `0.016` (`1.754-1.770`), confirming that each printed ratio sits within `0.008` of its log-scale midpoint.

## Falsification Checks & Alternative Explanations

Every Table 1 adjusted odds ratio quoted from the six previously published studies was also checked for log-scale symmetry and CI-versus-p-value consistency. Five of six rows (`Powell et al 2017`, `Ramanan et al 2013`, `Lo et al 2013`, `Mehta et al 2012`, and `Lowry et al 2016`) match their Wald p-values within rounding. In the row for `Mani et al (2013)`, Table 1 prints `OR 1.44 (1.01-2.04)` and `p = 0.008`, whereas the two-sided Wald p-value implied by the rounded bounds is `0.042`. Both values fall below `0.05` (no decision flip), and the values are cited from an external primary study rather than computed in this meta-analysis, so no defect is recorded.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four pooled meta-analysis ORs, the log-odds pooled mortality intervals, the cited counts and percentages in Results, and Table 1's reported ratio bounds. Individual study counts and weights displayed only in the graphical forest plots (Figures 1-4) and the online appendix were not extracted or re-pooled.
