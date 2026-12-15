# Audit Report: Ovarian cancer screening and mortality in the UK Collaborative Trial of Ovarian Cancer Screening (UKCTOCS): a randomised controlled trial

- Work ID: `clin-pmc4779792`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(15)01224-6`
- PMCID: `PMC4779792`
- Journal: Lancet (London, England) (2016)

## Target Work & Canonical Source Anchors

The target is the 2016 primary mortality analysis of the UK Collaborative Trial of Ovarian Cancer Screening (UKCTOCS), published in The Lancet (DOI 10.1016/s0140-6736(15)01224-6, PMCID PMC4779792). Canonical source anchors are the JATS XML full text (`pmc_pmc4779792`) and ClinicalTrials.gov record NCT00058032 (`ctgov_nct00058032`), both verified by SHA-256 against live public endpoints in `source_snapshot.json`.

Between June 1, 2001, and Oct 21, 2005, 202 638 postmenopausal women aged 50-74 years were randomly assigned 1:1:2 to annual multimodal screening (MMS), annual transvaginal ultrasound screening (USS), or no screening. After post-randomisation exclusions, 202 546 women were eligible for the modified intention-to-screen analysis (50 624 MMS, 50 623 USS, and 101 299 no screening), with follow-up to Dec 31, 2014.

## Audited Claims & Verbatim Quotes

Four claims were audited: (1) Table 1 ethnic origin distributions across all three trial arms and the overall cohort; (2) Table 2 primary ovarian cancer counts and percentages by screening detection status in MMS and USS; (3) Table 3 primary Cox proportional hazards mortality reduction for MMS; and (4) ClinicalTrials.gov NCT00058032 endpoint and enrollment alignment.

Table 1 (`tbl1`) prints ethnic origin counts (`48 845`, `670`, `442`, `428`, `239` for MMS; `48 749`, `717`, `477`, `424`, `256` for USS; `97 598`, `1377`, `936`, `839`, `549` for no screening; and `195 192`, `2764`, `1855`, `1691`, `1044` overall). Table 2 (`tbl2`) prints Primary ovarian cancer totals of `338 (100%)` for MMS and `314 (100%)` for USS. Table 3 (`tbl3`) prints Cox model mortality reduction of `15% (−3 to 30)` with `p=0·10` for MMS and `11% (−7 to 27)` with `p=0·21` for USS.

## Deterministic Forensic Verification

1. `chk-t1-ethnicity-by-arm` (`contingency`). All row totals (`50 624`, `50 623`, `101 299`), column totals (`195 192`, `2764`, `1855`, `1691`, `1044`), and percentages reproduce exactly to 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-primary-ovarian-detection` (`contingency`). Primary ovarian cancer detection breakdowns sum exactly to `338` (MMS) and `314` (USS), and all ten integer-rounded percentages reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-cox-mms-hr` (`table_ratio_and_subgroup`). Converting the printed mortality reduction `1 - HR` of `15% (-3 to 30)` yields `HR = 0.85` (95% CI `0.70` to `1.03`). The geometric midpoint of 0.70 and 1.03 is 0.849, matching 0.85 within 2-decimal rounding, and the interval spans 1.0 consistent with `p=0.10`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct00058032` (`registry_diff`). NCT00058032 primary outcome matches the WHO 2003 ovarian cancer mortality endpoint by Dec 31, 2014 (token overlap 0.36), and analyzed N (202 546) is 99.95% of registered enrollment (202 638). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All verified counts, percentages, and Cox interval bounds are mutually consistent. For Table 3, converting each reported percentage mortality reduction `M% (L% to U%)` across the Cox, Royston-Parmar, and post-hoc weighted log-rank rows to `HR = 1 - M/100` with bounds `[1 - U/100, 1 - L/100]` reproduces log-scale symmetry within rounding (`0.849` vs `0.85` for MMS Cox; `0.884` vs `0.89` for USS Cox). In Table 1, every medical history and baseline categorical row also sums cleanly across the three arms to the printed overall column.

## Falsification Checks & Alternative Explanations

We checked Table 1 missingness and exclusion notes (`92` post-randomisation exclusions from `202 638` randomized to `202 546` analyzed, including one participant in the no screening group who requested removal of all details). On registry timing, NCT00058032 was submitted on April 7, 2003 after recruitment began on June 1, 2001 (prior to the 2005 ICMJE registration mandate), and the trial was registered in ISRCTN22488978 on April 6, 2000 prior to first enrollment. No undisclosed endpoint switch or sample-size discrepancy was observed.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four verified checks across Table 1, Table 2, Table 3, and NCT00058032. Continuous Table 1 measures are reported as medians and IQRs rather than means and SDs, so Carlisle baseline testing was not applicable. Figure data and online appendix tables were not independently re-analyzed from individual-level data.
