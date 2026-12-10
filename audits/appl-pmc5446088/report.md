# Forensic Audit Report: appl-pmc5446088

## Target Work & Canonical Source Anchors

This audit examines Bowden, Del Greco M, Minelli, Davey Smith, Sheehan, and Thompson (2016), "Assessing the suitability of summary data for two-sample Mendelian randomization analyses using MR-Egger regression: the role of the I2 statistic," in the International Journal of Epidemiology (DOI 10.1093/ije/dyw220, PMCID PMC5446088, OpenAlex W2508534964, published 2016-09-11). Checks anchor to cached JATS XML source pmc_pmc5446088 (SHA-256 dc413952076fd27d39ac77bb20b45617f6096fdcbd1c241453362f2fa84fd4de).

Priority linkage metadata records nine prior links: a same-team link for Jack Bowden and George Davey Smith to appl-pmc6734942, same-author links for Jack Bowden (appl-pmc6734942) and George Davey Smith (appl-pmc8159796, appl-pmc8546498), same-institution links for the University of Bristol (appl-pmc6734942, appl-pmc8159796, appl-pmc8546498, nutr-pmc2020496), and a same-journal link to appl-pmc6734942. These links prioritize screening only and carry zero weight here.

## Audited Claims & Verbatim Quotes

Three applied LDL-c regression rows from Table 3 (57 genetic variants) and two DOIs were anchored verbatim:

1. Table 3 (`tr[2]`): "β I V W 0.45 0.053 8.51 1.13e-11"
2. Table 3 (`tr[5]`): "β 1 E 0.632 0.0975 6.481 2.66e-08"
3. Table 3 (`tr[4]`): "β 0 E −0.0102 0.0046 −2.23 0.0298"
4. Reference 1 (`ref[1]`): DOI `10.1093/ije/dyg070` (Davey Smith and Ebrahim, 2003).
5. Reference 8 (`ref[8]`): DOI `10.1093/eurheartj/eht571` (Holmes et al., 2015).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All five checks passed cleanly. In `c1_table3_ivw_reg`, IVW beta 0.45 and SE 0.053 yield ratio 8.491, matching printed `t = 8.51` within two-decimal rounding and reproducing `t(56)` `p = 1.13e-11`. In `c2_table3_egger_slope_reg`, MR-Egger slope 0.632 divided by SE 0.0975 gives 6.482 versus printed `t = 6.481`, reproducing `t(55)` `p = 2.66e-08`. In `c3_table3_egger_intercept_nhst`, two-sided `t(-2.23, df = 55)` yields exact `p = 0.02984`, matching printed 0.0298. Across all 15 OpenAlex-checked DOIs, zero mismatches occurred (`c4_ref1_davey_smith_2003`, `c5_ref8_holmes_2015`).

## Counterfactual Mechanism & Sensitivity Analysis

The remaining SIMEX row (`β1E = 0.6500`, `SE = 0.10000`, `t = 6.47`, `p = 2.76e-08`) yields `6.50` versus 6.47 (0.46% offset), explained by trailing-zero padding of two-decimal values (such as `0.6498 / 0.1004 = 6.472`, `t(55)` `p = 2.76e-08`).

## Falsification Checks & Alternative Explanations

Automated screening flagged one terminal-digit anomaly (`chi2 = 287.36`, 38 of 44 tokens ending in 0). Inspecting Tables 1 to 3 falsified this lead completely. Tables 1 and 2 report two-decimal Monte Carlo simulation means and power across five scenarios with exact parameter targets `0.00`, `0.10`, `-0.10`, and `1.00`, saturated power `1.00` (37 cells), unbiased null means `0.00` (46 cells), and fixed design-grid `I^2_GX` parameters (`0.90`, `0.60`, `0.50`, `0.40`). Empirical Table 3 shows uniform terminal digits (only 2 of 20 tokens end in 0). Funding blocks disclose MRC grants MR/N501906/1 and MC_UU_12013/1; acknowledgements state no conflict of interest.

## Limitations & Scope of Verdict

This clean verdict covers only internally verifiable Table 3 regressions, simulation table digit audits, and DOI resolution in PMC5446088. External R `simex()` scripts and GLGC or CARDIoGRAM datasets were not re-executed.

Audit bundle released under CC0-1.0 (report text) and Apache-2.0 (verification tooling) as part of antigravity-batch50.
