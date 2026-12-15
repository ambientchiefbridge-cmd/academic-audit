# Audit Report: Clinical workload in UK primary care: a retrospective analysis of 100 million consultations in England, 2007-14

- Work ID: `nutr-pmc4899422`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)00620-6`
- PMCID: `PMC4899422`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a retrospective observational study of 101,818,352 primary care consultations across 398 English general practices in the Clinical Practice Research Datalink (CPRD), published in The Lancet (DOI `10.1016/s0140-6736(16)00620-6`, PMCID `PMC4899422`, 2016), indexed under `nutrition-epi`. The canonical source anchor is the JATS XML full text (`pmc_pmc4899422`), verified by SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because this is a retrospective electronic health record study.

All audited figures come directly from Tables 1–4 and the Methods and Results sections of the JATS XML.

## Audited Claims & Verbatim Quotes

Four claims were verified against the deterministic forensic kernels:

1. Results 2007–08 GP telephone consultation workload in clinical days per 10,000 person-years: "total time spent doing telephone consultations by GPs more than doubled, from 39 days (95% CI 38·7–29·1) per 10 000 person-years in 2007–08, to 80 days (79·5–80·3) per 10 000 person-years in 2013–14."
2. Table 4 overall clinical days change (2007–08 to 2013–14): "1270·3 (1267·9–1272·6) .. 15·96% (15·69–16·23) .. 174·9 (172·0–177·7)".
3. Table 3 overall mean duration change in seconds (2007–08 to 2013–14): "8·86 (8·86–8·87) .. 4·94% (4·82–5·06) .. 25·01 (24·41–25·61)".
4. Results proportion of training practices: "154 (40%) of 386 practices were training practices".

## Deterministic Forensic Verification

Four kernel checks were run:

1. `chk-res-gp-tel-days-ci` (`regression_consistency`). The printed 2007–08 GP telephone consultation workload of `39` days has a printed 95% CI of `(38·7–29·1)`. The upper bound `29.1` is lower than the lower bound `38.7`, and the point estimate `39` lies outside `[38.7, 29.1]`. Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
2. `chk-t4-total-days-change` (`regression_consistency`). The Table 4 overall increase of `174.9` days (`1270.3 - 1095.4 = 174.9`) lies at the exact midpoint of `[172.0, 177.7]`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-total-dur-change` (`regression_consistency`). The Table 3 overall increase of `25.01` seconds (`8.86 - 8.45 = 0.41 min ~ 25 s`) lies at the exact midpoint of `[24.41, 25.61]`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-res-training-practices` (`contingency`). `154 / 386 = 39.90%`, reproducing `40%` at 0 decimals. Verdict: `REPRODUCED_CLEAN`.

All 9 consultation-rate percentage changes in Table 2 and the 2007–08 to 2013–14 Table 1 adjusted rate change (`46927.39` to `51191.69` = `+9.09%`, printed `9.1%`) were also verified within rounding bounds.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under standard symmetric confidence interval construction around a large-sample mean (`101.8 million` consultations across `20.6 million` person-years), the 95% CI half-width for GP telephone consultation days in 2007–08 should match the precision of 2013–14 (`80 days, 95% CI 79·5–80·3`, width `0.8` days) or be slightly narrower because absolute volume was half as large. A lower bound of `38.7` and width of `0.4–0.8` days puts the upper bound at `39.1` (midpoint `38.9`, rounding to `39`), indicating that `29·1` is a single-digit typographical substitution (`3` -> `2`) for `39·1`.

## Falsification Checks & Alternative Explanations

We checked the Methods and Table 4 footnotes to verify that no asymmetric bootstrap or non-standard interval inversion could produce `(38·7–29·1)`. No quantile-based method that yields an upper bound below a lower bound exists; `29.1 < 38.7` is algebraically impossible for any valid `[L, U]` confidence interval. One minor XML typesetting artifact was also noted in Table 4 for women aged `>=85` in 2010–11, where `2531·913·34)` omits the opening parenthesis before the SE `13·34`. This does not affect any point estimate or primary trend.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies specifically to the inverted confidence interval `39 days (95% CI 38·7–29·1)` in the Results text. All Tables 1–4 workload rates, durations, percentage increases, and joinpoint trend conclusions remain unaffected.
