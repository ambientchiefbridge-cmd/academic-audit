# Audit Report: Chemoprevention for malaria with monthly intermittent preventive treatment with dihydroartemisinin–piperaquine in pregnant women living with HIV on daily co-trimoxazole in Kenya and Malawi: a randomised, double-blind, placebo-controlled trial

- Work ID: `clin-pmc10865779`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)02631-4`
- PMCID: `PMC10865779`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the IMPROVE-2 randomised, double-blind, placebo-controlled trial comparing daily co-trimoxazole plus monthly dihydroartemisinin–piperaquine versus daily co-trimoxazole plus monthly placebo in 904 pregnant women living with HIV in Kenya and Malawi (DOI `10.1016/s0140-6736(23)02631-4`). Canonical source anchors are the JATS XML full text (`pmc_pmc10865779`) and ClinicalTrials.gov record NCT04158713 (`ctgov_nct04158713`), hashed in `source_snapshot.json`. Note that a second ClinicalTrials.gov identifier (`NCT03009526`) appears only in the reference list and is not the registry entry for this trial.

All numbers in this report come verbatim from the XML text and Tables 1 to 3 unless labelled as derived. The precheck reference lookup returned HTTP 429, so reference-level checks were omitted, and figure images were not digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover the primary cumulative malaria infection counts and risk ratio, the primary incidence rate ratio, Table 1 baseline HIV-status stratification counts, and ClinicalTrials.gov record NCT04158713. In the Abstract and Results (`cesec90`), cumulative malaria infection occurred in `31 [7%] of 443 women vs 70 [15%] of 452 women, risk ratio 0·45, 95% CI 0·30-0·67; p=0·0001`, and overall incidence was `25·4 per 100 person-years` versus `77·3 per 100 person-years` (`IRR 0·32, 95% CI 0·22-0·47, p<0·0001`). Table 1 (`tbl1`) reports `Newly diagnosed HIV infection 75/448 (17%) 77/456 (17%)` and `Known HIV infection 373/448 (83%) 379/456 (83%)`.

## Deterministic Forensic Verification

1. `chk-primary-malaria-infection` (`contingency`). The 2x2 matrix `[[31, 412], [70, 382]]` sums to `443` and `452` (`895` modified ITT total) and reproduces `7%` (`7.00%` derived) and `15%` (`15.49%` derived). Uncorrected chi-squared p is `0.000075` (derived), matching printed `p=0.0001`. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-hiv-status` (`contingency`). Table 1 HIV stratification counts `[[75, 373], [77, 379]]` sum to `448` and `456` (`904` total) and reproduce `17%` and `83%` in both arms. Verdict: REPRODUCED_CLEAN.
3. `chk-rr-primary-malaria` (`table_ratio_and_subgroup`). Geometric midpoint of `0.30` and `0.67` is `0.448` (derived), matching printed RR `0.45`; implied Wald p is `0.000098` (derived), reproducing `p=0.0001`. Verdict: REPRODUCED_CLEAN.
4. `chk-irr-primary-malaria` (`table_ratio_and_subgroup`). Geometric midpoint of `0.22` and `0.47` is `0.322` (derived), matching printed IRR `0.32`; implied Wald p is `4.0e-9` (derived), consistent with `p<0.0001`. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct04158713` (`registry_diff`). NCT04158713 was submitted on `2019-11-07`, `4` days (derived) before study start (`2019-11-11`). Registered enrollment (`898`, ACTUAL) matches the `895` primary-analysis sample (ratio `0.9967`) and the `904` enrolled total, and the registered cumulative malaria infection endpoint matches the published primary outcome. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 13 published risk ratios and incidence rate ratios in the Abstract, Results, Figure 2, and Figure 3 pass log-scale CI midpoint symmetry (`0.28 [0.18–0.44]` midpoint `0.281`; `0.22 [0.13–0.38]` midpoint `0.222`; `0.25 [0.13–0.48]` midpoint `0.250`; `0.29 [0.08–1.03]` midpoint `0.287`; `0.37 [0.19–0.70]` midpoint `0.365`; `0.62 [0.45–0.85]` midpoint `0.618`; `0.23 [0.07–0.80]` midpoint `0.237`). Two continuous baseline variables in Table 1 (`gestational age` `22` vs `22` weeks and `height` `160` vs `160` cm) are rounded to integers, which induces artificial `p=1.0` ties under continuous Carlisle tests; across the remaining continuous variables (`weight`, `BMI`, `haemoglobin`), differences (`63` vs `62` kg, `24.4` vs `24.2` kg/m2, `10.5` vs `10.4` g/dL) yield `Fisher combined p = 0.925` (derived), consistent with randomisation.

## Falsification Checks & Alternative Explanations

One non-statistical copy observation was noted in the text without counting as a quantitative defect: both the Abstract and Methods describe daily co-trimoxazole as `one tablet of 160 mg sulfamethoxazole and 800 mg trimethoprim`, transposing the component masses of standard double-strength co-trimoxazole (800 mg sulfamethoxazole and 160 mg trimethoprim).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the five verified checks on the primary endpoint, Table 1 baseline counts, ratio confidence intervals, and NCT04158713. It does not re-estimate multivariable log-binomial or Poisson models from participant-level covariates or examine supplementary appendix tables.
