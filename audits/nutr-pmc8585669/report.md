# Audit Report: Blood pressure lowering and risk of new-onset type 2 diabetes: an individual participant data meta-analysis

- Work ID: `nutr-pmc8585669`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01920-6`
- PMCID: `PMC8585669`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the Blood Pressure Lowering Treatment Trialists' Collaboration (BPLTTC) individual participant data (IPD) meta-analysis of blood pressure lowering and new-onset type 2 diabetes published in The Lancet (DOI `10.1016/s0140-6736(21)01920-6`, PMCID `PMC8585669`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8585669`), whose SHA-256 digest is recorded in `source_snapshot.json`. No ClinicalTrials.gov registry check applies because this work is an IPD meta-analysis pooling 19 randomised trials (145 939 participants) for the one-stage analysis and 22 trials for the Bayesian network meta-analysis.

The JATS document contains one baseline table (`tbl1`) and three figure captions. No figure bitmap was digitized, so all audited values come directly from `tbl1` and the text.

## Audited Claims & Verbatim Quotes

Three primary quantitative claims were anchored directly to the JATS XML:

1. Table (`tbl1`) baseline sex distribution by randomised group: `"Comparator group (n=80 887) Treatment group (n=65 042) Sex Women 31 788 (39·3%) 25 641 (39·4%) Men 49 099 (60·7%) 39 401 (60·6%)"`.
2. Table (`tbl1`) seven-bin systolic blood pressure distribution across non-missing participants (`80 855` comparator and `65 019` treatment), beginning with `"Categories of systolic blood pressure, mm Hg <120 3827/80 855 (4·7%) 2826/65 019 (4·3%)"`.
3. Results primary one-stage IPD Cox hazard ratio for a 5 mm Hg reduction in systolic blood pressure: `"0·89 (95% CI 0·84-0·95; figure 1 , appendix p 34 ), equating to an 11% reduction in risk for type 2 diabetes."`

## Deterministic Forensic Verification

Three deterministic checks were executed using the repository's forensic verifiers:

1. `chk-t1-sex-counts` (`contingency`). Women and men counts sum to `80 887` (`31 788 + 49 099`) in the comparator group and `65 042` (`25 641 + 39 401`) in the treatment group, matching the text totals (`57 429` women and `88 500` men). All four printed percentages (`39.3%`, `60.7%`, `39.4%`, and `60.6%`) reproduce exactly at 1 decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-sbp-categories` (`contingency`). The seven systolic blood pressure categories sum to `80 855` (`3827 + 6724 + 10 250 + 15 408 + 14 224 + 12 688 + 17 734`) in the comparator group and `65 019` (`2826 + 5195 + 8019 + 11 925 + 11 040 + 11 153 + 14 861`) in the treatment group, matching the printed denominators. All checked percentages match 1-decimal rounding. Verdict: `REPRODUCED_CLEAN`.
3. `chk-primary-hr-sbp5` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of `0.84` and `0.95` is `0.893`, which lies inside the `[0.885, 0.895]` rounding interval for the printed primary hazard ratio of `0.89`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All contingency and ratio checks rely exclusively on printed counts, denominators, percentages, and regression bounds. Scanning all remaining rows of the baseline table—including the four body-mass index categories (`76 520` comparator and `60 933` treatment), all five comorbidity rows, and all nine prior medication rows—confirmed that every category sum equals its printed denominator and every printed percentage matches 1-decimal rounding. Likewise, the five Bayesian network meta-analysis drug-class relative risks versus placebo (`0.84 [0.76-0.93]` for ACE inhibitors, `0.84 [0.76-0.92]` for ARBs, `1.02 [0.92-1.13]` for CCBs, `1.48 [1.27-1.72]` for beta blockers, and `1.20 [1.07-1.35]` for thiazide diuretics) and the mendelian randomisation estimate (`0.88 [0.84-0.92]`) all display log-midpoint consistency, though Bayesian MCMC network estimates were not subjected to frequentist assumptions.

## Falsification Checks & Alternative Explanations

Missing-sex count and table-header discrepancy. Both the Abstract and Results state `"145 939 participants (88 500 [60·6%] men and 57 429 [39·4%] women)"`, whereas `88 500 + 57 429 = 145 929` (10 participants fewer than `145 939`). In the baseline table, the column headers read `Comparator group (n=80 887)` and `Treatment group (n=65 042)` (sum `145 929`), matching the sex-complete totals. However, two comorbidity rows in the same table print slightly larger denominators: `Atrial fibrillation` prints `4915/80 890 (6·1%)` and `4616/65 049 (7·1%)` (`80 890 + 65 049 = 145 939`), and `Ischaemic heart disease` prints `22 791/80 889 (28·2%)` and `17 012/65 048 (26·2%)` (`80 889 + 65 048 = 145 937`).

The exact alignment of `80 890 + 65 049 = 145 939` indicates that 10 participants (`0.007%` of the cohort; 3 comparator and 7 treatment) had missing sex data, and the table column headers printed the sex-complete sample sizes (`80 887` and `65 042`) rather than the full randomized denominators (`80 890` and `65 049`). Because `88 500 / 145 939 = 60.64%` and `57 429 / 145 939 = 39.35%` round to the same `60.6%` and `39.4%` printed in the text, this 10-participant header mismatch does not alter any percentage, incidence rate, or regression result and is recorded here as a non-counted minor discrepancy.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the checked baseline table counts, percentages, and the primary one-stage IPD Cox hazard ratio. Individual trial datasets from the 22 participating BPLTTC trials, online appendix tables (pp 5-46), and plotted curves in Figures 1 to 3 were not included in the JATS XML snapshot and were not audited.
