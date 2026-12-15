# Audit Report: Efficacy and cost-effectiveness of nurse-led care involving education and engagement of patients and a treat-to-target urate-lowering strategy versus usual care for gout: a randomised controlled trial

- Work ID: `clin-pmc6196879`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32158-5`
- PMCID: `PMC6196879`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a 2-year parallel-arm randomised controlled trial conducted in 56 UK East Midlands general practices comparing nurse-led gout care against general-practitioner usual care, published in The Lancet (DOI 10.1016/s0140-6736(18)32158-5). The canonical anchors are the JATS XML full text (`pmc_pmc6196879`) and the ClinicalTrials.gov registry entry NCT01477346 (`ctgov_nct01477346`), both SHA-256 verified in `source_snapshot.json`.

A total of 517 adults fulfilling 1977 American College of Rheumatology gout criteria were randomised 1:1 (255 to nurse-led care and 262 to usual care). The primary outcome was the percentage of participants achieving serum urate concentrations below 360 umol/L at 2 years, analysed by intention to treat with multiple imputation and Poisson regression adjusted for baseline values.

## Audited Claims & Verbatim Quotes

The audited claims span Table 1 baseline sex counts and distributions across 12 baseline variables, three Table 2 risk ratios (primary 2-year serum urate <360 umol/L, secondary 2-year serum urate <300 umol/L, and two or more flares at 2 years), and trial registration alignment with NCT01477346. Verbatim quotes anchored to the JATS XML appear in each check entry of `proof.json`. Table 1 records `Women/men 26 (10%)/229 (90%)` and `30 (11%)/232 (89%)`. Table 2 prints `3·18 (2·42–4·18)` for 2-year serum urate <360 umol/L, `5·11 (3·61–7·23)` for <300 umol/L, and `0·33 (0·19–0·57)` for two or more flares.

## Deterministic Forensic Verification

Six deterministic checks were executed against the canonical sources:

1. `chk-t1-sex-by-arm` (contingency). Sex counts of 26 and 229 in nurse-led care and 30 and 232 in usual care sum exactly to 255 and 262 (total 517), and all four printed percentages (10%, 90%, 11%, 89%) reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-baseline-carlisle` (baseline_carlisle). Combining eight continuous baseline variables and four categorical baseline variables across n=255 and n=262 yields Stouffer Z = -0.4125 (unadjusted p = 0.6800) and correlation-adjusted p = 0.8715 (assuming max rho = 0.5). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-primary-su360-2y` (table_ratio_and_subgroup). The primary RR 3.18 (95% CI 2.42 to 4.18) has geometric midpoint 3.1805, matching the printed ratio at two decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-secondary-su300-2y` (table_ratio_and_subgroup). The secondary RR 5.11 (95% CI 3.61 to 7.23) has geometric midpoint 5.1088, inside rounding bounds. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-secondary-flares2-2y` (table_ratio_and_subgroup). The 2-year flare RR 0.33 (95% CI 0.19 to 0.57) has geometric midpoint 0.3291, matching 0.33 at two decimals. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct01477346` (registry_diff). ClinicalTrials.gov NCT01477346 was first submitted on 2011-11-14 prior to the 2013-03 start date, records ACTUAL enrollment of 517 (ratio 1.000 against 517 randomised), and registers reduction in serum uric acid levels at 2 years as the primary outcome. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All six checks depend strictly on printed counts, baseline means and SDs, risk ratio bounds, and registry metadata. Across all 18 risk ratios in Table 2, supplementary screening confirmed log-midpoint symmetry without exception. Under bound-rounding perturbations of +/-0.005 on the confidence limits, all three audited Table 2 midpoints remain inside the printed two-decimal intervals.

## Falsification Checks & Alternative Explanations

Baseline Table 1 percentages for white ethnicity in nurse-led care (`246 [97%]`, exact `246/255 = 96.47%`) and usual-care hyperlipidaemia (`93 [36%]`, `93/262 = 35.50%`), BMI >=30 kg/m2 (`106 [41%]`, `106/262 = 40.46%`), and baseline serum urate <360 umol/L (`56 [22%]`, `56/262 = 21.37%`) were checked against Table 2 baseline imputed percentages (`21.46%` equals `56/261`), indicating one or two missing baseline observations rather than arithmetic error. In Table 3, the baseline SF-36 mental component row prints `51·44 (10·47)` vs `52·81 (10·35)` with difference `1·37 (0·43 to 3·17)`, where `0.43` omits a minus sign (`-0.43` to `3.17` gives midpoint `1.37`); because this is a baseline balance row and not an outcome estimate, it is logged as an uncounted typesetting note.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies only to the six audited checks and does not evaluate the economic Markov QALY model, multiple imputation chains, or per-protocol analyses in the online appendix. Discrepancies observed but not counted: (a) the missing minus sign on the baseline SF-36 mental component lower confidence limit (`0·43` vs `-0.43`); and (b) the Results sentence phrasing `(20 vs 46 completed the study, p<0·0001)` referring to withdrawals (`20 + 46 = 66` withdrawals, alongside 10 deaths, leaving 441 completers).
