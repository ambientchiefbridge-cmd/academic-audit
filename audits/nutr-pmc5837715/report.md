# Forensic Audit Report: nutr-pmc5837715

## Target Work & Canonical Source Anchors

This audit examines Hartwig, Davey Smith, and Bowden (2017), "Robust inference in summary data Mendelian randomization via the zero modal pleiotropy assumption," in the International Journal of Epidemiology (DOI 10.1093/ije/dyx102, PMCID PMC5837715, OpenAlex W2613603864, published 2017-07-12). Checks anchor to cached JATS XML source pmc_pmc5837715 (SHA-256 60466bb91477fe6319276bd0b606c4a7ef95ad1d99e3a6843b076bda9a3ea7f9).

Priority linkage metadata records nine prior links: a same-team link for Jack Bowden and George Davey Smith to appl-pmc6734942, same-author links for George Davey Smith to appl-pmc6734942, appl-pmc8159796, and appl-pmc8546498, same-institution links for the MRC Integrative Epidemiology Unit (appl-pmc6734942, appl-pmc8159796) and the University of Bristol (appl-pmc8546498, nutr-pmc2020496), and a same-journal link to appl-pmc6734942. These links guide prioritization only and carry zero weight in this verdict.

## Audited Claims & Verbatim Quotes

Three applied Mendelian randomization estimates from Section 3.4 and Table 4, plus two DOIs, were anchored verbatim:

1. Section 3.4 (`sec[3]/sec[4]/p[2]`): "HDL-C being associated with a 0.254 (95% CI: 0.115; 0.393) decrease in CHD ln(odds). Ho"
2. Section 3.4 (`sec[3]/sec[4]/p[2]`): "y, the IVW method suggested a 0.163 (95% CI: 0.027; 0.298) increase in CHD ln(odds) per"
3. Table 4 (`tr[1]`): "LDL-C IVW 0.476 0.060 0.357; 0.595 1.8 × 10 −11"
4. Reference 1 (`ref[1]`): DOI `10.1093/ije/dyg070` (Davey Smith and Ebrahim, 2003).
5. Reference 4 (`ref[4]`): DOI `10.1002/gepi.21758` (Burgess, Butterworth, and Thompson, 2013).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All five checks returned clean results. In `c1_hdl_ivw_ci`, HDL-C IVW decrease 0.254 equals the exact midpoint of [0.115, 0.393] with half-width 0.139 matching SE 0.070 under a t-distribution. In `c2_urate_ivw_ci`, urate IVW estimate 0.163 lies 0.0005 from the [0.027, 0.298] midpoint and matches Table 4 SE 0.066 and `t(30)` p = 0.020. In `c3_table4_ldlc_ivw_reg`, LDL-C IVW beta 0.476, SE 0.060, and 95% CI [0.357, 0.595] reproduce symmetrically with half-width ratio 1.983. Across all 24 rows in Table 4, beta, SE, CI, and p-value align with finite-sample `t` inference within three-decimal rounding. All 20 DOI-bearing references matched OpenAlex cleanly (`c4_ref1_davey_smith_2003`, `c5_ref4_burgess_2013`). Fabrication screening across five tables flagged zero anomalies.

## Counterfactual Mechanism & Sensitivity Analysis

Using finite-sample `t` quantiles rather than 1.960 accounts for the urate IVW half-width-to-SE ratio of 2.053 (`t(30)` quantile 2.042 plus rounding). Any SE or CI mismatch outside three-decimal rounding would trigger a regression consistency failure.

## Falsification Checks & Alternative Explanations

Inspection of all five tables and Section 2.6 confirmed that Tables 1 to 3 report means over 10,000 Monte Carlo replicates, where single-sample GRIM checks do not apply. Table 4 contains a non-mathematical caption oversight naming only urate despite tabulating four exposures. Section 6 discloses MRC grants MC_UU_12013/1, MC_UU_12013/9, and MR/N501906/1.

## Limitations & Scope of Verdict

This clean verdict covers only internally verifiable estimates, intervals, table screens, and DOI resolution in PMC5837715. External R 3.3.1 simulation scripts and GLGC or CARDIoGRAM inputs were not re-executed.

Audit bundle released under CC0-1.0 (report text) and Apache-2.0 (verification tooling) as part of antigravity-batch50.
