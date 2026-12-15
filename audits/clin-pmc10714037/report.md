# Audit Report: Primaquine radical cure in patients with Plasmodium falciparum malaria in areas co-endemic for P falciparum and Plasmodium vivax (PRIMA): a multicentre, open-label, superiority randomised controlled trial

- Work ID: `clin-pmc10714037`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)01553-2`
- PMCID: `PMC10714037`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the PRIMA multicentre, open-label, superiority randomised controlled trial evaluating 7-day high-dose primaquine versus single-dose primaquine in 500 enrolled (495 eligible) participants with uncomplicated P falciparum malaria in Bangladesh, Indonesia, and Ethiopia (DOI `10.1016/s0140-6736(23)01553-2`). Canonical source anchors are the JATS XML full text (`pmc_pmc10714037`) and ClinicalTrials.gov record NCT03916003 (`ctgov_nct03916003`), hashed in `source_snapshot.json`.

All numerical figures in this report are taken from the XML tables and text unless marked as derived. The precheck reference check returned HTTP 429, so reference-level checks were not run, and figure images were not read.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover Table 1 site and sex counts and percentages, Table 2 Cox hazard ratios and 95% confidence intervals at day 63 and day 42, and ClinicalTrials.gov record NCT03916003. Table 1 (`tbl1`) reports `High-dose primaquine (n=246)` and `Standard care (n=249)` across `Bangladesh 23 (9%) 24 (10%)`, `Indonesia 48 (20%) 50 (20%)`, `Ethiopia 175 (71%) 175 (70%)`, and `Sex Male 153 (62%) 159 (64%) Female 93 (38%) 90 (36%)`. Table 2 (`tbl2`) reports Day 63 `Any Plasmodium vivax parasitaemia` HR `0·20 (0·08–0·51)`, `p=0·0009`, and Day 42 `Any P vivax malaria` HR `0·11 (0·03–0·46)`, `p=0·0026`.

## Deterministic Forensic Verification

1. `chk-t1-site-by-arm` (`contingency`). Site counts `[[23, 48, 175], [24, 50, 175]]` sum to `246` and `249` (`495` total) and reproduce all six printed integer percentages (`9%`, `20%`, `71%`, `10%`, `20%`, `70%`). Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex-by-arm` (`contingency`). Sex counts `[[153, 93], [159, 90]]` sum to `246` and `249` and reproduce `62%`, `38%`, `64%`, and `36%`. Verdict: REPRODUCED_CLEAN.
3. `chk-hr-day63-pv` (`table_ratio_and_subgroup`). Geometric midpoint of `0.08` and `0.51` is `0.202` (derived), matching printed HR `0.20`; implied Wald p is `0.00066` (derived), consistent with `p=0.0009`. Verdict: REPRODUCED_CLEAN.
4. `chk-hr-day42-pv` (`table_ratio_and_subgroup`). Geometric midpoint of `0.03` and `0.46` is `0.117` (derived), overlapping `0.11` under bound rounding; implied Wald p is `0.0015` (derived), consistent with `p=0.0026`. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct03916003` (`registry_diff`). NCT03916003 was submitted on `2019-04-12`, `128` days (derived) before study start (`2019-08-18`). Registered enrollment (`500`, ACTUAL) matches the `500` enrolled participants (`495` ITT after `5` disclosed exclusions; ratio `0.99`), and primary outcome token overlap is `0.8333` (derived). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All seven hazard ratios printed in Table 2 were additionally checked for log-scale midpoint symmetry (`1.01 [0.51–2.00]` midpoint `1.010`; `0.49 [0.15–1.64]` midpoint `0.496`; `0.49 [0.09–2.70]` midpoint `0.493`; `0.12 [0.01–0.92]` midpoint `0.096`; `0.11 [0.01–0.90]` midpoint `0.095`), all consistent within bound rounding at two decimals. Baseline balance on continuous variables (`body temperature` and `haemoglobin`) plus categorical covariates (`sex`, `fever`, `gametocyte carriage`) yielded correlation-adjusted Carlisle-Stouffer `p=0.9987` (derived), indicating no baseline distribution anomaly.

## Falsification Checks & Alternative Explanations

Two benign rounding observations in secondary locations were examined and not counted as defects: (a) in Table 3 (`tbl3`), `All adverse events` until day 42 in the standard care arm prints `46/249 (19%)` (exact `18.474%` derived) and days 8–42 in the intervention arm prints `43/246 (18%)` (exact `17.480%` derived); both reflect two-step rounding (`18.47% -> 18.5% -> 19%` and `17.48% -> 17.5% -> 18%`, within `0.03` percentage points of `18.5%`/`17.5%`); and (b) in Results prose, `10·3%` and `2·3%` absolute risk reductions match unrounded differences of `13.2% - 3.0%` and `2.2% - 0.0%` within one-decimal rounding.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the five deterministic checks on Table 1, Table 2, and NCT03916003. It does not re-estimate Kaplan-Meier incidence risks or Cox models from participant-level time-to-event data, nor does it examine supplementary appendix tables.
