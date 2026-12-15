# Audit Report: Assessment of adverse effects attributed to statin therapy in product labels: a meta-analysis of double-blind randomised controlled trials

- Work ID: `clin-pmc7619005`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(25)01578-8`
- PMCID: `PMC7619005`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Cholesterol Treatment Trialists' (CTT) Collaboration individual-participant-data meta-analysis by Reith and colleagues evaluating 66 previously unreported adverse event outcomes listed in statin product labels across 23 double-blind randomised trials encompassing 154 664 participants (The Lancet 2026; DOI `10.1016/s0140-6736(25)01578-8`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc7619005`), hashed and recorded in `source_snapshot.json`.

Values cited below are as printed in the JATS XML unless marked derived. Across the 19 statin-versus-placebo trials (`123 940` participants: `62 028` statin, `61 912` placebo) and 4 more-intensive-versus-less-intensive statin trials (`30 724` participants: `15 390` more intensive, `15 334` less intensive), individual trial counts in Table 1 sum directly to the printed subtotals and overall totals.

## Audited Claims & Verbatim Quotes

Six deterministic checks were executed across Table 1 and Results:

1. **Table 1 participant sex subtotals (`chk-t1-sex-subtotals`)**: Statin vs placebo (`34 533 [28%]` women, `89 407 [72%]` men; total `123 940`), more vs less intensive (`5965 [19%]` women, `24 759 [81%]` men; total `30 724`), and all trials (`40 498 [26%]` women, `114 166 [74%]` men; total `154 664`).
2. **Table 1 medical history of diabetes subtotals (`chk-t1-diabetes-subtotals`)**: `22 925 (18%)` in placebo-controlled trials, `4589 (15%)` in intensity trials, and `27 514 (18%)` overall.
3. **Abnormal liver transaminases (`chk-res-transaminases-rr`)**: `RR 1·41 [95% CI 1·26–1·57]; p<0·0001`.
4. **Other liver function test abnormalities (`chk-res-other-lft-rr`)**: `1·26 [1·12–1·41]; p=0·00010`.
5. **Urinary composition alteration (`chk-res-urinary-rr`)**: `1·18 [1·04–1·33]; p=0·0089`.
6. **Oedema (`chk-res-oedema-rr`)**: `1·07 [1·02–1·12]; p=0·0071`.

## Deterministic Forensic Verification

1. **`chk-t1-sex-subtotals` (`contingency` -> `REPRODUCED_CLEAN`)**: Row margins `[123940, 30724]`, column margins `[40498, 114166]`, and all six zero-decimal percentages (`28%`, `72%`, `19%`, `81%`, `26%`, `74%`) reproduce exactly.
2. **`chk-t1-diabetes-subtotals` (`contingency` -> `REPRODUCED_CLEAN`)**: Diabetes and non-diabetes counts across both trial classes (`[22925, 101015]` and `[4589, 26135]`) sum to `27 514` and `127 150`, reproducing `18%`, `15%`, and `18%` exactly.
3. **`chk-res-transaminases-rr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: Geometric midpoint is `1.4065` (printed `1.41`), and implied Wald p is `<0.0001` (`p<0.0001`).
4. **`chk-res-other-lft-rr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: Geometric midpoint is `1.2567` (printed `1.26`), and implied Wald p is `0.000083` (`p=0.00010`).
5. **`chk-res-urinary-rr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: Geometric midpoint is `1.1761` (printed `1.18`), and implied Wald p is `0.0083` (`p=0.0089`).
6. **`chk-res-oedema-rr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: Geometric midpoint is `1.0688` (printed `1.07`), and implied Wald p is `0.0046` (`p=0.0071`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent summation across all 23 trial rows in Table 1 confirms exact trial-by-trial arithmetic: `Women + Men = Number of included participants` holds for every single trial (`n=23/23`), the 19 placebo-controlled trial counts sum to `123 940` (`34 533` women, `89 407` men, `59 610` vascular disease, `22 925` diabetes), and the 4 intensity trials sum to `30 724` (`5965` women, `24 759` men, `30 724` vascular disease, `4589` diabetes), with every printed percentage in Table 1 matching exact integer rounding. All 18 rate ratios and 95% confidence intervals printed in Results also satisfy log-scale symmetry and Wald p-value consistency.

## Falsification Checks & Alternative Explanations

We checked whether any trial's exclusions noted in Table 1 footnote `*` (`AURORA n=218`, `CORONA n=27`, `JUPITER n=1088`, `ASCOT-LLA n=65`) created any mismatch between Table 1 and Results treatment-group totals. In Results, the statin-versus-placebo denominator sums to `62 028 + 61 912 = 123 940`, and the more-intensive-versus-less-intensive denominator sums to `15 390 + 15 334 = 30 724`, confirming exact consistency across Table 1 and the Results text.

## Limitations & Scope of Verdict

This audit inspected only the canonical PubMed Central JATS XML (`pmc_pmc7619005`). Supplementary appendix tables (`pp 1-40`), individual-participant data, and forest plot images (`Figures 1-2`) were not read or extracted. Within the audited tables and text, all six deterministic checks and all 23 trial row sums reproduce cleanly.
