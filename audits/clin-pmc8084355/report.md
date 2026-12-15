# Audit Report: Tocilizumab in patients admitted to hospital with COVID-19 (RECOVERY): a randomised, controlled, open-label, platform trial

- Work ID: `clin-pmc8084355`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00676-0`
- PMCID: `PMC8084355`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the RECOVERY platform trial evaluation of tocilizumab versus usual care published in The Lancet (DOI `10.1016/s0140-6736(21)00676-0`, cited 2,225 times). The canonical anchors recorded in `source_snapshot.json` are the Europe PMC JATS XML (`pmc_pmc8084355`) and the ClinicalTrials.gov registry record `NCT04381936` (`ctgov_nct04381936`), alongside the paper's `ISRCTN50189673` registration. (Note: `NCT04315298` appears in the Discussion solely as an external reference to an unpublished sarilumab trial and is not RECOVERY's registration.)

Values in this report are printed unless labelled as derived. Between April 23, 2020, and Jan 24, 2021, 4,116 of 21,550 RECOVERY patients at 131 participating UK sites met eligibility criteria for the second randomisation to tocilizumab (n=2,022) or usual care (n=2,094; derived total `2,022 + 2,094 = 4,116`).

## Audited Claims & Verbatim Quotes

We audited the primary 28-day mortality outcome, secondary risk-ratio outcomes, baseline Table 1 distribution and margins, and `NCT04381936` alignment. In Table 2, the primary row states `"Primary outcome 28-day mortality 621 (31%) 729 (35%) 0·85 (0·76–0·94) 0·0028"`. Secondary rows state `"Receipt of invasive mechanical ventilation or death * 619/1754 (35%) 754/1800 (42%) 0·84 (0·77–0·92) <0·0001"` and `"Use of haemodialysis or haemofiltration § 120/1994 (6%) 172/2065 (8%) 0·72 (0·58–0·90) 0·0046"`. Table 1 baseline characteristics report `"Age, years 63·3 (13·7) 63·9 (13·6)"` and `"Sex Male 1337 (66%) 1437 (69%) Female * 685 (34%) 657 (31%)"`. Statistical analysis states `"registered with ISRCTN (50189673) and ClinicalTrials.gov ( NCT04381936 )."`

## Deterministic Forensic Verification

Eight deterministic checks were executed:

1. `chk-t2-mortality-28d` (contingency): `621/2022` (`30.71%` derived -> `31%`) vs `729/2094` (`34.81%` derived -> `35%`) sum to `4,116` subjects. Because `p=0.0028` is a log-rank test p-value rather than a 2x2 chi-squared test, p-value consistency was tested via the rate ratio check below. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-mortality-rr-ci` (table_ratio_and_subgroup): Rate ratio `0.85 (95% CI 0.76–0.94)` has a derived log-scale midpoint of `0.845` (asymmetry `z = 0.1056`) and an implied Wald `p = 0.00273`, matching the printed `p = 0.0028`. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-imv-or-death` (contingency): Among `3,554` patients not receiving invasive mechanical ventilation at randomisation (`4,116 - 562 = 3,554`), counts `619/1754` (`35.29%` -> `35%`) vs `754/1800` (`41.89%` -> `42%`) yield derived crude `RR = 0.842` and uncorrected chi-squared `p = 5.37e-5` (`<0.0001`). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-imv-or-death-rr-ci` (table_ratio_and_subgroup): Risk ratio `0.84 (95% CI 0.77–0.92)` has derived log-scale midpoint `0.842` and implied Wald `p = 0.000123`, matching `<0.0001`. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-haemodialysis` (contingency): `120/1994` (`6.02%` -> `6%`) vs `172/2065` (`8.33%` -> `8%`) yield derived crude `RR = 0.723` and exact two-sided p-values (`0.00439` chi2, `0.00512` Fisher) consistent with printed `0.0046`. Verdict: REPRODUCED_CLEAN.
6. `chk-t1-carlisle` (baseline_carlisle): Across eight baseline variables (Age, Sex, Respiratory support, Diabetes, Heart disease, Chronic lung disease, Severe kidney impairment, Systemic corticosteroids), correlation-adjusted Stouffer `z = 0.2971` (`p = 0.7664`) and Fisher combined `p = 0.2085` confirm consistency with simple unstratified randomisation. Verdict: REPRODUCED_CLEAN.
7. `chk-t1-sex-margins` (contingency): Table 1 sex counts (`1337+685 = 2022`, `1437+657 = 2094`) reproduce all four zero-decimal percentages. Verdict: REPRODUCED_CLEAN.
8. `chk-reg-nct04381936` (registry_diff): `NCT04381936` lists 28-day all-cause mortality as primary outcome, was submitted `2020-05-07` (`49` days after the `2020-03-19` platform start, below the 90-day threshold and prospectively registered on `ISRCTN50189673`), and its `70,000` platform enrollment vs `4,116` tocilizumab second-randomisation participants is explicitly disclosed. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the eight core bundle checks, all 42 printed Table 1 percentages, all 10 Table 2 ratio confidence intervals (plus the two pooled meta-analysis ratios `0.89 [0.72–1.11]` and `0.86 [0.78–0.94]`, the adjusted six-covariate model ratio `0.88 [0.79–0.98]`, and the heterogeneity test `chi2_1 = 0.2, p = 0.7` -> derived `p = 0.6547`), and all seven non-time-to-event 2x2 risk-ratio contingency tables reproduced cleanly offline.

## Falsification Checks & Alternative Explanations

We verified why a naive 2x2 chi-squared test on `621/2022` vs `729/2094` produces `p = 0.0051` rather than the printed `0.0028`: the Methods specify that 28-day mortality was analysed using the time-to-event log-rank observed-minus-expected statistic and variance, which yields `RR = 0.85 (0.76–0.94)` whose Wald `p` is `0.00273`. Similarly, `NCT04381936` later expanded to include influenza co-primary outcomes alongside COVID-19; the paper's 28-day all-cause mortality endpoint matches the primary COVID-19 outcome verbatim.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers Table 1 baseline conservation, Table 2 contingency counts, percentages, and ratio CI symmetry, and `NCT04381936` alignment. Time-to-event log-rank statistics (28-day mortality, hospital discharge, cessation of IMV) and individual-level subgroup interaction tests require participant-level survival times not present in the JATS XML.
