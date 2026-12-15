# Audit Report: Partial-breast radiotherapy after breast conservation surgery for patients with early breast cancer (UK IMPORT LOW trial): 5-year results from a multicentre, randomised, controlled, phase 3, non-inferiority trial

- Work ID: `clin-pmc5594247`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)31145-5`
- PMCID: `PMC5594247`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 5-year primary report of the UK IMPORT LOW multicentre, phase 3, non-inferiority randomised controlled trial comparing whole-breast, reduced-dose, and partial-breast radiotherapy after breast conservation surgery (DOI 10.1016/s0140-6736(17)31145-5). The canonical anchors recorded in `source_snapshot.json` are the JATS XML full text (`pmc_pmc5594247`) and ClinicalTrials.gov record NCT00814567 (`ctgov_nct00814567`). Between May 3, 2007, and Oct 5, 2010, 2018 women were recruited; two withdrew consent for data use, leaving 2016 in the intention-to-treat analysis (674 whole-breast, 673 reduced-dose, 669 partial-breast).

## Audited Claims & Verbatim Quotes

Five claims were extracted for verification: (1) Table 1 pathological node status (`Positive 24/674 (4%) 19/673 (3%) 16/669 (2%) Negative 650/674 (96%) 654/673 (97%) 653/669 (98%)`); (2) Table 2 reduced-dose local relapse hazard ratio `0·33 (0·09-1·20), p=0·077`; (3) Table 2 partial-breast local relapse hazard ratio `0·65 (0·23-1·84), p=0·420`; (4) Table 5 clinician-assessed worst normal-tissue effects partial-breast hazard ratio `0·69 (0·53-0·90), p=0·006`; and (5) trial registration `ISRCTN12852634` and `NCT00814567`.

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

1. `chk-t1-node-status` (`contingency`): REPRODUCED_CLEAN. Node status counts sum exactly to 674, 673, and 669 (2016 total), and all six percentages (4%, 96%, 3%, 97%, 2%, 98%) reproduce at 0 decimals.
2. `chk-t2-local-relapse-hr-rd` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(0.09, 1.20)` is `0.329`, matching the printed HR `0.33` and `p = 0.077`.
3. `chk-t2-local-relapse-hr-pb` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(0.23, 1.84)` is `0.651`, matching the printed HR `0.65` and `p = 0.420`.
4. `chk-t5-worst-nte-hr-pb` (`table_ratio_and_subgroup`): REPRODUCED_CLEAN. The geometric midpoint of `(0.53, 0.90)` is `0.691`, matching the printed HR `0.69` and `p = 0.006`.
5. `chk-registry-nct00814567` (`registry_diff`): REPRODUCED_CLEAN. NCT00814567 lists actual enrollment 2018 (matching the 2018 recruited and 2016 analyzed after 2 withdrawals) and primary outcome `Local tumor control in the ipsilateral breast` at 5 years. Retrospective registration is not flagged because the trial was registered in `ISRCTN12852634`.

## Counterfactual Mechanism & Sensitivity Analysis

All 20 hazard ratios and 95% CIs across Table 2 (efficacy outcomes) and Table 5 (clinician-assessed late adverse events) were screened for log-scale midpoint symmetry, and every printed HR fell within `0.015` of its geometric bound midpoint. Note that in the Discussion, the paper cites `NSABP NCT00103181` as an external comparator trial; `NCT00814567` (and `ISRCTN12852634`) are the IMPORT LOW registrations.

## Falsification Checks & Alternative Explanations

In Table 3 (`Non-breast second primary`, Whole breast `n=35`), individual tumour sites sum to `10+11+5+4+3+1 = 34` plus `1` sarcoma = `35`? No, `10+11+5+4+0+1+0+3+1+0+0+0+1 = 36`, which is explained by footnote `§` noting one patient had both colorectal and lung second primaries (`36 - 1 = 35`). In the Results photographic substudy text, `31 (10%) of 333` in the partial-breast group at 2 years corresponds to `9.31%` (rounded as 10% alongside `32/335 = 9.55%` and `37/332 = 11.14%`), noted below as a minor secondary substudy rounding discrepancy.

## Limitations & Scope of Verdict

This audit does not re-run Cox regression, Kaplan-Meier cumulative incidence curves, or longitudinal GEE models on patient-level data. Discrepancy seen but not counted: the single 1-percentage-point rounding slip (`31/333 = 9.31%` printed as `10%`) in the secondary 2-year photographic substudy prose.
