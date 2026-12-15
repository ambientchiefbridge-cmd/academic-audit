# Audit Report: 6 versus 12 months of adjuvant trastuzumab for HER2-positive early breast cancer (PERSEPHONE): 4-year disease-free survival results of a randomised phase 3 non-inferiority trial

- Work ID: `clin-pmc6615016`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)30650-6`
- PMCID: `PMC6615016`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2019 *Lancet* report of the PERSEPHONE randomised phase 3 non-inferiority trial comparing 6 months versus 12 months of adjuvant trastuzumab in 4088 analysed patients with HER2-positive early breast cancer across 152 UK centres (DOI `10.1016/s0140-6736(19)30650-6`, PMCID `PMC6615016`). The canonical source anchors recorded in `source_snapshot.json` with verified SHA-256 digests are the PMC JATS XML full text (`pmc_pmc6615016`) and the ClinicalTrials.gov API v2 record `NCT00712140` (`ctgov_nct00712140`).

Between Oct 4, 2007, and July 31, 2015, 4089 patients were randomised (1:1); one double randomisation was excluded, leaving 2045 patients in the 12-month arm and 2043 in the 6-month arm. Non-inferiority was prespecified as an absolute margin of 3% below the 12-month arm's 4-year disease-free survival, tested using the upper limit of the two-sided 90% confidence interval (one-sided 5% alpha) of the hazard ratio (HR). No figure images or supplementary PDFs were read in the deterministic checks below.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover registry alignment (`NCT00712140` alongside prospective `ISRCTN 52968807` and `EudraCT 2006-007018-39`), the primary 4-year disease-free survival (DFS) HR and 90% CI, Table 1 baseline oestrogen receptor status, Table 2 DFS relapse-or-death event counts, and Table 3 severe adverse events and cardiotoxicity discontinuations.

Verbatim quotes verified against `pmc_pmc6615016` include the registration statement (`EudraCT (number 2006-007018-39), ISRCTN (number 52968807), and ClinicalTrials.gov (number NCT00712140 )`), the primary HR sentence (`The HR for relapse or death with 6 months compared with 12 months trastuzumab was 1·07 (90% CI 0·93-1·24, non-inferiority p=0·011)`), Table 1 ER status (`Negative 633 (31%) 632 (31%) Positive 1412 (69%) 1411 (69%)`), Table 2 event counts (`Relapse or death 247 (12%) 265 (13%)`), and Table 3 safety counts (`Adverse event with severe * CTCAE grade 459/1894 (24%) ... 373/1939 (19%)` and `Stopped trastuzumab permanently due to cardiac toxicity 146/1894 (8%) ... 61/1939 (3%)`).

## Deterministic Forensic Verification

All six forensic kernel checks passed with zero anomalies:

1. `chk-registry-nct00712140` (`registry_diff`): `NCT00712140` registers `"Disease-free survival"` as the primary outcome and estimated enrollment `4000`, matching the published 4-year DFS primary endpoint and `4088` analysed participants (ratio `1.022`). Secondary IDs in `NCT00712140` cross-list `EUDRACT: 2006-007018-39` and `ISRCTN 52968807`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-hr-dfs-primary` (`table_ratio_and_subgroup`): For the primary DFS HR `1.07 (90% CI 0.93–1.24)`, the implied log-scale geometric midpoint is `1.074` (asymmetry z `0.0413`), matching the printed `1.07` within rounding bounds. Note that the printed `p = 0.011` is the prespecified one-sided non-inferiority test against the derived HR margin of `1.32`, whereas the printed two-sided superiority `p` is `0.42` (consistent with the 90% CI covering `1.00`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-er-status` (`contingency`): Table 1 oestrogen receptor counts (`[633, 1412]` vs `[632, 1411]`) sum to `2045` and `2043` (`4088` total), and all four printed integer percentages (`31%`, `69%`, `31%`, `69%`) reproduce exactly (`633/2045 = 30.95%`, `632/2043 = 30.93%`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-dfs-events` (`contingency`): Table 2 primary relapse-or-death counts (`247` of `2045`, `1798` event-free; `265` of `2043`, `1778` event-free) reproduce the printed percentages `12%` (`12.08%`) and `13%` (`12.97%`) and sum to the reported `512` events overall (`247 + 265 = 512`, `12.52%` vs printed `13%`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-severe-ae` (`contingency`): Table 3 severe CTCAE adverse events (`459` of `1894` [24%] in 12-month vs `373` of `1939` [19%] in 6-month) reproduce printed percentages (`24.23%`, `19.24%`) and the printed `p = 0.00020` (chi-square `0.000175`, Yates `0.000205`, Fisher `0.000195`). Verdict: `REPRODUCED_CLEAN`.
6. `chk-t3-cardiotox-stop` (`contingency`): Table 3 early cessation for cardiac toxicity (`146` of `1894` [8%] vs `61` of `1939` [3%]) reproduces printed percentages (`7.71%`, `3.15%`) and `p < 0.0001` (exact `p < 1e-8`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Off-bundle checks of all other survival HRs reported in the Results (overall survival HR `1.14 [90% CI 0.95–1.37]`, stratified OS HR `1.13 [90% CI 0.94–1.35]`, 6-month landmark DFS HR `1.07 [90% CI 0.92–1.24]`, and landmark OS HR `1.13 [90% CI 0.94–1.37]`) as well as Table 3 clinical cardiac dysfunction (`224/1968` vs `155/1994`, printed `p = 0.00014`, Yates `0.000140`) all passed with zero anomalies. Sensitivity to rounding is negligible: every Table 1, Table 2, and Table 3 percentage matches exact binomial division rounded to integer percent, and all five HRs match their 90% CI geometric midpoints to within `0.005`.

## Falsification Checks & Alternative Explanations

Precheck flagged `NCT00712140` for a 281-day gap between `startDate` (`2007-10`) and `studyFirstSubmitDate` (`2008-07-08`). Verification against primary WHO/ICMJE registries confirms prospective registration prior to patient enrollment (Oct 4, 2007): the trial was registered at ISRCTN (`ISRCTN 52968807`) on Feb 13, 2007, and registered in EudraCT (`2006-007018-39`), and both prospective identifiers are explicitly recorded in the paper's Abstract and Methods as well as in `NCT00712140`'s `secondaryIdInfos`. Thus, the ClinicalTrials.gov submission lag reflects secondary cross-listing rather than retrospective registration.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the six verified checks and off-bundle verification of the secondary survival HRs and cardiac dysfunction p-value. It does not assess individual participant survival curves, the forest-plot subgroup heterogeneity tests (`Figure 3`), quality-of-life EQ-5D-3L trajectories, or the external appendix tables (`appendix`). Precheck reference retraction lookup returned HTTP 429, so bibliography-wide DOI checks were not completed.
