# Audit Report: Selective laser trabeculoplasty versus eye drops for first-line treatment of ocular hypertension and glaucoma (LiGHT): a multicentre randomised controlled trial

- Work ID: `clin-pmc6495367`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32213-x`
- PMCID: `PMC6495367`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the LiGHT multicentre randomised controlled trial comparing selective laser trabeculoplasty (SLT) against eye drops in 718 treatment-naive patients (1235 eyes) with ocular hypertension or open angle glaucoma, published in The Lancet in 2019 (DOI `10.1016/s0140-6736(18)32213-x`). The canonical source anchor is the JATS full-text XML (`pmc_pmc6495367`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The trial was prospectively registered with ISRCTN (`ISRCTN32038223`, registered July 23, 2012, before recruitment from Oct 10, 2012 to Oct 27, 2014) with health-related quality of life (EQ-5D-5L at 3 years) as primary outcome. The JATS file contains six tables (Tables 1 to 6) and two figures; figure images were not digitized.

## Audited Claims & Verbatim Quotes

Four deterministic checks were run on Tables 1, 3, and 6:

1. Table 6 (`tbl6`) Adverse events total row: `Adverse events 1196 260 (71·8%) 906 261 (73·3%) 2096 521 (72·6%)`.
2. Table 6 (`tbl6`) Other systemic serious adverse events row: `Other systemic 66 50 (15·3%) 61 43 (12·1%) 127 93 (13%)`.
3. Table 1 (`tbl1`) Sex counts and percentages: `Sex Male 197 (54·4%) 200 (56·2%) Female 165 (45·6%) 156 (43·8%)` under `n=362` and `n=356`.
4. Table 3 (`tbl3`) Baseline questionnaire means and SDs (`EQ-5D`, `Glaucoma Utility Index`, `Glaucoma Symptom Scale`, `Glaucoma Quality of Life-15`) for `n=362` vs `n=355`.

## Deterministic Forensic Verification

Two checks confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` in Table 6, and two control checks returned `REPRODUCED_CLEAN`.

1. `chk-t6-ae-event-sum` (contingency -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 6 row 1, the eye-drop group lists `1196` adverse events and the SLT group lists `906` adverse events. Their sum is `2102`, whereas the Total column prints `2096` (a difference of 6 events). Furthermore, summing all 12 adverse-event subcategory rows yields `1196` in the eye-drop column (`117+33+1+1+744+0+0+2+23+6+148+121`), `906` in the SLT column (`12+18+1+2+459+1+6+171+24+8+87+117`), and `2102` in the Total column (`129+51+2+3+1203+1+6+173+47+14+235+238`).
2. `chk-t6-sae-other-systemic` (contingency -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 6 under Serious adverse events, the `Other systemic` row prints `50 (15·3%)` in the eye-drop column (`n=362`). Dividing `50` by `362` yields `13.81%` (`13.8%`), which is `1.49` percentage points below `15.3%`. In the same row, the SLT proportion (`43/356 = 12.08% -> 12.1%`) and Total proportion (`93/718 = 12.95% -> 13%`, where `50+43=93` and `362+356=718`) confirm that `362` is the intended denominator.
3. `chk-t1-sex` (contingency -> `REPRODUCED_CLEAN`): Sex counts sum to `362` and `356`, and all four percentages (`54.4%`, `45.6%`, `56.2%`, `43.8%`) match exact rounding.
4. `chk-t3-baseline-carlisle` (baseline_carlisle -> `REPRODUCED_CLEAN`): Across the four baseline questionnaire scores in Table 3, correlation-adjusted Stouffer Z is `-1.514` (`p=0.130`), showing normal randomization dispersion.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To reproduce the printed `2096` total events in Table 6, six events present in the arm totals (`1196 + 906 = 2102`) and in the subcategory rows (`2102`) would have to be omitted from the top Total cell. For `50 (15.3%)`, obtaining `15.3%` from `50` patients requires a denominator of `327` (`50/327 = 15.29%`) rather than `362` (`50/362 = 13.81%`), or `55` patients out of `362` (`15.19%`). Neither alternative is supported by the row total `93 (13%)` of `718` (`50+43=93`, `362+356=718`).

## Falsification Checks & Alternative Explanations

We checked Table 6 footnotes (`*` through `||||`) and the Results text for any missing-data denominator on `Other systemic` serious adverse events. Where Table 6 used reduced denominators on earlier rows—specifically `122 (34·4%) of 355 patients` for SLT transient events and `52 (14·4%) of 361 patients` for drop-related systemic events—those reduced denominators (`355`, `361`) were explicitly stated in the Results text. No reduced denominator is stated for `Other systemic` serious adverse events, and the Total column `93 (13%)` uses `718 = 362 + 356`.

Additional minor copy-editing discrepancies seen in the paper but not counted as kernel findings include: (a) the Abstract and Results prose swap the 36-month EQ-5D means (`0.90 [0.16]` for eye drops vs `0.89 [0.18]` for SLT) relative to Table 4 (`0.89 [0.18]` for eye drops vs `0.90 [0.16]` for SLT, adjusted difference `0.01`, matching `0.90 - 0.89`); (b) Results prose swaps the 36-month GSS means relative to Table 4 and prints `95% CI -0.6 to 1.3` for GQL-15 vs `-1.3 to 0.6` in Table 4; (c) Results prose prints `526` instead of `536` eyes in `499 (93·1%) of the 526 eyes`; and (d) Table 1 prints `%` signs on age SDs (`11·6%`, `12·0%`) and `8.2%` for `29/356` (`8.15%`).

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the two verified arithmetic errors in Table 6 (`2096` vs `2102` total adverse events; `15.3%` vs `13.8%` for `50/362`). It does not overturn the trial's primary EQ-5D quality-of-life comparison, intraocular pressure target control (`93.0%` vs `91.3%`), drop-freedom (`74.2%`), or overall safety balance (`71.8%` vs `73.3%` patients with adverse events; `18.8%` vs `18.0%` with serious adverse events).
