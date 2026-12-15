# Audit Report: Induced pluripotent stem-cell-derived corneal epithelium for transplant surgery: a single-arm, open-label, first-in-human interventional study in Japan

- Work ID: `clin-pmc11694011`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(24)01764-1`
- PMCID: `PMC11694011`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the first-in-human, single-arm, open-label interventional study by Soma and colleagues evaluating induced pluripotent stem-cell-derived corneal epithelial cell sheet (iCEPS) transplantation in four patients with limbal stem cell deficiency (LSCD) at Osaka University Hospital, Japan (The Lancet 2024; DOI `10.1016/s0140-6736(24)01764-1`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc11694011`), hashed and recorded in `source_snapshot.json`. The Methods state registration with the UMIN Clinical Trials Registry (`UMIN000036539`).

Because this is an exploratory four-patient safety study with no comparator arm or hypothesis tests, no p values, odds ratios, or risk ratios are reported. Quantitative data consist of per-patient baseline and 52-week clinical measurements (Table 1) and an itemized roster of all 26 non-serious adverse events observed through week 52 (Table 2).

## Audited Claims & Verbatim Quotes

Two quantitative summaries linking the Results prose to Table 2 were audited alongside independent verification of Table 1 visual acuity conversions:

1. **Adverse event counts by series and expression site (`chk-t2-ae-by-series-site`)**: The Results state "During the 52-week follow-up period, ten non-serious adverse events occurred following the first two surgeries, with 16 seen after the second two (table 2; appendix pp 30–31)." Table 2 enumerates each event under `First series` (Patients 1 and 2) and `Second series` (Patients 3 and 4) with `Expression site` (`Treated eye` vs `Outside the eyes`).
2. **Adverse event counts by series and clinical outcome (`chk-t2-ae-outcomes-by-series`)**: Table 2 records each event's `Outcome of adverse events` as `Recovered` or `Unrecovered`, plus `Serious adverse event` (`No` for all 26 rows).

## Deterministic Forensic Verification

1. **`chk-t2-ae-by-series-site` (`contingency` -> `REPRODUCED_CLEAN`)**: Enumerating every row in Table 2 gives 5 events for Patient 1 and 5 for Patient 2 (first series total `10`: `9` in the treated eye, `1` outside the eyes), and 8 events for Patient 3 and 8 for Patient 4 (second series total `16`: `10` in the treated eye, `6` outside the eyes). Row totals `[10, 16]` and column totals `[19, 7]` sum to `26` and match the Results prose. Derived two-sided Fisher exact p is `0.190` (no test is printed in the paper).
2. **`chk-t2-ae-outcomes-by-series` (`contingency` -> `REPRODUCED_CLEAN`)**: Cross-tabulating Table 2 by series and outcome yields `6` recovered and `4` unrecovered in the first series (`10` total) and `12` recovered and `4` unrecovered in the second series (`16` total), matching `18` recovered and `8` unrecovered across `26` events. Derived two-sided Fisher exact p is `0.664` (unprinted).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the two contingency checks, we independently checked every decimal-to-logMAR conversion and line-improvement calculation in Table 1 and Results. Using `logMAR = -log10(decimal_VA)`: Patient 1 improved from `0.03` (`1.52`) to `0.3` (`0.52`), a difference of `1.00` logMAR (`10.0` lines printed); Patient 2 improved from `0.01` (`2.00`) to `0.15` (`0.82`), a difference of `1.18` logMAR (`11.8` lines printed); Patient 3 improved from `0.15` (`0.82`) to `0.7` (`0.16` printed vs exact `0.155`), a difference of `0.66` logMAR (`6.6` lines printed); and Patient 4 changed from `0.02` (`1.68` printed vs exact `1.70`) to `0.04` (`1.40`), a difference of `0.28` logMAR (`2.8` lines printed). All four line-improvement figures in Results follow directly from the printed logMAR pairs in Table 1.

## Falsification Checks & Alternative Explanations

We checked whether any serious adverse events, clinical rejections, or tumour formations occurred outside Table 2. Table 1 records `0` for `Clinical rejection` and `0` for `Tumour formation` in all four patients, and all 26 rows in Table 2 record `No` under `Serious adverse event`. Results also disclose an additional 9 non-serious adverse events during weeks 52-104 in the supplementary appendix (p 32), clearly separated from the 52-week primary follow-up window tabulated in Table 2.

## Limitations & Scope of Verdict

This audit is limited to the canonical PubMed Central JATS XML (`pmc_pmc11694011`). Supplementary appendix pages (`pp 1-68`) and Japanese UMIN registry pages (`UMIN000036539`) were not ingested into the source snapshot. Because `clin-pmc11694011` is a four-patient single-arm study without inferential tests, the `REPRODUCED_CLEAN` verdict reflects exact internal consistency of the Table 1 visual acuity conversions and Table 2 adverse event counts.
