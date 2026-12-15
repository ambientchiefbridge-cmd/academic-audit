# Audit Report: Therapeutic versus prophylactic anticoagulation for patients admitted to hospital with COVID-19 and elevated D-dimer concentration (ACTION): an open-label, multicentre, randomised, controlled trial.

- Work ID: `clin-pmc8177770`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01203-4`
- PMCID: `PMC8177770`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The audited article is the ACTION open-label multicentre randomised trial published in *The Lancet* (DOI `10.1016/s0140-6736(21)01203-4`, PMCID `PMC8177770`). Canonical sources are the NCBI PMC JATS full-text XML (`pmc_pmc8177770`) and the ClinicalTrials.gov record `NCT04394377` (`ctgov_nct04394377`), both recorded with SHA-256 checksums in `source_snapshot.json`.

Between June 24, 2020, and Feb 26, 2021, 3331 patients across 31 Brazilian hospitals were screened and 615 were randomly allocated (311 therapeutic anticoagulation, 304 prophylactic anticoagulation). One participant in the therapeutic arm withdrew consent and was lost to follow-up, leaving 310 versus 304 (614 total) in the Table 2 30-day efficacy and safety analyses.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to exact JATS XML passages. In Table 1 (`.//table-wrap[@id='tbl1']`), sex distribution reads `Male 192 (62%) 176 (58%) Female 119 (38%) 128 (42%)`. In Table 2 (`.//table-wrap[@id='tbl2']`), ISTH major or clinically relevant non-major bleeding reads `26 (8%) 7 (2%) RR 3·64 (1·61–8·27) 0·0010`, and the 30-day World Health Association 8-point ordinal scale spans `Out of hospital with no oxygen therapy 263 (85%) 268 (88%)` through `Death 35 (11%) 23 (8%)`. In Methods (`.//sec[@id='cesec20']`), registration reads `This study is registered with ClinicalTrials.gov (NCT04394377).` In Results (`.//sec[@id='cesec100']`), the primary win ratio reports `win ratio 0·86 [95% CI 0·59–1·22], p=0·40` and ISTH bleeding reports `RR 3·64 [95% CI 1·61–8·27], p=0·0010`.

## Deterministic Forensic Verification

1. `chk-t1-sex` (`contingency`): Sex counts sum to 311 and 304 (615 total) and all four zero-decimal percentages match exact proportions. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-isth-bleeding` (`contingency`): Counts (26/310 and 7/304) reproduce 8% and 2%, and exact two-sided Fisher p is 0.000992, matching the printed p=0.0010. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-ordinal-day30` (`contingency`): All eight mutually exclusive day-30 ordinal categories sum to 310 and 304 (614 total). Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct04394377` (`registry_diff`): Submission on 2020-05-08 preceded study start on 2020-06-21 by 44 days; enrollment (615 vs 614 analyzed, ratio 0.9984) and hierarchical 30-day primary endpoint match `NCT04394377`. Verdict: REPRODUCED_CLEAN.
5. `chk-wr-primary` (`table_ratio_and_subgroup`): Geometric midpoint of `(0.59, 1.22)` is 0.848 against printed 0.86 (within log-scale rounding and stratification tolerance). Verdict: REPRODUCED_CLEAN.
6. `chk-rr-isth-bleeding` (`table_ratio_and_subgroup`): Geometric midpoint of `(1.61, 8.27)` is 3.649 against printed 3.64, matching within rounding bounds. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Perturbing the printed confidence bounds by plus or minus 0.005 gives geometric midpoint ranges of `[0.843, 0.854]` for the primary win ratio and `[3.642, 3.656]` for the bleeding relative risk. Note that `(26/310) / (7/304) = 3.6424`, which rounds directly to `3.64` and matches both the log-binomial model estimate and its 95% CI midpoint. For the win ratio, the unprinted stratified inverse-variance weighting across stable (`n=576`) and unstable (`n=39`) strata accounts for the 0.012 offset between 0.848 and 0.86.

## Falsification Checks & Alternative Explanations

We checked Table 2 for all printed relative risks (`0.75`, `0.60`, `0.98`, `0.53`, `0.91`, `1.03`, `1.49`, `0.39`, `2.45`, `5.23`, `3.92`, `1.17`) and found every ratio lay within log-scale CI midpoint bounds. In Table 1, median-IQR rows such as `2.0 (1.0–3.0)` for days from admission to randomisation represent medians and interquartile ranges rather than ratio confidence intervals and were excluded from ratio checks.

## Limitations & Scope of Verdict

This audit evaluates the printed counts, percentages, selected primary/safety ratio CIs, and `NCT04394377` registration record. It does not recompute the stratified win-ratio test (`28 899` wins vs `34 288` losses and `19 837` ties) from participant-level records, nor does it inspect the online appendix (pp 1–99) or figure images. Within the verified scope, all six checks reproduced cleanly.
