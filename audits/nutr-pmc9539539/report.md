# Audit Report: Real-world effectiveness of molnupiravir and nirmatrelvir plus ritonavir against mortality, hospitalisation, and in-hospital outcomes among community-dwelling, ambulatory patients with confirmed SARS-CoV-2 infection during the omicron wave in Hong Kong: an observational study

- Work ID: `nutr-pmc9539539`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01586-0`
- PMCID: `PMC9539539`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2022 *Lancet* retrospective observational cohort study (with a nested case-control sensitivity analysis) evaluating outpatient molnupiravir (`n = 4983` matched to `49 234` controls) and nirmatrelvir plus ritonavir (`n = 5542` matched to `54 672` controls) among `1 074 856` non-hospitalised adults with confirmed SARS-CoV-2 infection in Hong Kong between Feb 26 and June 26, 2022 (DOI `10.1016/s0140-6736(22)01586-0`, PMCID `PMC9539539`). The canonical source anchor recorded in `source_snapshot.json` with a verified SHA-256 digest is the PMC JATS XML full text (`pmc_pmc9539539`).

The study followed STROBE guidelines under ethics approval `UW 20-493` from the University of Hong Kong and Hospital Authority Hong Kong West Cluster. No figure images or external appendix tables were read in the deterministic checks below.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover Table 1 sex counts and percentages in both 1:10 propensity-score-matched cohorts (`N = 54 217` and `N = 60 214`), Table 2 molnupiravir Cox hazard ratios (HRs) for all-cause mortality and in-hospital disease progression, and Table 3 nirmatrelvir plus ritonavir Cox HRs for all-cause mortality and COVID-19 hospitalisation.

Verbatim quotes verified against `pmc_pmc9539539` include Table 1 sex counts (`Sex Male 2367 (47·5%) 23 535 (47·8%) 0·01 2566 (46·3%) 25 490 (46·6%) 0·01 Female 2616 (52·5%) 25 699 (52·2%) .. 2976 (53·7%) 29 182 (53·4%)`), Table 2 molnupiravir HRs (`All-cause mortality ... 0·76 (0·61-0·95) 0·013` and `In-hospital disease progression ... 0·57 (0·43-0·76) 0·0001`), and Table 3 nirmatrelvir plus ritonavir HRs (`All-cause mortality ... 0·34 (0·22-0·52) <0·0001` and `Hospitalisation ... 0·76 (0·67-0·86) <0·0001`).

## Deterministic Forensic Verification

All six forensic kernel checks reproduced cleanly:

1. `chk-t1-molnupiravir-sex` (`contingency`): Table 1 molnupiravir sex counts (`[2367, 2616]` vs `[23535, 25699]`) sum exactly to `4983` and `49 234` (`54 217` total), and all four 1-decimal percentages (`47.5%`, `52.5%`, `47.8%`, `52.2%`) reproduce exactly (`2367/4983 = 47.50%`, `23535/49234 = 47.80%`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-nirmatrelvir-sex` (`contingency`): Table 1 nirmatrelvir plus ritonavir sex counts (`[2566, 2976]` vs `[25490, 29182]`) sum exactly to `5542` and `54 672` (`60 214` total), and all four 1-decimal percentages (`46.3%`, `53.7%`, `46.6%`, `53.4%`) reproduce exactly (`2566/5542 = 46.30%`, `25490/54672 = 46.62%`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-mol-mortality-hr` (`table_ratio_and_subgroup`): Molnupiravir all-cause mortality HR `0.76 (95% CI 0.61–0.95, p=0.013)` gives log-scale geometric midpoint `0.761` (asymmetry z `0.0139`) and implied Wald `p = 0.0152`, matching the printed HR and `p = 0.013`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-mol-progression-hr` (`table_ratio_and_subgroup`): Molnupiravir in-hospital disease progression HR `0.57 (95% CI 0.43–0.76, p=0.0001)` gives log-scale geometric midpoint `0.572` (asymmetry z `0.0209`) and implied Wald `p = 0.00011`, matching the printed HR and `p = 0.0001`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-nirm-mortality-hr` (`table_ratio_and_subgroup`): Nirmatrelvir plus ritonavir all-cause mortality HR `0.34 (95% CI 0.22–0.52, p<0.0001)` gives log-scale geometric midpoint `0.338` (asymmetry z `0.0249`) and implied Wald `p = 8.8e-7`, consistent with `<0.0001`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t3-nirm-hosp-hr` (`table_ratio_and_subgroup`): Nirmatrelvir plus ritonavir hospitalisation HR `0.76 (95% CI 0.67–0.86, p<0.0001)` gives log-scale geometric midpoint `0.759` (asymmetry z `0.0168`) and implied Wald `p = 1.6e-5`, consistent with `<0.0001`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Off-bundle verification across all 12 HRs and p-values in Tables 2 and 3 (including molnupiravir hospitalisation `0.98 [0.89–1.06], p=0.58`, in-hospital death `0.53 [0.38–0.75], p=0.0002`, IMV `0.40 [0.19–0.84], p=0.016`, ICU `0.74 [0.45–1.21], p=0.24`, and nirmatrelvir plus ritonavir progression `0.57 [0.38–0.87], p=0.0083`, in-hospital death `0.25 [0.12–0.50], p=0.0001`, IMV `0.62 [0.23–1.72], p=0.36`, ICU `1.58 [0.95–2.63], p=0.078`) confirmed 100% log-scale symmetry and Wald p-value consistency.

## Falsification Checks & Alternative Explanations

Precheck extracted three ClinicalTrials.gov identifiers from the JATS XML (`NCT04746183`, `NCT05011513`, `NCT05195060`) and flagged `NCT04746183` for a 102-day submission lag. Inspection of the full text resolves this completely: `nutr-pmc9539539` is an observational retrospective EHR cohort study (`UW 20-493`), not a clinical trial, and those three identifiers appear solely in a single Discussion sentence citing unrelated ongoing external studies (`"Several clinical trials (eg, RECOVERY, PANORAMIC, NCT04746183 , and NCT05011513 ) and an observational study ( NCT05195060 ) of the two oral antivirals are ongoing"`). Accordingly, `registry_diff` does not apply and is not run.

Discrepancies seen in prose and Table 1 but not counted as substantive findings: (a) the Abstract sentence `"Compared with nirmatrelvir plus ritonavir users, those on molnupiravir were older (4758 [85·9%] vs 4418 [88.7%] aged >60 years) and less likely to have been fully vaccinated (1850 [33·4%] vs 800 [16·1%])"` reverses the parenthetical order of counts relative to Table 1 (`4418 [88.7%]` and `800 [16.1%]` are the molnupiravir counts, whereas `4758 [85.9%]` and `1850 [33.4%]` are the nirmatrelvir plus ritonavir counts); and (b) two Table 1 percentages differ by 0.1 percentage point from exact division (`784/5542 = 14.147%` printed as `14.2%`, and `4178/4983 = 83.845%` printed as `83.9%`, yielding column percentage sums of `100.1%`).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the six verified checks and off-bundle checks of all 12 Table 2 and Table 3 HRs. It does not verify individual-level Hospital Authority electronic health records, propensity-score matching balance diagnostics beyond Table 1, or the supplementary appendix tables. Precheck reference retraction lookup returned HTTP 429, so bibliography-wide DOI checks were not completed.
