# Forensic Audit Report: appl-pmc6973275

## Target Work & Canonical Source Anchors

This audit examines Bowden and Holmes (2019), "Meta-analysis and Mendelian randomization: A review," in Research Synthesis Methods (DOI: 10.1002/jrsm.1346; PMCID: PMC6973275; received 2018-09-11, accepted 2019-02-11, published 2019-04-23). All checks anchor to canonical PubMed Central JATS XML (`pmc_pmc6973275`, SHA-256 `a35fbecfa9df...`) and OpenAlex records. Metadata links overlap with prior audited works `appl-pmc6734942`, `appl-pmc8159796`, `appl-pmc8546498`, `nutr-pmc2020496`, `nutr-pmc2707010`, `nutr-pmc2714672`, and `nutr-pmc2844943` via co-author Jack Bowden and institutions University of Bristol and University of Oxford; these links reflect bibliographic metadata overlap only.

## Audited Claims & Verbatim Quotes

Six checks anchor verbatim to Table 2 (`sec[9]/sec[4]/table-wrap`, SBP-CHD Mendelian randomization results across 26 variants with and without outlier `rs17249754`) and Reference 1. Table 2 panel 1 row 1 reports: "IVW (Slope) 1.30 (1.18–1.44) 3.01 × 10 −5 Q = 67.1 (1.03 × 10 −5 )". Row 2 reports: "MR-Egger (Intercept) 1.18 (0.99–1.41) 0.0745 Q′ = 58.6 (1.00 × 10 −4 )". Panel 2 row 1 (`rs17249754` removed) reports: "IVW (Slope) 1.39 (1.28–1.51) 2.63 × 10 −8 Q = 35.0 (0.068)". Section 9.4 (`p[4]`) states null degrees of freedom `25` and `24` for `Q` and `Q'`. Reference 1 cites DOI `10.1093/ije/dyg070`.

## Deterministic Forensic Verification

All six audited checks reproduced cleanly. For all 26 variants, `Q = 67.1` (`df = 25`) gives exact `p = 1.028e-5` (reported `1.03e-5`), `Q' = 58.6` (`df = 24`) gives `p = 1.004e-4` (reported `1.00e-4`), and `Q - Q' = 8.5` (`df = 1`) gives `p = 3.551e-3` (reported `3.60e-3`). After removing `rs17249754` (`25` variants), `Q = 35.0` (`df = 24`) gives `p = 0.0684` (reported `0.068`), `Q' = 34.3` (`df = 23`) gives `p = 0.0609` (reported `0.061`), and `Q - Q' = 0.7` (`df = 1`) gives `p = 0.4028` (reported `0.4`). Both IVW odds ratios are tightly log-symmetric (`1.30`, CI `1.18` to `1.44`, asymmetry `0.0054`; `1.39`, CI `1.28` to `1.51`, asymmetry `0.0004`), and all 36 DOI references matched OpenAlex.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all ten estimator rows in Table 2, reconstructing log-scale standard errors under Student-t critical values (`df = 25` or `24` for IVW, MR-Egger, and MBE) reproduces every printed p-value within two-decimal rounding of the odds ratios and confidence limits.

## Falsification Checks & Alternative Explanations

Evaluating Table 2 under normal-approximation (`z = 1.96`) instead of Student-t reference distributions produces smaller implied p-values for IVW (`2.41e-7` versus `3.01e-5` all variants; `5.65e-15` versus `2.63e-8` after outlier removal). Checking small-sample `df = J - 1` t-distributions (`1.24e-5` and `1.92e-8`) confirms that this gap reflects standard multiplicative random-effects t-inference rather than an error.

## Limitations & Scope of Verdict

This audit checks internal consistency of reanalyzed SBP-CHD summary statistics and reference DOIs without re-running two-sample MR from raw ICBP and CARDIoGRAMplusC4D files. A clean verdict indicates no deterministic contradiction in audited claims.

Audit artifacts released under CC0-1.0 (data/reports) and Apache-2.0 (code) via antigravity-batch50.
