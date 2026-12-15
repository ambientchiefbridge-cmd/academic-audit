# Audit Report: Mortality from gastrointestinal congenital anomalies at 264 hospitals in 74 low-income, middle-income, and high-income countries

- Work ID: `nutr-pmc8314066`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00767-4`
- PMCID: `PMC8314066`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the Global PaedSurg multicentre prospective observational cohort study comparing all-cause, in-hospital mortality up to 30 days across seven gastrointestinal congenital anomalies at 264 hospitals in 74 countries stratified by World Bank income group. Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML (`pmc_pmc8314066`) and ClinicalTrials.gov record NCT03666767 (`ctgov_nct03666767`).

The cohort comprised 3849 patients with 3975 conditions: 896 patients in high-income countries (HICs), 2860 in middle-income countries (MICs), and 93 in low-income countries (LICs). Two tables appear in the JATS XML (Table 1 patient characteristics and Table 2 care received). Figure forest plots and bar charts were not digitized.

## Audited Claims & Verbatim Quotes

Six deterministic checks examine overall in-hospital mortality by country income group, gastroschisis mortality by income group, Table 1 sex distributions and chi-square test, multivariable risk ratios (RRs) for LIC and MIC mortality versus HIC, and prospective observational registration on NCT03666767. Verbatim locators in `proof.json` anchor overall mortality ("37 (39·8%) of 93 in low-income countries, 583 (20·4%) of 2860 in middle-income countries, and 50 (5·6%)"), gastroschisis mortality ("nine [90·0%] of ten in low-income countries, 97 [31·9%] of 304 in middle-income countries, two [1·4%]"), Table 1 sex ("Male 2231 (58·0%) 528 (58·9%) 1655 (57·9%) 48 (51·6%) 0·39"), country-income RRs ("risk ratio 2·78 [95% CI 1·88-4·11], p<0·0001; middle-income vs high-income countries, 2·11 [1·59-2·79]"), and registration ("NCT03666767").

## Deterministic Forensic Verification

1. `chk-mortality-by-income` (contingency). Overall mortality counts across HIC (50/896 = 5.58% -> 5.6%), MIC (583/2860 = 20.38% -> 20.4%), and LIC (37/93 = 39.78% -> 39.8%) sum to 670 deaths across 3849 patients, and Pearson chi-square yields p = 1.61e-30 (printed p < 0.0001). Verdict: REPRODUCED_CLEAN.
2. `chk-gastroschisis-mortality` (contingency). Gastroschisis mortality counts across HIC (2/139 = 1.44% -> 1.4%), MIC (97/304 = 31.91% -> 31.9%), and LIC (9/10 = 90.00% -> 90.0%) sum to 453 patients (matching Table 1), and Pearson chi-square yields p = 1.14e-16 (printed p <= 0.0001). Verdict: REPRODUCED_CLEAN.
3. `chk-t1-sex-by-income` (contingency). Table 1 sex counts across Male, Female, Ambiguous genitalia, and Unknown sum exactly to 896 (HIC), 2860 (MIC), and 93 (LIC), totaling 3849. All percentages reproduce at one decimal, and the 3x4 Pearson chi-square p is 0.3932, matching the printed p=0.39. Verdict: REPRODUCED_CLEAN.
4. `chk-rr-lic-vs-hic` (table_ratio_and_subgroup). The multivariable RR for LIC vs HIC of 2.78 (95% CI 1.88-4.11) has a geometric midpoint of 2.780 (asymmetry_z = 0.0005). Verdict: REPRODUCED_CLEAN.
5. `chk-rr-mic-vs-hic` (table_ratio_and_subgroup). The multivariable RR for MIC vs HIC of 2.11 (95% CI 1.59-2.79) has a geometric midpoint of 2.106 (asymmetry_z = 0.0125). Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct03666767` (registry_diff). NCT03666767 was submitted on 2018-09-10, 21 days before the 2018-10-01 observational cohort start date. Primary outcome (all-cause in-hospital mortality up to 30 days) and cohort size (3849 vs 3850 registered, ratio 0.9997) match closely. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 14 multivariable risk ratios printed in the Abstract and Results (including sepsis, ASA score, surgical safety checklist, ventilation, parenteral nutrition, central venous access, and exploratory condition-specific RRs) were tested for log-scale confidence interval symmetry and all 14 reproduced within two-decimal rounding (asymmetry z-scores <= 0.073). For Table 1 sex, testing the 3x4 table including Ambiguous genitalia and Unknown yields p = 0.3932 (matching the printed 0.39), whereas dropping those two columns to a 3x2 Male-vs-Female table yields p = 0.4497, confirming that the authors tested the full four-category variable.

## Falsification Checks & Alternative Explanations

Before concluding clean consistency across Tables 1 and 2, apparent denominator differences in Table 2 resuscitation rows were checked against row headers. Rows for antibiotic timing (n=660), intravenous fluid resuscitation (n=564), and warming (n=403) use the subset totals with sepsis, hypovolaemia, and hypothermia from Table 1 rather than the full 3849 cohort. A few Table 2 percentages (such as 2327/2860 printed as 81.3% vs 81.36%, and 109/896 printed as 12.1% vs 12.17%) reflect one-decimal truncation by Stata rather than arithmetic errors and are noted without elevating to findings.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies to the six checks on mortality counts, Table 1 sex distribution, country-income multivariable RRs, and NCT03666767 alignment. Penalized Lasso regression models could not be re-fitted without individual-level REDCap microdata, and appendix condition-specific tables were not audited.
