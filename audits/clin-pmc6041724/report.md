# Audit Report: Management of multimorbidity using a patient-centred care model: a pragmatic cluster-randomised trial of the 3D approach

- Work ID: `clin-pmc6041724`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31308-4`
- PMCID: `PMC6041724`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the pragmatic cluster-randomised controlled trial of the 3D multimorbidity care model published in The Lancet (DOI 10.1016/s0140-6736(18)31308-4), registered at ISRCTN (ISRCTN06180958). The canonical anchor is the PubMed Central JATS XML full text (`pmc_pmc6041724`), recorded with its SHA-256 hash in `source_snapshot.json`.

A total of 1546 patients across 33 general practices were assigned to usual care (`n=749`, 17 practices) or the 3D intervention (`n=797`, 16 practices). The primary outcome was health-related quality of life (EQ-5D-5L) at 15 months, which showed no difference between groups (`adjusted difference 0.00, 95% CI -0.02 to 0.02; p=0.93`). No figures were digitized and no supplementary appendix files were retrieved.

## Audited Claims & Verbatim Quotes

Six deterministic checks target Table 1 baseline sex counts (`377` vs `372` in usual care; `406` vs `391` in intervention), Table 2 written care plan counts (`91/623 [15%]` vs `141/623 [23%]`) and odds ratios (`1.97 [1.32 to 2.95]; p=0.0010` and `1.85 [1.44 to 2.38]; p<0.0001`), and Results mortality statistics (`46/797` vs `32/749`, `chi2 1.811; p=0.18`; `Cox HR 1.39, 95% CI 0.92-2.08; p=0.11`). Exact verbatim locators are recorded in `proof.json`.

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (`contingency`): Sex counts sum to `749` (usual care) and `797` (intervention), and all four percentages (`50%`, `50%`, `51%`, `49%`) match exact rounding at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-care-plan-counts` (`contingency`): Written care plan counts `91/623` (`14.61%`) and `141/623` (`22.63%`) round to `15%` and `23%`. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-or-care-plan` (`table_ratio_and_subgroup`): Adjusted OR `1.97` (`1.32-2.95`) has geometric midpoint `1.973` and implied Wald p `0.0009` (printed `0.0010`). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-or-priorities` (`table_ratio_and_subgroup`): Adjusted OR `1.85` (`1.44-2.38`) has geometric midpoint `1.851` and implied Wald p `1.6e-6` (`<0.0001`). Verdict: REPRODUCED_CLEAN.
5. `chk-deaths-chi2-nhst` (`nhst`): Recomputing the 1-df chi-squared test for `chi2 = 1.811` yields `p = 0.1784` (printed `0.18`), and the 2x2 table (`46/797` vs `32/749`) yields `chi2 = 1.8117`. Verdict: REPRODUCED_CLEAN.
6. `chk-deaths-cox-hr` (`table_ratio_and_subgroup`): Cox HR `1.39` (`0.92-2.08`) has geometric midpoint `1.383` and implied Wald p `0.1136` (printed `0.11`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining Table 2 ordinal and logistic odds ratios (`0.84 [0.67-1.05]`, `1.48 [1.18-1.85]`, `1.57 [1.19-2.08]`) and incidence rate ratios (`1.02 [0.97-1.06]`) as well as Table 3 process-of-care IRRs (`1.04`, `1.13`, `1.37`, `1.04`, `1.02`) have log-scale geometric midpoints within `0.01` of the printed point estimates.

## Falsification Checks & Alternative Explanations

Discrepancy seen and not counted: in Table 3, the row `Median number of hospital admissions` prints `1.04 (0.84 to 1.30); p=-0.71` with an en-dash before `0.71`. Recomputing the two-sided Wald p-value from the printed IRR (`1.04`) and 95% CI (`0.84 to 1.30`) gives `z = 0.352` and `p = 0.725`, confirming that `0.71` is the intended non-significant p-value and that the leading en-dash is a typographical insertion rather than a statistical contradiction or significance flip.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the six verified checks across Table 1, Table 2, and the Results mortality section. Multi-level linear beta-coefficients and multiple-imputation primary EQ-5D-5L estimates depend on patient-level covariates and clustering matrices not present in the XML and were not recomputed.
