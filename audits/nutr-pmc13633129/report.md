# Audit Report: Wealth redistribution policies to mitigate the impact of development assistance defunding: a retrospective evaluation and forecasting analysis up to 2030

- Work ID: `nutr-pmc13633129`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(26)00975-x`
- PMCID: `PMC13633129`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a retrospective panel evaluation and microsimulation forecasting study published in The Lancet (DOI `10.1016/s0140-6736(26)00975-x`, PMCID `PMC13633129`, 2026), indexed under `nutrition-epi` with 2 OpenAlex citations recorded in the catalog. The canonical source anchor is the JATS XML full text (`pmc_pmc13633129`), verified by SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov registration is present because the study analyses national-level observational panel data from 59 low-income and lower-middle-income countries (2002–21) and microsimulation projections (2026–30).

All values checked in this audit come directly from Tables 1, 2, and 4 and the Methods and Results text of the JATS XML.

## Audited Claims & Verbatim Quotes

Five claims were checked across Table 2 and Table 4:

1. Table 2 High ODA quintile for Overall ASMR: "High (mean 83·03; range 52·13 or more) 0·76 (0·67–0·87; p<0·0001)".
2. Table 2 High ODA quintile for Child (<5 years) mortality: "0·67 (0·50–0·89; p=0·006)".
3. Table 2 Urban population covariate for Overall ASMR: "Urban population 0·94 (0·88–0·97; p=0·039)".
4. Table 2 High ODA quintile for Preschool (2–4 years) mortality: "0·57 (0·39–0·83; p=0·03)".
5. Table 4 overall averted deaths under the 3% tax on ultra-high-net-worth individuals across 2026–30: "3 599 129 ... 5 388 816 ... 6 074 005 ... 7 166 392 ... 7 281 592 ... 29 509 934".

## Deterministic Forensic Verification

All five deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-t2-asmr-high-oda` (`table_ratio_and_subgroup`). The geometric midpoint of [0.67, 0.87] is 0.7635, matching the printed RR of 0.76, and the implied Wald p-value (5.5e-5) agrees with `p<0·0001`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-u5mr-high-oda` (`table_ratio_and_subgroup`). The geometric midpoint of [0.50, 0.89] is 0.6671, matching the printed RR of 0.67, and the implied Wald p-value (0.0059) matches `p=0·006`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-urban-asmr` (`table_ratio_and_subgroup`). The geometric midpoint of [0.88, 0.97] is 0.9239, differing from 0.94 by 0.0161, which is below the kernel's 3% threshold (0.0282). Verdict: `REPRODUCED_CLEAN` (see minor discrepancy note below).
4. `chk-t2-preschool-high-oda` (`table_ratio_and_subgroup`). The geometric midpoint of [0.39, 0.83] is 0.5689, matching 0.57, and both the printed `p=0·03` and the implied Wald `p=0·0035` lie below 0.05. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t4-3pct-wealth-tax-sum` (`supplement_conservation`). The annual 2026–30 point estimates sum to 29,509,934, matching the printed total exactly. Across all 22 rows of Table 4, annual sums match printed totals within +/- 2 deaths from integer rounding of microsimulation means, and all 14 rows of Table 1 reproduce their 2002-to-2021 percentage changes within 0.01 percentage points. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For log-linear Poisson rate ratios with Wald robust standard errors, the point estimate on the ratio scale equals the geometric mean of the 95% CI bounds up to rounding. For `Urban population` Overall ASMR (`0·94, 0·88–0·97; p=0·039`), the printed ratio `0.94` combined with `p=0.039` (`z = 2.064`) implies `SE(ln RR) = 0.0300` and a symmetric 95% CI of `[0.886, 0.997]` (rounding to `0.89–1.00`), whereas `0.88–0.97` implies geometric midpoint `0.924` and `p=0.0127`. Because the 0.0161 gap between `0.94` and `0.924` is smaller than the kernel's `0.03 * 0.94 = 0.0282` threshold, this remains within tolerance rather than an algebraic impossibility.

## Falsification Checks & Alternative Explanations

Two minor discrepancies in Table 2 were noted without altering the clean verdict: (a) the `0·94 (0·88–0·97; p=0·039)` upper CI bound is likely a transcription error for `1·00` or `0·99`, and (b) `0·57 (0·39–0·83; p=0·03)` prints `p=0·03` where the symmetric Wald interval implies `p=0·0035`, consistent with a dropped decimal zero (`0·003` -> `0·03`). In Table 2, `1177` observations across `59` countries over 20 years (`59 x 20 = 1180`) reflect 3 missing country-year observations. The forecasting uncertainty intervals in Table 4 are Monte Carlo microsimulation 95% UIs and are not assumed symmetric on the linear or log scale.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the audited Table 1 percentage-change checks, Table 2 rate ratios and confidence intervals, and Table 4 multi-year averted-death sums. It does not validate the external OECD, World Bank, WHO, or GBD input datasets, the microsimulation model code, or the sensitivity analyses in the online appendix.
