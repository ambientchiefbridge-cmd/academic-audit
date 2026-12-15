# Audit Report: Hyperimmune immunoglobulin for hospitalised patients with COVID-19 (ITAC): a double-blind, placebo-controlled, phase 3, randomised trial

- Work ID: `clin-pmc8797010`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)00101-5`
- PMCID: `PMC8797010`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the international, double-blind, placebo-controlled phase 3 INSIGHT 013 (ITAC) trial comparing single-infusion anti-SARS-CoV-2 hyperimmune intravenous immunoglobulin (`hIVIG`) plus standard of care against saline placebo across 63 hospital sites (`DOI 10.1016/s0140-6736(22)00101-5`). Canonical anchors are the PMC JATS XML (`pmc_pmc8797010`) and ClinicalTrials.gov record `NCT04546581` (`ctgov_nct04546581`), hashed in `source_snapshot.json`. No figure images were parsed.

## Audited Claims & Verbatim Quotes

Six deterministic checks audit ClinicalTrials.gov registration (`para340` and `para360`), Table 1 sex and baseline oxygen strata (`tbl1`), and Table 2 primary and secondary treatment-effect estimates (`tbl2`). Verbatim quotes include `"From Oct 8, 2020 to Feb 10, 2021, 593 participants (n=301 hIVIG, n=292 placebo) were enrolled"`, `"Sex Female 146 (49%) 104 (37%) 250 (43%) Male 149 (51%) 180 (63%) 329 (57%)"`, `"Ordinal outcome at day 7 * NA NA 1·06 (0·77–1·45) 0·72"`, and `"Number of deaths up to day 28 ¶ 18 (6%) 22 (8%) 0·80 (0·42–1·51) 0·49"`.

## Deterministic Forensic Verification

1. `chk-registry-nct04546581` (`registry_diff`): NCT04546581 was first submitted on 2020-09-08 before the 2020-10-08 start date (-30 days, prospective). Registry actual enrollment (`593`) matches all randomised participants (`301 + 292 = 593`; `579` mITT disclosed in `para360`), and both registered Day 7 primary efficacy and safety endpoints align cleanly. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex` (`contingency`): Sex counts (`146+149=295`, `104+180=284`; total `579`) reproduce all printed integer percentages (`49, 51, 37, 63`). Verdict: REPRODUCED_CLEAN.
3. `chk-t1-oxygen-strata` (`contingency`): Baseline supplemental oxygen counts (`79+107+84+25=295`, `81+92+78+33=284`; total `579`) reproduce all eight 0-decimal percentages (`27, 36, 28, 8` and `29, 32, 27, 12`). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-day7-ordinal-or` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.77, 1.45]` is `1.0566`, matching printed OR `1.06`. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-day7-safety-or` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.66, 1.46]` is `0.9816`, matching printed OR `0.98`. Verdict: REPRODUCED_CLEAN.
6. `chk-t2-day28-death-hr` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.42, 1.51]` is `0.7964`, matching printed HR `0.80`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All registry dates, baseline stratified counts, and Table 2 log-scale confidence intervals reproduce deterministically. Note also that Table 2 Day 28 composite safety prints `HR 0.79 (0.57–1.11)` whose geometric midpoint `0.795` matches `0.79–0.80` under bound rounding, consistent with model precision. Two minor manuscript typography slips were observed and excluded from defects: Table 1 White race for hIVIG prints `170 (58%1)` (`170/295 = 57.6% -> 58%` with an extraneous `1` digit inside the parenthesis), and Discussion `para580` quotes an antibody-negative subgroup Day 7 ordinal OR of `0.99` whereas Results `para510` quotes `0.97` (neither materially distinct from null `1.0`).

## Falsification Checks & Alternative Explanations

We audited whether excluding 14 randomised patients (`593 -> 579` mITT: `6` from hIVIG, `8` from placebo) could be hidden or alter Table 1 margins; `para360` explicitly discloses both the 593 enrolled split (`301 + 292`) and the 579 mITT population (`295 + 284`), and all verified Table 1 percentages divide strictly by `295` and `284`.

## Limitations & Scope of Verdict

This audit establishes numerical reproducibility across registration, baseline gender and oxygen-support tables, and primary/safety ratio confidence bounds. It does not re-execute proportional-odds regressions over ordinal categories, antibody-titer subgroup interactions in appendix tables, or Gray/Fine-Gray competing-risk recovery models.
