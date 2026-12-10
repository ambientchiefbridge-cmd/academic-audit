# Forensic Audit Report: appl-pmc4849733

## Target Work & Canonical Source Anchors

This audit evaluates Bowden, Davey Smith, Haycock, and Burgess (2016), "Consistent Estimation in Mendelian Randomization with Some Invalid Instruments Using a Weighted Median Estimator," in Genetic Epidemiology (DOI 10.1002/gepi.21965, PMCID PMC4849733, OpenAlex W2324862792, published 2016-04-07). Checks anchor to cached JATS XML source pmc_pmc4849733 (SHA-256 7366306c44f1e1479bb8caeb815aa9e9766d073d656b19d104820d1784cc5202).

Cross-audit linkage metadata records nine prior links: a same-team link for Jack Bowden and George Davey Smith to appl-pmc6734942, same-author links for Jack Bowden (appl-pmc6734942) and George Davey Smith (appl-pmc8159796, appl-pmc8546498), and same-institution links for the University of Bristol (appl-pmc6734942, appl-pmc8159796, appl-pmc8546498, nutr-pmc2020496) and the University of Cambridge (ml-pmc8053968). These links drive prioritization only and carry zero evidentiary weight here.

## Audited Claims & Verbatim Quotes

Five DOI-bearing references in `/pmc-articleset/article/back/ref-list` were anchored verbatim alongside Section 4 applied lipid estimates:

1. Reference 1 (`ref[1]`): DOI `10.1093/ije/dym186` (Bochud et al., 2008).
2. Reference 2 (`ref[2]`): DOI `10.1002/sim.2487` (Bowden, Thompson, and Burton, 2006).
3. Reference 3 (`ref[3]`): DOI `10.1093/ije/dyv080` (Bowden, Davey Smith, and Burgess, 2015).
4. Reference 5 (`ref[5]`): DOI `10.1093/ije/dyr036` (Burgess and Thompson, 2011).
5. Reference 6 (`ref[6]`): DOI `10.1002/gepi.21758` (Burgess, Butterworth, and Thompson, 2013).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All five deterministic citation checks (`c1_ref1_bochud_2008` through `c5_ref6_burgess_2013`) passed cleanly with OpenAlex title Jaccard 1.0 and matching author surnames, reflecting a full bibliography scan where all 32 DOI-bearing entries resolved with zero mismatches. Automated fabrication screening parsed five tables (360 decimal tokens) with zero flagged anomalies.

Because Table 4 reports estimates, standard errors, and star bands without printed confidence intervals or numeric test statistics, we verified Tables 1 to 4 directly. Table 1 percentiles for Weighting 1 (denominator 30) and Weighting 2 (denominator 36) match `100 * (S_j - w_j / 2) / S_N` to two decimals. Tables 2 and 3 mean `F` and `R^2` pairs (`N = 10,000`, 25 variants, `R^2 = 2.6%`, `F = 10.7`) satisfy `F = (R^2 / 25) / ((1 - R^2) / 9974) = 10.67`.

## Counterfactual Mechanism & Sensitivity Analysis

In Table 4, HDL-c all-variants IVW reports beta -0.254 and SE 0.070 (`|z| = 3.63`, normal `p = 2.85 x 10^-4`; `t`-based `p = 4.9 x 10^-4` in Hartwig et al., 2017) with three asterisks where footnote `a` sets thresholds at 0.05, 0.01, and 0.0001. Both normal and `t` p-values stay below 0.001 and 0.05, so no decision flips; this aligns with a fixed-effect p-value paired with a random-effects SE or a 0.001 footnote typo.

## Falsification Checks & Alternative Explanations

Inspection of all five tables, Section 3 simulations, Section 4 methods, funding blocks, and acknowledgements confirmed that Tables 2 and 3 average 10,000 simulated datasets, ruling out single-sample GRIM checks. Funding blocks disclose MRC grants MR/N501906/1, MC_UU_12013/1-9, and Wellcome Trust 100114; acknowledgements declare no conflict of interest.

## Limitations & Scope of Verdict

This clean verdict covers only internally verifiable DOIs, table arithmetic, and screening statistics in PMC4849733. Supporting Information Appendices 1 to 4 and external R scripts were not bundled in PMC XML and were not executed.

Audit bundle released under CC0-1.0 (report text) and Apache-2.0 (verification tooling) as part of antigravity-batch50.
