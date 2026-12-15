# Audit Report: A blood RNA signature for tuberculosis disease risk: a prospective cohort study

- Work ID: `nutr-pmc5392204`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(15)01316-1`
- PMCID: `PMC5392204`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the prospective tuberculosis risk-signature study by Zak and colleagues (The Lancet, 2016; DOI `10.1016/s0140-6736(15)01316-1`), which derived a 16-gene blood RNA signature in the South African Adolescent Cohort Study (ACS) and validated it on untouched ACS test samples and independent adult household contacts from the GC6-74 cohorts in South Africa and The Gambia. The canonical source anchor in `source_snapshot.json` is the PubMed Central JATS XML (`pmc_pmc5392204`), verified by SHA-256 digest.

The JATS XML contains two tables (`T1` and `T2`) and three figure entries, plus references to two external supplementary files (`NIHMS773529-supplement-1.xlsx` and `NIHMS773529-supplement-01.pdf`) that were not bundled. All deterministic checks use printed participant counts in the Abstract (`abstract`) and Results (`S16`).

## Audited Claims & Verbatim Quotes

Three cohort-partition claims were anchored to exact verbatim passages in `PMC5392204_fullText.xml`:

1. ACS overall case-control count: the Abstract reports `46 progressors and 107 matched controls` identified from `6,363` screened adolescents.
2. ACS training-test split: `S16` reports `a training set of 37 progressors and 77 controls, and a test set of 9 progressors and 30 controls`.
3. GC6-74 validation cohorts: `S16` reports `43 progressors and 172 controls` in South Africa and `30 progressors and 129 controls` in The Gambia.

## Deterministic Forensic Verification

Three deterministic checks were run against the canonical JATS XML:

1. `chk-acs-train-test-contingency` (`contingency`): Verifies that the 2x2 table `[[37, 77], [9, 30]]` sums to row totals 114 (training) and 39 (test), column totals 46 (progressors) and 107 (controls), and grand total 153. Derived two-sided Fisher exact p is `0.422`. Verdict: REPRODUCED_CLEAN.
2. `chk-acs-abstract-conservation` (`supplement_conservation`): Verifies that training (114) and test (39) sample sizes conserve the 153 ACS participants implied by the Abstract. Verdict: REPRODUCED_CLEAN.
3. `chk-gc6-74-cohort-contingency` (`contingency`): Verifies the 2x2 GC6-74 validation counts `[[43, 172], [30, 129]]` summing to 215 South African and 159 Gambian participants (374 total). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All participant counts across the ACS training/test split and GC6-74 site cohorts conserve their printed totals with zero discrepancy. The training-to-test participant ratio is `114 / 39 = 2.92:1` (close to the 3:1 target ratio stated in Methods `S7` under separate randomization of progressors `37:9` and controls `77:30`). In GC6-74, the South African cohort matches the exact 1:4 case-to-control protocol (`172 / 43 = 4.00`), while The Gambia includes `129` controls for `30` progressors (`4.30` per case).

## Falsification Checks & Alternative Explanations

We checked Table 2 ROC AUC confidence intervals and printed ROC p-values against normal Wald intervals (`AUC = 0.686 [0.523, 0.849]`, `p = 0.018`; `AUC = 0.693 [0.536, 0.850]`, `p = 0.0095`). Derived Wald standard errors (`0.0832` and `0.0801`) yield two-sided normal p-values of `0.025` and `0.016` and one-sided p-values of `0.013` and `0.008`, consistent with non-parametric rank-based or permutation p-values rather than an arithmetic contradiction; these were not flagged.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict is limited to the three verified cohort-count and conservation checks in `PMC5392204_fullText.xml`. Individual sample-level expression values and confusion-matrix counts in the external supplementary files were not accessible for recomputation.

Discrepancies seen but not counted (no kernel-verifiable raw confusion-matrix denominators printed in the main XML): (a) ACS training-set specificity at the 61% threshold is printed as `80·6% (79·2–82·0)` in the Abstract and `S16` Results text (`at a specificity of 80·6% [Figure 3C and Table 1]`), whereas Table 1 (`T1`) prints `Specificity | -- | 80·0% (78·6, 81·4) | 61%`; (b) GC6-74 1–360 day specificity lower bound is printed as `82·8% (76·7–86)` in the Abstract versus `82·8% (78·7%,86%)` in Table 2 (`T2`).
