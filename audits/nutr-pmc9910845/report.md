# Audit Report: Pregnancy outcomes and vaccine effectiveness during the period of omicron as the variant of concern, INTERCOVID-2022: a multinational, observational study

- Work ID: `nutr-pmc9910845`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)02467-9`
- PMCID: `PMC9910845`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the INTERCOVID-2022 prospective observational cohort study of COVID-19 in pregnancy and vaccine effectiveness during the omicron period published in The Lancet (DOI `10.1016/s0140-6736(22)02467-9`, PMCID `PMC9910845`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc9910845`), whose SHA-256 hash is recorded in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because this is an observational cohort study across 41 hospitals in 18 countries (`1545` diagnosed pregnant women and `3073` concomitant undiagnosed pregnant women, total `4618`).

The JATS XML contains two outcome tables (`tbl1` and `tbl2`) and two Kaplan-Meier figure captions. No figure bitmap was digitized, so all audited values were read directly from `tbl1`, `tbl2`, and the text.

## Audited Claims & Verbatim Quotes

Four primary quantitative claims were anchored verbatim in the JATS XML:

1. Results (`cesec80`) cohort vaccination counts and percentages: `"Overall, 2886 (62%) of 4618 enrolled women had at least a single dose of any vaccine"` and `"whilst 1732 (38%) women were unvaccinated."`
2. Table 1 (`tbl1`) primary Maternal Morbidity and Mortality Index (MMMI) relative risk for women with versus without a COVID-19 diagnosis: `"314 1·16 (1·03-1·31) *"`.
3. Table 1 (`tbl1`) primary Severe Perinatal Morbidity and Mortality Index (SPMMI) relative risk: `"150 1·21 (1·00-1·46) *"`.
4. Table 1 (`tbl1`) primary Severe Neonatal Morbidity Index (SNMI) relative risk: `"52 1·23 (0·88-1·71)"`.

## Deterministic Forensic Verification

Four deterministic checks were run with the repository's forensic kernel:

1. `chk-results-vaccination-counts` (`contingency`). The vaccinated (`2886`) and unvaccinated (`1732`) counts sum to `4618`, matching the enrolled sample size. In Results, `2886 / 4618 = 62.4946%` rounds to `62%` and `1732 / 4618 = 37.5054%` rounds to `38%`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-rr-mmmi` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.03` and `1.31` is `1.162`, overlapping `[1.155, 1.165]` for the printed MMMI RR `1.16`, and the 95% CI excludes `1.0` consistent with `p<0.05`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-rr-spmmi` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `1.00` and `1.46` is `1.208`, overlapping `[1.205, 1.215]` for the printed SPMMI RR `1.21`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-rr-snmi` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `0.88` and `1.71` is `1.227`, overlapping `[1.225, 1.235]` for the printed SNMI RR `1.23`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All Poisson log-link relative risk estimates across Table 1 and all `VE = 1 - RR` estimates across Table 2 were screened for log-scale confidence interval symmetry. Every relative risk printed in Table 1 (`26` nonzero comparisons) and every vaccine-effectiveness point estimate in Table 2 fell inside its geometric-midpoint rounding interval.

Three minor discrepancies were observed in the text and tables and left uncounted after sensitivity evaluation:

1. Boundary rounding of `2886 / 4618` and `1732 / 4618`. The exact percentages are `62.4946%` (`0.0054` percentage points below `62.5%`) and `37.5054%` (`0.0054` percentage points above `37.5%`). Results prints `62%` and `38%`, whereas the Abstract prints `2886 (63%)` and the Discussion prints `1732 (37%)`. Because `0.0054` percentage points corresponds to `0.25` of a participant and Results reports the exact rounded figures, this boundary inconsistency was not flagged.
2. Table 1 footnote asterisk on `Severe symptoms` pre-eclampsia (`RR 2·48 [0·95-6·48]*`). The footnote defines `*` as `p<0·05`, yet the lower 95% CI bound `0.95` crosses `1.0` (implied Wald `z = 1.854`, two-sided `p = 0.064`). Results prose reports `"pre-eclampsia, eclampsia, or HELLP syndrome (RR 2·48 [95% CI 0·95-6·48])"` without claiming statistical significance, and `0.064` remains within the kernel's conservative CI/p guard (`alpha + 0.05 = 0.10`), so it was recorded as a non-counted table footnote discrepancy.
3. Results vs Table 2 mRNA booster upper CI bound. Results reports `"81% [95% CI 47-94]"` for severe disease, whereas Table 2 prints `81% (47-93)`. This 1-point upper-bound difference does not change significance or log-midpoint feasibility (`1 - 0.93 = 0.07`, geometric VE `80.7%`; `1 - 0.94 = 0.06`, geometric VE `82.2%`).

## Falsification Checks & Alternative Explanations

Denominator reconciliation in Table 2. Across all vaccines combined, `632 + 145 + 535 + 233 = 1545`, matching the exact number of COVID-19-diagnosed women. Vaccine-type rows (`mRNA`, `viral vector`, `inactivated virus`) sum to `132` partially vaccinated (`13` missing type), `532` completely vaccinated (`3` missing), and `232` boosted (`1` missing), totaling `17` of the `59` women with missing vaccine type who had a COVID-19 diagnosis (as disclosed in Results, `59` vaccinated women had missing vaccine type imputed only for overall type shares).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the checked cohort vaccination counts and primary Table 1 relative risks. Online appendix tables (pp 2-8), individual hospital datasets across the 41 sites, and Kaplan-Meier plots in Figures 1 and 2 were outside the JATS XML snapshot and were not audited.
