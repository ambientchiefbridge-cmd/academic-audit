# Audit Report: Ethnic differences in SARS-CoV-2 infection and COVID-19-related hospitalisation, intensive care unit admission, and death in 17 million adults in England: an observational cohort study using the OpenSAFELY platform

- Work ID: `nutr-pmc8087292`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00634-6`
- PMCID: `PMC8087292`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the OpenSAFELY observational cohort study of ethnic differences in SARS-CoV-2 testing, positive test results, hospital admission, intensive care unit (ICU) admission, and COVID-19 mortality across 17 288 532 adults in England published in The Lancet (DOI `10.1016/s0140-6736(21)00634-6`, PMCID `PMC8087292`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8087292`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a retrospective observational electronic health record cohort study.

The JATS document contains two large tables (`tbl1` and `tbl2`) and four figures. No figure image was digitized; all audited counts, percentages, and Cox proportional hazards estimates were extracted directly from `tbl1`, `tbl2`, and the Methods and Results sections.

## Audited Claims & Verbatim Quotes

Four claims covering baseline cohort partitioning and primary wave-1 mortality and ICU hazard ratios were audited against the JATS XML:

1. Table 1 (`tbl1`) sex distribution across six ethnic groups (`White`, `South Asian`, `Black`, `Mixed`, `Other`, `Unknown`): `Female 8 638 780 (50·0%)` overall and `5 650 496 (51·9%)`, `490 641 (47·9%)`, `169 832 (49·8%)`, `87 678 (51·4%)`, `157 832 (49·2%)`, and `2 082 301 (45·7%)` across ethnic groups.
2. Table 2 (`tbl2`) fully adjusted wave-1 COVID-19-related death hazard ratio for `South Asian`: `1·26 (1·15–1·37)`.
3. Table 2 (`tbl2`) fully adjusted wave-1 COVID-19-related death hazard ratio for `Black`: `1·51 (1·33–1·71)`.
4. Table 2 (`tbl2`) fully adjusted wave-1 COVID-19-related ICU admission hazard ratio for `South Asian`: `2·18 (1·92–2·48)`.

## Deterministic Forensic Verification

Four checks were executed using the `contingency` and `table_ratio_and_subgroup` kernel verifiers:

1. `chk-t1-sex-by-ethnicity` (`contingency`): Tests the 6x2 sex-by-ethnicity table against all six printed ethnic-group row totals (`10 877 978`, `1 025 319`, `340 912`, `170 484`, `320 788`, `4 553 051`), both overall column totals (`8 638 780` female, `8 649 752` male), the grand cohort total (`17 288 532`), and all 12 printed percentages at one decimal place. Every margin and percentage reproduced exactly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-hr-sa-death` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `[1.15, 1.37]` as `1.2552`, matching the printed `1.26` within two-decimal rounding. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-hr-black-death` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `[1.33, 1.71]` as `1.5081`, matching the printed `1.51`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-hr-sa-icu` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `[1.92, 2.48]` as `2.1821`, matching the printed `2.18`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In an automated sweep across every categorical row of Table 1 (`Index of Multiple Deprivation`, `Household size`, `Smoking status`, `BMI category`, `HbA1c category`, `Blood pressure`, and all comorbidities), every subgroup sum across the six ethnic categories equals the printed `Overall` count (`N = 17 288 532`), and every printed percentage matches `100 * count / denominator` within `0.1` percentage points. Across all 125 hazard ratios and 95% confidence intervals printed in Table 2 (five adjustment models across five outcomes and five non-reference ethnic groups), every point estimate lies within `0.02` of the log-scale geometric midpoint of its printed confidence bounds.

## Falsification Checks & Alternative Explanations

In Table 2, the cohort size for `COVID-19-related hospital admission` (`17 387 272` across ethnic groups) differs slightly from the `17 288 532` cohort used for the other four outcomes, and the `COVID-19-related intensive care unit admission` ethnic event counts sum to `3111` against the header `n = 3096`. Both differences are explicitly accounted for in the Table 2 footnotes: hospital admission analyses were added at revision when Secondary Uses Service data became available (`footnote †`), and ICU subcategory counts containing cells of five or fewer were rounded to the nearest ten under disclosure-control rules (`footnote ‡`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited Table 1 demographic counts and margins, the full-table consistency sweep of Table 1 and Table 2, and the three audited wave-1 adjusted hazard ratios. Wave-2 estimates presented in Figures 2 to 4 and the 16-category disaggregated estimates in the online appendix were not extracted from figures or supplementary files and were not audited.
