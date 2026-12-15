# Audit Report: Effect of treatment delay on the effectiveness and safety of antifibrinolytics in acute severe haemorrhage: a meta-analysis of individual patient-level data from 40 138 bleeding patients

- Work ID: `nutr-pmc5773762`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32455-8`
- PMCID: `PMC5773762`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

The target paper is a 2018 individual patient-level data (IPD) meta-analysis in The Lancet (DOI 10.1016/s0140-6736(17)32455-8) pooling 20 127 trauma patients from CRASH-2 and 20 011 women with post-partum haemorrhage from WOMAN (total 40 138 patients). The canonical anchor is the Europe PMC JATS full-text XML (`pmc_pmc5773762`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study protocol was registered on PROSPERO (42016052155). Although two ClinicalTrials.gov identifiers (`NCT01060176` and `NCT02936661`) appear in the Results text, they identify ongoing external trials with no published data found during the literature search rather than this meta-analysis itself.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 1 baseline time-to-treatment categories, Table 1 systolic blood pressure subgroup means and SDs, Table 2 bleeding mortality by treatment allocation, and three primary logistic-regression odds ratios reported in the Results. All verbatim quotes use The Lancet's middle-dot decimal notation (`·`) and space thousands separators and are stored in `proof.json`. Key claims include overall survival from bleeding (`OR=1·20, 95% CI 1·08-1·33; p=0·001`), immediate treatment benefit (`OR=1·72, 95% CI 1·42-2·10; p<0·0001`), and myocardial infarction (`OR=0·64, 95% CI 0·43-0·97; p=0·0371`).

## Deterministic Forensic Verification

All six forensic checks returned `REPRODUCED_CLEAN`.

1. `chk-t1-time-to-treatment` (`contingency`). CRASH-2 time-to-treatment counts (7452, 6033, 6634, plus 8 missing) sum to 20 127; WOMAN counts (9572, 5356, 4974, plus 109 excluded) sum to 20 011; combined column totals (17 024, 11 389, 11 608, 117) sum to 40 138. All six complete-case category percentages (37.0%, 30.0%, 33.0% for CRASH-2 on n=20 119; 48.1%, 26.9%, 25.0% for WOMAN on n=19 902) reproduce exactly to one decimal place.
2. `chk-t1-sbp-mean-sd` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`). Combining complete-case systolic blood pressure in CRASH-2 (n=20 098, mean 97.0 mm Hg, SD 27.9) and WOMAN (n=20 006, mean 100.8 mm Hg, SD 22.7) yields a weighted mean of 98.896 mm Hg (printed 98.9) and a feasible ANOVA pooled SD interval of 25.456 to 25.563 mm Hg, which contains the printed 25.5 mm Hg.
3. `chk-t2-bleeding-deaths` (`contingency`). Combined deaths due to bleeding are 644/20 094 (3.2%) with tranexamic acid and 764/20 044 (3.8%) with placebo, summing to 40 138. Derived unadjusted odds ratio for survival from bleeding is 1.1968 (95% CI 1.0756-1.3316) with Fisher exact p = 0.00102, closely matching the printed trial-adjusted OR of 1.20 (1.08-1.33; p = 0.001).
4. `chk-or-overall-survival-1-20` (`table_ratio_and_subgroup`). Geometric midpoint of 1.08 and 1.33 is 1.198 (asymmetry z = 0.0236), matching OR = 1.20 and p = 0.001 (implied Wald p = 0.0006).
5. `chk-or-immediate-1-72` (`table_ratio_and_subgroup`). Geometric midpoint of 1.42 and 2.10 is 1.727 (asymmetry z = 0.0398), matching OR = 1.72 and p < 0.0001.
6. `chk-or-mi-0-64` (`table_ratio_and_subgroup`). Geometric midpoint of 0.43 and 0.97 is 0.646 (asymmetry z = 0.0437), matching OR = 0.64 and p = 0.0371 (implied Wald p = 0.0315; unadjusted Table 2 OR from 37/20 094 vs 58/20 044 is 0.6357).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the six checks in `proof.json`, every percentage across all 30 cells of Table 2 (six outcome rows by six trial/total columns) was verified against its printed denominator and matched within one-decimal rounding. Table 1 age and time-to-treatment weighted means also match within one-decimal rounding of the printed trial means: `(20 125 * 34.6 + 20 004 * 28.5) / 40 129 = 31.559` (feasible around 31.5 because underlying trial means can be 34.55 and 28.45, giving 31.509) and `(20 119 * 2.8 + 19 902 * 2.5) / 40 021 = 2.651` (printed 2.7).

## Falsification Checks & Alternative Explanations

Before concluding `REPRODUCED_CLEAN`, two potential flags were ruled out. First, `NCT01060176` and `NCT02936661` are ongoing third-party trials identified in the systematic review rather than trial registrations for this IPD meta-analysis, so `registry_diff` does not apply to them. Second, the unadjusted Table 2 counts for myocardial infarction (37/20 094 vs 58/20 044) give a crude OR of 0.6357 (95% CI 0.4207-0.9606), whose slight difference from the printed 0.64 (0.43-0.97) reflects trial stratification in the logistic model.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the printed contingency counts, percentages, pooled baseline means and SDs, and main logistic-regression ORs and CIs in the published XML. Individual patient-level datasets from CRASH-2 and WOMAN, the supplementary appendix (including the 60-minute stratified tables and misclassification Monte Carlo draws), and the model 3 polynomial spline curves in Figures 3 and 4 were not available for independent re-estimation.
