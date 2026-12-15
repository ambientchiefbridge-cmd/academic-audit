# Audit Report: Global estimates of the need for rehabilitation based on the Global Burden of Disease study 2019: a systematic analysis for the Global Burden of Disease Study 2019.

- Work ID: `appl-pmc7811204`
- Track: `applied-econ`
- DOI: `10.1016/s0140-6736(20)32340-0`
- PMCID: `PMC7811204`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

This audit examines the WHO and IHME Global Burden of Disease (GBD) 2019 analysis of global rehabilitation needs published in The Lancet (DOI `10.1016/s0140-6736(20)32340-0`, PMCID `PMC7811204`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7811204`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a secondary global epidemiological modelling study across 25 conditions and 204 countries.

The JATS document contains one table (`tbl1`) and four figures. No figure image was digitized, so all audited estimates were taken directly from `tbl1` and the manuscript prose. In Table 1, point estimates are presented alongside 95% uncertainty intervals (UIs) derived from GBD simulation draws, with daggers (`†`) denoting statistically significant percentage changes from 1990 to 2019.

## Audited Claims & Verbatim Quotes

Four entries from Table 1 (`tbl1`) were extracted and verified against the JATS XML:

1. `Heart failure`, YLD age-standardised rate percentage change (1990–2019): `6·7% (-10 to -3·3) †`.
2. `Fractures`, YLD age-standardised rate percentage change (1990–2019): `-8·3% (9·5 to -7·2) †`.
3. `Overall total`, prevalence age-standardised rate percentage change (1990–2019): `-5·6% (-6·1 to -5·1) †`.
4. `Low back pain`, YLD age-standardised rate percentage change (1990–2019): `-16% (-17 to -16) †`.

## Deterministic Forensic Verification

Four interval-containment checks were executed using the `regression_consistency` kernel verifier:

1. `chk-t1-heart-failure-yld-asr-pct`: Tests point-estimate containment for `beta = 6.7` against `[ci_low, ci_high] = [-10.0, -3.3]`. Because `6.7` exceeds `-3.3` by `10.0` percentage points, containment fails (`point_estimate_outside_ci`). Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
2. `chk-t1-fractures-yld-asr-pct`: Tests point-estimate containment for `beta = -8.3` against `[ci_low, ci_high] = [9.5, -7.2]`. Because `ci_low = 9.5 > ci_high = -7.2` (an inverted interval) and `-8.3` does not lie in `[9.5, -7.2]`, containment fails (`point_estimate_outside_ci`). Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
3. `chk-t1-overall-prev-asr-pct`: Tests `-5.6` inside `[-6.1, -5.1]`. Containment holds. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-lbp-yld-asr-pct`: Tests `-16.0` inside `[-17.0, -16.0]`. Containment holds. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across every GBD 2019 draw distribution, the reported point estimate (mean) and 2.5th/97.5th percentile bounds satisfy `ci_low <= estimate <= ci_high`. In `Heart failure`, the parallel prevalence ASR percentage change in the same row is `−6·9% (−10 to −3·5)†`, and the Cardiovascular diseases total YLD ASR percentage change directly above it is `−6·9% (−10 to −3·7)†`. Printing `6·7% (−10 to −3·3)†` without a leading minus sign flips the apparent direction of change from a `6.7%` decline to a `6.7%` increase while retaining negative bounds and the `†` significance marker.

In `Fractures`, the YLD ASR in 2019 is `3·2 (2·2 to 4·4)` per 1000 and the point estimate is `−8·3%` with upper bound `−7·2%`. Printing `9·5` rather than `−9·5` for the lower bound produces a mathematically impossible interval where the lower bound is `16.7` percentage points above the upper bound.

## Falsification Checks & Alternative Explanations

All 29 rows and nine data columns of Table 1 were scanned for interval-containment or ordering violations. Only one other row (`Multiple sclerosis`, YLD ASR `0·1 [0·04 to 0·07]`) showed a superficial boundary mismatch, which is fully explained by rounding: `0.05`–`0.07` rounds to `0.1` at one decimal place while the UI bounds are printed to two decimal places. That entry was therefore not flagged. No alternative statistical or Bayesian UI convention can place `+6.7%` inside `[-10.0%, -3.3%]` or make `[9.5, -7.2]` a valid ordered interval.

One non-counted text discrepancy was also observed: the Abstract reports musculoskeletal disorder prevalence as `1·71 billion people [1·68-1·80]`, whereas Table 1 (`1714·0 [1632·0 to 1800·0]` million) and the Discussion (`1·71 billion people [95% UI 1·63–1·80]`) print a lower bound of `1.63` billion.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the two sign-omission errors in Table 1 (`Heart failure` and `Fractures` age-standardised YLD rate percentage change). All other 27 rows in Table 1 satisfied interval containment within rounding precision. Online appendix tables (pp 167–168) and figures were not part of the JATS XML source snapshot and were not audited.
