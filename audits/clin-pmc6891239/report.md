# Audit Report: Effect of remote ischaemic conditioning on clinical outcomes in patients with acute myocardial infarction (CONDI-2/ERIC-PPCI): a single-blind randomised controlled trial

- Work ID: `clin-pmc6891239`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)32039-2`
- PMCID: `PMC6891239`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2019 *Lancet* report of the CONDI-2/ERIC-PPCI international, multicentre, single-blind randomised controlled trial evaluating remote ischaemic conditioning (RIC) before primary percutaneous coronary intervention (PPCI) in patients with acute ST-elevation myocardial infarction (STEMI) (DOI `10.1016/s0140-6736(19)32039-2`, PMCID `PMC6891239`). The canonical source anchors recorded in `source_snapshot.json` with verified SHA-256 digests are the PMC JATS XML full text (`pmc_pmc6891239`) and the ClinicalTrials.gov API v2 record `NCT02342522` (`ctgov_nct02342522`).

Between Nov 6, 2013, and March 31, 2018, 5401 patients were randomly allocated across 33 centres in the UK, Denmark, Spain, and Serbia (2701 control, 2700 RIC). After post-randomisation exclusions upon hospital arrival or loss to follow-up, 5115 patients entered the intention-to-treat (ITT) analysis (2569 control, 2546 RIC). The Methods state that CONDI-2/ERIC-PPCI combined the CONDI-2 and ERIC-PPCI protocols to ensure sufficient statistical power for clinical outcomes at 12 months. No figure images or supplementary PDFs were read as primary evidence in the numerical checks below.

## Audited Claims & Verbatim Quotes

Six deterministic checks cover the trial registration alignment (`NCT02342522`), Table 1 sex distribution by arm, Table 1 continuous baseline variables (age, body-mass index, systolic blood pressure, diastolic blood pressure), Table 2 primary composite outcome counts and hazard ratio (HR), and Table 2 cardiac death and all-cause death HRs at 12 months.

Verbatim anchors verified against the JATS XML include Table 1 sex counts (`Female 576/2569 (22·4%) 611/2546 (24·0%) Male 1993/2569 (77·6%) 1935/2546 (76·0%)`), Table 1 baseline means and SDs (`Age, years 63·1 (12·2) 63·9 (12·1)`, `Body-mass index (kg/m 2 ) 27·5 (4·7) 27·5 (4·9)`, `Systolic 131 (24) 131 (24) Diastolic 77 (15) 76 (15)`), Table 2 primary endpoint (`Combined cardiac death or hospitalisation for heart failure within 12 months (primary outcome) 220 (8·6%) 239 (9·4%) 1·10 (0·91-1·32) 0·32`), Table 2 mortality rows (`Cardiac death within 12 months 69 (2·7%) 77 (3·1%) 1·13 (0·82-1·56) 0·46` and `All-cause death within 12 months 100 (3·9%) 122 (4·8%) 1·24 (0·95-1·61) 0·11`), and the Methods registration statement (`NCT02342522`).

## Deterministic Forensic Verification

All six forensic kernel checks returned clean results:

1. `chk-registry-nct02342522` (`registry_diff`): `NCT02342522` registers the primary outcome `"Rates of cardiac death and hospitalization for heart failure (HHF) at 1 year."` (time frame `"One year"`), matching the published primary endpoint of cardiac death or hospitalisation for heart failure at 12 months. Registered actual enrollment is `5413`, closely matching the 5401 randomised and 5115 ITT-analysed participants (analysed-to-registered ratio `0.945`, well within the 25% threshold). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-sex-by-arm` (`contingency`): Table 1 sex counts (`[576, 1993]` control vs `[611, 1935]` RIC) sum exactly to the arm totals `2569` and `2546` (grand total `5115`), and all four printed 1-decimal percentages (`22.4%`, `77.6%`, `24.0%`, `76.0%`) reproduce exactly. Derived two-sided Fisher exact `p` is `0.184`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across four continuous baseline variables (age, BMI, systolic blood pressure, diastolic blood pressure) with `n1=2569` and `n2=2546`, the correlation-adjusted Stouffer Z (assuming `max_corr=0.5`) is `-2.4651` (`p_two_sided_corr_adjusted = 0.0137 > 0.001`), showing no baseline distribution anomaly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-primary-km` (`contingency`): Printed 12-month primary outcome counts (`220` of `2569` control; `239` of `2546` RIC) reproduce the printed percentages (`8.6%` and `9.4%`) within 0.1 percentage points (`220/2569 = 8.564%`; `239/2546 = 9.387%`), with derived unadjusted chi-square `p = 0.303` alongside the stratified Cox `p = 0.32`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-hr-primary` (`table_ratio_and_subgroup`): For the primary endpoint HR `1.10 (95% CI 0.91–1.32, p=0.32)`, the implied log-scale geometric midpoint is `1.096` (asymmetry z `0.0384`) and implied Wald `p` is `0.3151`, consistent with the printed HR and `p = 0.32`. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t2-hr-all-cause-death` (`table_ratio_and_subgroup`): For all-cause death at 12 months (`HR 1.24, 95% CI 0.95–1.61, p=0.11`), the implied log-scale geometric midpoint is `1.237` (asymmetry z `0.0197`) and implied Wald `p` is `0.1099`, consistent with the printed HR and `p = 0.11`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every secondary HR and ratio of means in Table 2 and the Results text was also checked off-bundle with the log-midpoint kernel: all 13 reported ratios (including cardiac death HR `1.13 [0.82–1.56]`, HHF HR `1.06 [0.87–1.30]`, MACCE HR `1.09 [0.90–1.32]`, reinfarction HR `0.89 [0.58–1.38]`, stroke HR `1.11 [0.61–2.00]`, 30-day primary outcome HR `1.11 [0.91–1.36]`, ICD implantation HR `1.34 [0.82–2.18]`, repeat HHF mean ratio `1.00 [0.81–1.24]`, and troponin T AUC ratio `1.05 [0.92–1.18]`) passed `log_ratio_ci_midpoint` cleanly with implied Wald p-values matching printed p-values within 0.04.

Sensitivity to denominator and rounding: Table 1 continuous variables (`Age`, `BMI`, `SBP`, `DBP`) have unrounded means/SDs printed to 1 decimal place (Age, BMI) or integer precision (SBP, DBP). Even without correlation adjustment (`max_corr=0`), the independent Stouffer `p` is `9.7e-5` driven by exact rounding equality on BMI (`27.5` vs `27.5`) and integer SBP (`131` vs `131`), whereas Age (`63.1` vs `63.9`, `p=0.0186`) and DBP (`77` vs `76`, `p=0.0172`) differ in the opposite tail; under correlation-adjusted evaluation (`rho=0.5`), `p = 0.0137` exceeds the `0.001` anomaly threshold.

## Falsification Checks & Alternative Explanations

Precheck flagged `NCT02342522` with a 353-day lag between `startDate` (`2013-11`) and `studyFirstSubmitDate` (`2014-10-20`), plus a 180-day lag between `primaryCompletionDate` (`2019-03`) and `lastUpdatePostDate` (`2019-08-29`). Inspection of `ctgov_nct02342522` and the Methods resolves the apparent registration lag without indicating undisclosed retrospective registration: `NCT02342522` explicitly records `nctIdAliases: ["NCT01857414"]`, reflecting the earlier ClinicalTrials.gov identifier issued in May 2013 prior to the Nov 2013 trial start, before the CONDI-2 and ERIC-PPCI protocols were harmonised and consolidated under `NCT02342522` (submitted Oct 20, 2014). The post-completion update in August 2019 precedes October 2019 publication and aligns with database completion and reporting.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the six verified checks and supplementary off-bundle checks of Table 2 ratios. It does not audit individual participant data, the 48-hour troponin T multiple-imputation model (`n=2662` subset), figure pixel geometry, or appendix tables (`appendix 1` and `appendix 2`), which are outside the primary JATS XML and ClinicalTrials.gov JSON snapshot. Precheck reference retraction lookup returned HTTP 429, so bibliography-wide DOI checks were not completed.
