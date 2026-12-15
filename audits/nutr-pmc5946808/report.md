# Audit Report: Development and validation of a Hospital Frailty Risk Score focusing on older people in acute care settings using electronic hospital records: an observational study

- Work ID: `nutr-pmc5946808`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30668-8`
- PMCID: `PMC5946808`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the observational Hospital Frailty Risk Score development and validation study by Gilbert et al. published in The Lancet on May 5, 2018 (DOI 10.1016/s0140-6736(18)30668-8). Using Hospital Episode Statistics (HES) inpatient records across a development cohort (n = 22 139), a national validation cohort (n = 1 013 590), and a local linked validation cohort (n = 569), the authors derived and tested a 109-code ICD-10 frailty score. The canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc5946808`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures come from the JATS XML Results text and Tables 1 and 2. No supplementary appendix or figure images were read.

## Audited Claims & Verbatim Quotes

Five claims were verified deterministically:

1. Table 1 cohort sex counts and percentages (`table-wrap[@id='tbl1']`): "Development cohort (n=22 139) National validation cohort (n=1 013 590) Local validation cohort (n=569) Age (years) 82·5 (5·6) 84·1 (5·9) 79·9 (6·4) Sex Female 12 796 (57·8%) 581 801 (57·4%) 317 (55·7%) Male 9343 (42·2%) 431 789 (42·6%) 252 (44·3%)"
2. Table 1 Hospital Frailty Risk Score categories (`table-wrap[@id='tbl1']`): "HES frailty risk category Low risk (< 5) 14 612 (66·0%) 429 762 (42·4%) 342 (60·1%) Intermediate risk (5–15) 4494 (20·3%) 381 110 (37·6%) 176 (30·9%) High risk (>15) 3033 (13·7%) 202 718 (20·0%) 51 (9·0%)"
3. Table 2 cluster sizes (`table-wrap[@id='tbl2']`): "Number of patients in cluster (% of development cohort) 4907 (22·2%) 3419 (15·4%) 1708 (7·7%) 1979 (8·9%) 3558 (16·1%) 6568 (29·7%)"
4. Adjusted outcome odds ratios in Results (`sec[@id='cesec70']`): "People with high frailty risk had a higher adjusted odds of 30-day mortality than those in the low-risk group (OR 1·71, 95% CI 1·68–1·75). They also had a higher adjusted odds of a long hospital stay (6·03, 5·92–6·10) and of emergency readmission within 30 days (1·48, 1·46–1·50)."

The Validation cohorts Methods section (`sec[@id='cesec50']`) describes random-effects logistic regression: "We fitted logistic regression models to estimate the associations of the Hospital Frailty Risk Score to three outcomes: 30-day mortality, long hospital stay (>10 days in hospital), and emergency readmission within 30 days of discharge (excluding patients who died in hospital). We estimated models with and without adjustment for the effects of patients' age, sex, socioeconomic status, admission history, and Charlson comorbidity index 19 as important predictors of these outcomes. Hospitals were included as random effects in the models to account for similarities in outcomes among patients treated in the same hospital compared with the whole population."

## Deterministic Forensic Verification

Five checks were executed with the repository's forensic kernels:

1. `chk-t1-sex-by-cohort` (contingency). Female and male counts sum exactly to each cohort's sample size (`22 139`, `1 013 590`, `569`), and all six printed percentages (`57.8%`, `42.2%`, `57.4%`, `42.6%`, `55.7%`, `44.3%`) reproduce at 1 decimal. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-frailty-categories` (contingency). Low-, intermediate-, and high-risk category counts sum exactly to each cohort N, and all nine printed percentages reproduce at 1 decimal (`66.0%`, `20.3%`, `13.7%`, `42.4%`, `37.6%`, `20.0%`, `60.1%`, `30.9%`, `9.0%`). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-cluster-conservation` (supplement_conservation). The six cluster sizes in Table 2 (`4907 + 3419 + 1708 + 1979 + 3558 + 6568`) sum exactly to `22 139`. Verdict: REPRODUCED_CLEAN.
4. `chk-or-30d-mortality` (table_ratio_and_subgroup). Adjusted 30-day mortality OR `1.71 (95% CI 1.68-1.75)` gives a geometric midpoint of `1.7146`, within rounding tolerance of `1.71`. Verdict: REPRODUCED_CLEAN.
5. `chk-or-long-stay` (table_ratio_and_subgroup). Adjusted long hospital stay OR `6.03 (95% CI 5.92-6.10)` gives a geometric midpoint of `6.0093`, within 0.34% of `6.03` (and emergency readmission OR `1.48 [1.46-1.50]` gives midpoint `1.4799`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All Table 1 and Table 2 counts and percentages hold with zero residual discrepancy across all three cohorts. Table 2 female counts across the six clusters (`2964 + 2010 + 874 + 980 + 2021 + 3947`) also sum exactly to Table 1's `12 796` women, and all 24 printed Table 2 percentages match at 1 decimal.

## Falsification Checks & Alternative Explanations

In the Results prose, one paragraph reports appendix-referenced denominators of `434 952` (low risk, `63 938` with >=3 admissions = `14.7%`) and `204 514` (high risk, `100 621` = `49.2%`), which exceed Table 1's `429 762` and `202 718` by `5190` and `1796` patients. Both percentages match at 1 decimal (`14.700%` and `49.200%`), and Methods explicitly note a sensitivity analysis including or excluding development-cohort overlap, so this difference reflects a disclosed sensitivity subset rather than an arithmetic contradiction.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers Table 1 and Table 2 counts and percentages and the primary outcome odds ratios. It does not re-fit the random-effects logistic models on HES microdata or inspect the supplementary appendix.
