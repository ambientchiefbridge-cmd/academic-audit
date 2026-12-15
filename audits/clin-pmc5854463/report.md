# Audit Report: Efficacy of self-monitored blood pressure, with or without telemonitoring, for titration of antihypertensive medication (TASMINH4): an unmasked randomised controlled trial

- Work ID: `clin-pmc5854463`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)30309-x`
- PMCID: `PMC5854463`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

This audit examines the TASMINH4 unmasked randomised controlled trial of self-monitored blood pressure with or without telemonitoring in primary care published in The Lancet in 2018 (PMCID PMC5854463). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc5854463`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial was registered with ISRCTN (`ISRCTN83571366`); an automated fetch of the ISRCTN webpage returned a cookie-verification challenge rather than study JSON, so no external registry file was included in `source_snapshot.json`.

A total of 1182 patients were randomised across 138 practices (`394` usual care, `395` self-monitoring, `393` telemonitoring), and 9 withdrew consent for data use, leaving 1173 (`393`, `391`, `389`) in Table 1. The JATS XML contains four tables and two figure entries. No figure images were digitized or inspected.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored directly to verbatim substrings in the JATS XML: (1) Table 4 12-month usual-care cough row `113/346 (34%)` alongside `108/326 (33%)` and `105/329 (32%)`; (2) Table 1 sex counts (`183 [47%]`, `181 [46%]`, `181 [47%]` female; `210 [53%]`, `210 [54%]`, `208 [53%]` male); (3) Table 4 dry mouth counts (`66/348 [19%]`, `87/324 [27%]`, `71/326 [22%]`); (4) Table 4 dry mouth adjusted odds ratio `2·64 (1·37 to 5·07)`, `p=0·0036`; and (5) Table 1 seven continuous baseline variables for telemonitoring (`n=389`) versus usual care (`n=393`).

## Deterministic Forensic Verification

1. `chk-t4-cough-pct` (contingency). In Table 4, the usual-care cough cell is printed as `113/346 (34%)`. Exact division `113 / 346` equals `32.659%`, which rounds to `33%` at zero decimal places rather than the printed `34%` (`1.34` percentage points higher). The other two arms in the same row (`108/326 = 33.13% -> 33%`; `105/329 = 31.91% -> 32%`) reproduce cleanly. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-sex` (contingency). Table 1 sex counts sum to `393`, `391`, and `389` (`1173` total), and all six integer percentages reproduce cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-t4-dry-mouth` (contingency). Dry mouth proportions (`66/348 = 18.97%`, `87/324 = 26.85%`, `71/326 = 21.78%`) reproduce `19%`, `27%`, and `22%`. Verdict: REPRODUCED_CLEAN.
4. `chk-t4-dry-mouth-or` (table_ratio_and_subgroup). The geometric midpoint of `1.37` and `5.07` is `2.6355`, matching `2.64`, and the implied Wald p-value (`0.0037`) matches `p=0.0036`. Verdict: REPRODUCED_CLEAN.
5. `chk-t1-baseline-carlisle` (baseline_carlisle). Across seven baseline continuous variables comparing telemonitoring (`n=389`) and usual care (`n=393`), the correlation-adjusted Stouffer Z is `-0.0105` (two-sided `p = 0.9916`), consistent with random assignment. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

With a printed denominator of `346`, a percentage of `34%` (meaning `[33.5%, 34.5%)`) requires an integer numerator of `116` (`33.53%`) to `119` (`34.39%`). Conversely, a numerator of `113` requires an integer denominator of `328` (`34.45%`) to `337` (`33.53%`) to round to `34%`. Because both `113` and `346` are explicitly printed in the cell (`113/346`), either the numerator/denominator reflects a transcription error or `34%` was rounded up from `32.66%` instead of `33%`.

## Falsification Checks & Alternative Explanations

All 39 `n/N (%)` cells across the 13 symptom rows of Table 4 and all 108 percentage cells in Table 1 were checked deterministically; only the `113/346 (34%)` cell failed rounding consistency. The Table 4 footnote states `Data are n/N of total responses (%)`, confirming that `346` is the exact denominator for usual-care cough responses. In Table 4's impotence row (`1·85 [0·42 to 5·22]`), the wide confidence interval yields a log-scale asymmetry z-score of `0.346`, well within expected random-effects / sparse-data variation, and is not flagged.

## Limitations & Scope of Verdict

The confirmed discrepancy is isolated to a single secondary symptom percentage (`113/346 [34%]` vs `32.66%`) in Table 4. As noted in `what_still_stands`, the primary 12-month clinic systolic blood pressure outcomes (`-4.7 mm Hg`, `p<0.0001` for telemonitoring; `-3.5 mm Hg`, `p=0.0029` for self-monitoring), medication-titration differences, baseline balance, and all remaining Table 1 and Table 4 cells reproduced cleanly.
