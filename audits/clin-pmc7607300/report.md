# Audit Report: Ambulatory management of primary spontaneous pneumothorax (RAMPP)

- Work ID: `clin-pmc7607300`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31043-6`
- PMCID: `PMC7607300`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the RAMPP multicentre, open-label, randomised controlled trial across 24 UK hospitals published in The Lancet (DOI 10.1016/s0140-6736(20)31043-6). Between August 27, 2015, and March 12, 2019, 236 adults with symptomatic primary spontaneous pneumothorax were randomly assigned 1:1 to ambulatory care using a Pleural Vent device (n=117) or guideline-based standard care (n=119). The canonical local anchor is the PMC JATS XML (`pmc_pmc7607300`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial was prospectively registered with ISRCTN (ISRCTN79151659) on Aug 6, 2015, prior to recruitment.

## Audited Claims & Verbatim Quotes

Four deterministic contingency checks were anchored to verbatim excerpts from Tables 1, 4, and 5 and the Results section:

1. Table 1 baseline cardiovascular disease counts: ambulatory care `No 113 (97%)`, `Yes 3 (3%)`, `Missing 1 (1%)` (n=117), versus standard care `No 100 (100%)` (header `n=119`, with `Yes` and `Missing` marked `..`).
2. Table 4 secondary outcome `Patients requiring additional procedure`: ambulatory care `114` available, `24 (21%)`; standard care `113` available, `42 (35%)`, `p=0.0075`. In the Results paragraph immediately preceding Table 4, the text states `40 (33.6%) of 119 patients who received standard care required one or more further pleural procedures (table 4)`.
3. Table 1 baseline gender counts: `21 (18%)` female and `96 (82%)` male in ambulatory care (`n=117`) vs `22 (18%)` female and `97 (82%)` male in standard care (`n=119`).
4. Table 5 overall adverse events: `64 (55%)` of 117 in ambulatory care vs `46 (39%)` of 119 in standard care (`p=0.0135`).

## Deterministic Forensic Verification

Two checks confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` and two control checks returned `REPRODUCED_CLEAN`.

- `chk-t1-cardiovascular-margin` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 1, the standard-care column specifies `n=119`, and all other baseline comorbidity rows sum to 119 (for example, `Renal disease: No 117, Yes 2`). Printing `100 (100%)` for `No` leaves 19 participants unaccounted for, and `100/119` equals `84.03%`, not `100%`.
- `chk-t4-additional-procedure` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): Recomputing Pearson's chi-square on `24/114` versus `42/113` yields `p=0.007509`, matching the printed `p=0.0075` and confirming `114` and `113` as the exact test denominators. However, `42/113` is `37.17%` (rounds to `37%`), not the printed `35%`. The printed `35%` instead divides `42` by the full randomised `n=119` (`42/119 = 35.29%`), while the Results prose directly above Table 4 states a different count and denominator (`40 [33.6%] of 119`).
- `chk-t1-gender-clean` (`REPRODUCED_CLEAN`): Gender counts sum to 117 and 119, and all four percentages (18%, 82%, 18%, 82%) reproduce exactly.
- `chk-t5-any-ae-clean` (`REPRODUCED_CLEAN`): Adverse event counts `64/117` (54.70%) and `46/119` (38.66%) reproduce the printed percentages (`55%`, `39%`) and uncorrected chi-square `p=0.013507` (printed `0.0135`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 1, `100 (100%)` is consistent with a typographical entry for `119 (100%)` (zero standard-care patients with cardiovascular disease). In Table 4, denominator mixing explains the `35%` mismatch: the chi-square p-value (`0.0075`) and `Patients with available data` column (`113`) reflect complete-case counts (`42/113 = 37.17%`), whereas the printed percentage (`35%`) divided `42` by `119` (`35.29%`). Three additional minor arithmetic mismatches appear in Table 4 but were not separately counted as findings: `Suction applied` prints `11` instead of `114` for `Patients with available data` alongside `1 (1%)` (`1/11 = 9.09%`); `Unknown*` prints `3 (2%)` of `117` (`3/117 = 2.56%`, which rounds to `3%`); `Further chest tube` prints `4 (3%)` with `113` (`4/113 = 3.54%`); and `Repeat aspiration` prints `4 (3%)` with `114` (`4/114 = 3.51%`). In Results for Table 5, the combined treatment-related adverse event count is given as `97 (39%)`, whereas Table 5 prints `51 + 40 = 91` (`91/236 = 38.56%`, rounding to `39%`).

## Falsification Checks & Alternative Explanations

We checked Table 1 and Table 4 footnotes for missing-data explanations. Table 1 prints `Data are n (%) unless otherwise indicated`, and all adjacent rows in Table 1 (`Renal disease`, `Previous other lung disease`, `Tobacco smoking`) sum to 119 in standard care, ruling out an omitted subgroup denominator of 100. Table 4 prints `113` in the `Patients with available data` cell on the same row as `42 (35%)` and its chi-square test uses `42/113` (`p=0.0075`), ruling out `119` as the analysis denominator for that row. No published erratum was found in bibliographic or Crossref records.

## Limitations & Scope of Verdict

This verdict applies strictly to the Table 1 cardiovascular row and Table 4 additional-procedure cell and prose discrepancy. Primary outcome hospital-stay medians (`0 vs 4 days`, `p<0.0001`), Table 5 safety comparisons, and all other Table 1 baseline characteristics are unaffected, and even under alternative combinations (`40/113`, `42/119`, or `40/119`), fewer ambulatory patients required additional pleural procedures (`p<=0.024`).
