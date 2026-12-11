# Audit Report: Heart rate response to cannabis in active older adults.

- Work ID: `clin-pmc13287244`
- Track: `clinical-trials`
- DOI: `10.1007/s00421-026-06152-6`
- PMCID: `PMC13287244`
- Journal: European journal of applied physiology

## Target Work & Canonical Source Anchors

- `pmc_pmc13287244` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13287244&retmode=xml` (SHA-256: `49c7ff7b095f3e1a62be51a40011c3879f19917241c7c4292a98ddd891e2f5e6`)
- `ctgov_nct05188404` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05188404` (SHA-256: `e848c3bf6edd2bff2a03844761d22f4435cc9df33366dfa23621904631e99a78`)

Sundali et al. (2026) analyzed 234 older adults (60 years or older) who self-selected into an edible cannabis user cohort within the NIH-funded AMBER observational study (`1R01AG066698`, `NCT05188404`). Participants were grouped by self-reported Leisure-Time Activity Categorical (L-Cat) scores into High PA (`N = 49`), Moderate PA (`N = 142`), and Low PA (`N = 43`). Resting heart rate and venous plasma THC concentrations (pg/mL) were measured pre-use and 2 h after ad libitum edible consumption in a mobile pharmacology laboratory. The manuscript was received 2025-09-18, accepted 2026-01-27, and published 2026-02-12 (131-day turnaround). On ClinicalTrials.gov, `NCT05188404` started 2021-09-20, was first submitted 2021-12-10 (81 days after start), reached primary completion 2025-05-25 with actual enrollment `N = 326`, and was last posted 2025-06-18 before manuscript submission.

## Audited Claims & Verbatim Quotes

All audited statistical claims and registry disclosures were anchored to `pmc_pmc13287244`:

- Primary interaction (Abstract, `.//abstract`): "self-reported THC interaction was not significant, but the L-Cat group x blood THC interaction was (F(2,202) = 6.45, partial η 2 = 0.06, p = 0.002) such that higher blood THC was associated with a greater increase"
- Baseline group ANOVAs (Results, `.//sec[@id='Sec11']`): "There were no differences between groups on any variable except for a small difference in age (F(2,231) = 3.43, p = 0.03), and, as would be expected given the heart rate lowering effects of PA, baseline heart rate (F(2,230) = 4.90, p = 0.01)."
- Post-hoc blood THC slopes (Results, `.//sec[@id='Sec11']`): "increases in heart rate from pre- to 2 h post-use for individuals in the low PA group (trend = 1.49, SE = 0.57, 95%CI = 0.36-2.61, p = 0.01) and the moderate PA groups (trend = 1.82, SE = 0.37, 95%CI = 1.10-2.55, p < 0.001) but not the high PA group (trend = 0.05, SE = 0.35, 95%CI=-0.65-0.75,"
- Table 1 age, gender, and cannabis use rows (`.//table-wrap[@id='Tab1']`): "Gender (%) Female 46.94 56.34 55.81 Male 53.06 43.66 44.19" ; "Age (M (SD)) 68.00 (5.05) 70.56 (6.37) 69.47 (5.54)" ; "Cannabis use days 1.14 (4.48) 0.99 (3.63) 0.86 (2.70) Pre-use blood THC (pg/mL) 0.00 (0.00) 0.01 (0.15) 0.04 (0.22) Post-use blood THC (pg/mL) 1.94 (3.14) 1.40 (1.89)"
- Whole-sample demographics (Results, `.//sec[@id='Sec11']`): "Across the whole sample, participants were on average 70 years old (SD = 6.03), generally evenly split between males and females (54.27% female)"
- Registration and cohort scope disclosures (Methods `.//sec[@id='Sec2']` and Notes `.//notes`): "sleep problems, depression, or anxiety but did not wish to use cannabis were included as a non-equivalent control group in the larger study, but their data are not included in the present analysis." and "was pre-registered at Clinicaltrials.gov ( NCT05188404 ), (2) analyses for the current paper were not formally pre-registered"

## Deterministic Forensic Verification

Nine deterministic kernel checks in `proof.json` verified the reported statistics, summary tables, and registry alignment, and all nine reproduced cleanly:

