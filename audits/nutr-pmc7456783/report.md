# Audit Report: Invasive versus non-invasive management of older patients with non-ST elevation myocardial infarction (SENIOR-NSTEMI): a cohort study based on routine clinical data

- Work ID: `nutr-pmc7456783`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30930-2`
- PMCID: `PMC7456783`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited work is the SENIOR-NSTEMI observational cohort study using target-trial emulation on routine clinical data from five UK National Institute for Health Research Biomedical Research Centre hospitals (2008–2017) comparing invasive versus non-invasive management in patients aged 80 years or older with NSTEMI, reported by Kaura and colleagues in The Lancet (DOI `10.1016/s0140-6736(20)30930-2`, 2020). Canonical verification uses the PMC JATS full-text XML (`pmc_pmc7456783`) hashed in `source_snapshot.json`.

Note on trial registry identifiers: this paper is a retrospective observational study (`NCT03507309`) rather than a randomised clinical trial, and its Introduction/Discussion cites the unrelated ongoing randomised SENIOR-RITA trial (`NCT03052036`, Reference 13). Accordingly, no `registry_diff` check against `NCT03052036` is applicable or performed.

Of 2788 patients aged 80 years or older with NSTEMI, 116 were excluded for missing variables and 696 for concurrent acute illness, leaving `1976` included patients. After excluding `101` deaths within 3 days of peak troponin, `1875` patients remained in Table 1 (`836` invasive, `1039` non-invasive), and trimming below the 10th and above the 90th propensity score percentiles yielded `1500` patients in Table 2 (`655` invasive, `845` non-invasive).

## Audited Claims & Verbatim Quotes

Four claims spanning primary and sensitivity mortality hazard ratios and cohort contingency tables were anchored:

1. Table 3 primary analysis (`tbl3`): "Multivariable* plus PS adjustment, with deaths within 3 days of peak troponin concentration assigned to a treatment group based on PS † 686 892 0·68 (0·55–0·84) <0·0001".
2. Table 3 IPTW sensitivity analysis (`tbl3`): "IPTW, excluding deaths within 3 days 655 845 0·66 (0·49–0·88) 0·0050".
3. Table 1 overall 3-day-survivor cohort (`tbl1`): "Overall .. 836 231 (28%) 1039 558 (54%) 0·34 (0·29–0·40)".
4. Table 2 baseline hypertension (`tbl2`): "Hypertension 406 (62%) 456 (54%) .. 1·39 (1·13 to 1·71)".

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-tbl3-primary-hr` (`table_ratio_and_subgroup`) verified the primary mortality hazard ratio `0.68 (95% CI 0.55–0.84)`. The log-scale geometric midpoint of `[0.55, 0.84]` is `0.6797`, matching `0.68` to two decimal places.
2. `chk-tbl3-iptw-hr` (`table_ratio_and_subgroup`) verified the IPTW sensitivity hazard ratio `0.66 (95% CI 0.49–0.88, p = 0.0050)`. The geometric midpoint is `0.6567` (rounds to `0.66`) and the implied Wald p-value is `0.0054`, aligning closely with the printed `0.0050`.
3. `chk-tbl1-overall-deaths` (`contingency`) verified the 3-day-survivor cohort totals (`836 + 1039 = 1875 = 1976 - 101`) and crude death percentages (`231/836 = 27.63%` -> `28%`; `558/1039 = 53.71%` -> `54%`).
4. `chk-tbl2-hypertension` (`contingency`) verified the propensity-trimmed sample (`655 + 845 = 1500`) and baseline hypertension proportions (`406/655 = 61.98%` -> `62%`; `456/845 = 53.96%` -> `54%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

An auxiliary deterministic scan across all seven hazard ratios in Table 3 and all 45 binary baseline covariates in Table 2 confirmed consistent arithmetic throughout: every Table 3 HR matched its log-scale CI geometric midpoint within `0.006`, every Table 2 binary percentage matched `n=655` and `n=845` at zero or one decimal place, and every unadjusted Table 2 odds ratio reproduced within `0.05` of exact 2x2 cell counts.

## Falsification Checks & Alternative Explanations

Three checks were applied before finalizing the clean verdict. First, because this is a non-randomised observational study rather than a randomised trial, `baseline_carlisle` was deliberately not applied to Table 2 covariates (where substantial confounding by indication is expected and explicitly reported). Second, continuous laboratory variables in Table 2 were not tested with integer GRIM/GRIMMER. Third, in the Results paragraph on post-discharge recurrent acute coronary syndrome admissions, `43 (5%)` in the invasive group (`43/836 = 5.14%`, vs `43/655 = 6.56%`) and `71 (8%)` in the non-invasive group (`71/845 = 8.40%`) were noted as a likely denominator shift between the `836` pre-trimming and `845` post-trimming denominators and recorded as an uncounted observation rather than a finding.

## Limitations & Scope of Verdict

This audit is limited to deterministic verification of printed tables and summary statistics in the canonical JATS XML. Individual-level electronic health record data (which are not publicly deposited due to governance restrictions) and supplementary appendix pages (pp 1–23) were not inspected. Within the audited scope, all primary and sensitivity hazard ratios, Table 1 cohort conservation, and Table 2 baseline contingency arithmetic are verified clean.