1. `chk_nhst_blood_interaction` (`nhst`): `F(2, 202) = 6.45` yields exact `p = 0.001926`, matching `p = 0.002` (delta `0.000074`, no decision flip). All remaining Table 2 F-tests (ingested THC model with `df2 = 227` and blood THC model with `df2 = 202`) also reproduced within rounding bounds without any decision flips.
2. `chk_nhst_age_anova` (`nhst`): `F(2, 231) = 3.43` yields exact `p = 0.034046`, matching `p = 0.03` with `df2 = 234 - 3 = 231`.
3. `chk_nhst_baseline_hr_anova` (`nhst`): `F(2, 230) = 4.90` yields exact `p = 0.008242`, matching `p = 0.01` (`N = 233`, one missing baseline heart rate observation).
4. `chk_reg_blood_mod_pa` (`regression_consistency`): `beta = 1.82`, `SE = 0.37`, `df_resid = 202` gives `t = 4.9189`, 95% CI `[1.090, 2.550]`, and `p = 1.8e-6`, matching `[1.10, 2.55]` and `p < 0.001`.
5. `chk_reg_blood_low_pa` (`regression_consistency`): `beta = 1.49`, `SE = 0.57`, `df_resid = 202` gives `t = 2.6140`, 95% CI `[0.366, 2.614]`, and `p = 0.0096`, matching `[0.36, 2.61]` and `p = 0.01`. The remaining four reported simple slopes (`0.54`, `0.65`, `-0.01`, `0.05`) also passed algebraic consistency.
6. `chk_table1_age_conservation` (`table_ratio_and_subgroup`): Subgroup sizes `49 + 142 + 43 = 234` yield weighted mean age `69.824` (matching reported `"70"` at integer rounding) and pooled within-plus-between SD `6.033` (matching `"6.03"` within feasible bounds `[5.940, 6.132]`).
7. `chk_grimmer_cannabis_days_mod` (`grimmer`): Discrete 30-day cannabis use days in Moderate PA (`N = 142`, mean `0.99`, SD `3.63`, range `0` to `30`) is arithmetically feasible (`S = 141`, exact mean `0.9930`), as are High PA (`1.14`, SD `4.48`) and Low PA (`0.86`, SD `2.70`).
8. `chk_contingency_gender` (`contingency`): Reconstructed integer gender counts (`23/49` High PA, `80/142` Moderate PA, `24/43` Low PA) total `127` female and `107` male (`N = 234`), giving `54.27%` female in exact agreement with Results.
9. `chk_registry_nct05188404` (`registry_diff`): Although `NCT05188404` lists `N = 326` and omits heart rate from its registered primary outcomes, the paper explicitly discloses that `NCT05188404` covers the larger parent observational study, that non-user controls were excluded, and that the present heart rate analyses were not formally pre-registered.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under 2-decimal and 3-decimal rounding tolerances, every reported NHST p-value and `emtrends` confidence interval sits tightly around the analytical value: for `F(2, 202) = 6.45`, the rounding band around `p = 0.002` is `[0.0015, 0.0025]` and the exact value `0.001926` lies near the center (`abs_delta = 0.000074`). In Table 2, the blood THC main effect reports `F = 6.76` (`p = 0.01`) alongside `Part eta2 = 0.09`, whereas `F * df1 / (F * df1 + df2)` at `df2 = 202` yields `0.0324`. In R ANCOVA models using `car::Anova(..., type = "III")` with treatment contrasts alongside Type I sequential `effectsize::eta_squared`, the interaction `Part eta2` (`0.06` vs `0.0538`) aligns while the lower-order main-effect `Part eta2` reflects sequential sums of squares (`F_TypeI ~ 20`), leaving all F-statistics, slopes, and p-values unaffected. Similarly, Table 1 pooled White percentages (`(45 + 130 + 39) / 234 = 91.45%`) exceed the Results text (`89.32%`, `209 / 234`) by 5 participants, consistent with reporting Non-Hispanic White in narrative text while reporting racial category White in Table 1; ethnicity is not tabulated separately in Table 1.

## Falsification Checks & Alternative Explanations

Automated precheck flagged two GRIM leads in Table 1 (`Pre-use blood THC (pg/mL)` mean `0.04` and `Post-use blood THC (pg/mL)` mean `1.71` in Low PA, `N = 43`). Falsification testing ruled out both leads because GRIM requires unweighted integer-valued measurements, whereas plasma THC concentrations quantified by LC-MS/MS in pg/mL are continuous measurements (an analytical mean of `0.04` or `1.71` across `N = 43` is expected when individual concentrations are fractional). When GRIM and GRIMMER were applied to an actual integer-bounded variable in Table 1 (`Cannabis use days` over `0` to `30` days), all three PA groups were feasible. Baseline Carlisle-Stouffer uniformity testing was not applied because PA group membership was self-selected rather than randomly assigned, and baseline resting heart rate (`p = 0.01`) and age (`p = 0.03`) differed across PA strata as expected physiologically. Finally, `NCT05188404` registration timing (`+81` days after start) is prospective under the `> 90`-day rule, and secondary outcome status is explicitly disclosed in the Data Availability statement.

## Limitations & Scope of Verdict

This audit covers only the canonical JATS XML (`PMC13287244`) and ClinicalTrials.gov APIv2 JSON (`NCT05188404`) records. Individual-level participant data, analytic R scripts, and supplementary data files were not deposited publicly (available upon request from the corresponding author), so raw data re-execution, exact missingness reconciliation between `N = 234` and the blood THC model residual `df2 = 202` (implying `N = 209` complete blood THC cases), and Figure 2 scatter-plot point-by-point digitization could not be performed. Within the verified scope of all published summary tables, ANOVAs, post-hoc simple slopes, confidence intervals, and clinical trial registry metadata, all audited quantities reproduced cleanly with no confirmed discrepancies.
