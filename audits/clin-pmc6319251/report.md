# Audit Report: Withdrawal of pharmacological treatment for heart failure in patients with recovered dilated cardiomyopathy (TRED-HF): an open-label, pilot, randomised trial

- Work ID: `clin-pmc6319251`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32484-x`
- PMCID: `PMC6319251`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the TRED-HF pilot randomised trial published in The Lancet in January 2019 (DOI `10.1016/s0140-6736(18)32484-x`, PMCID `PMC6319251`), which evaluated phased withdrawal of heart failure medications in 51 participants with recovered dilated cardiomyopathy. The canonical anchors stored in `source_snapshot.json` are the PMC JATS XML full text (`pmc_pmc6319251`) and the ClinicalTrials.gov registry record `NCT02859311` (`ctgov_nct02859311`). In the initial 6-month randomised phase, 25 participants were allocated to treatment withdrawal and 26 to continued treatment; 25 of 26 controls subsequently entered a 6-month single-arm crossover withdrawal phase. A maximum of 49 participants completed 6-month follow-up after starting withdrawal across both phases (20 meeting the primary relapse endpoint and 29 not meeting it).

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to exact spans in the JATS XML:

1. Table 4 SAQ row (`.//table-wrap[@id='tbl4']`): `"SAQ, 0–100490·1 (−0·1 to 0·3)0·3782201·5 (−2·9 to 5·9)0·5110290·77 (−1·9 to 3·4)0·5754"`.
2. Table 4 Heart rate row (`.//table-wrap[@id='tbl4']`): `"Heart rate, bpm4913·2 (9·3 to 17·1)<0·00012016·4 (9·1 to 23·6)0·00032911·7 (7·9 to 15·6)<0·0001"`.
3. Table 4 Exercise time row (`.//table-wrap[@id='tbl4']`): `"Exercise time (s)41†−0·6 (−14·9 to 13·8)0·937617†−19·7 (−40·9 to 1·5)0·087324†12·0 (−4·4 to 28·3)0·1646"`.
4. Table 1 baseline sex row (`.//table-wrap[@id='tbl1']`): `"Men16 (64%)18 (69%)"`.
5. Table 2 univariable Cox regression for sex (`.//table-wrap[@id='tbl2']`): `"Men33110·64 (0·26 to 1·53)"`.
6. Trial registration statement (`.//sec[@id='cesec20']`): `"The trial is registered on ClinicalTrials.gov, number NCT02859311"`.

## Deterministic Forensic Verification

Three Table 4 subgroup weighted-mean conservation checks failed deterministic verification, while the three control checks passed:

1. `chk-t4-saq-weighted-mean` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`): The two subgroup sample sizes sum exactly to the printed overall count (`20 + 29 = 49`). Under the paired t-test comparison stated in the Statistical analysis section, the sample-weighted mean of the two subgroups is `(20 * 1.5 + 29 * 0.77) / 49 = 1.068`, whereas the Overall column prints `0.1` (`95% CI -0.1 to 0.3`), a discrepancy of `0.968` against a maximum rounding gap of `0.1`. Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-t4-hr-weighted-mean` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`): Subgroup counts sum to `49` (`20 + 29`). The weighted mean of `16.4` (`n=20`) and `11.7` (`n=29`) is `13.618` bpm, compared with the printed Overall value of `13.2` bpm (discrepancy `0.418` bpm, exceeding the `0.1` rounding ceiling). Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
3. `chk-t4-extime-weighted-mean` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`): Subgroup counts sum to `41` (`17 + 24`, with 8 missing CPET per footnote). The weighted mean of `-19.7` s (`n=17`) and `12.0` s (`n=24`) is `-1.144` s, compared with the printed Overall value of `-0.6` s (discrepancy `0.544` s, exceeding the `0.1` rounding ceiling). Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
4. `chk-t1-sex-by-arm` (`contingency`): Withdrawal (`16/25 = 64%`) and continued treatment (`18/26 = 69%`) baseline male counts sum to `51` participants with exact percentage rounding. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-hr-men` (`table_ratio_and_subgroup`): The printed hazard ratio `0.64 (0.26 to 1.53)` matches the geometric midpoint `0.631` within rounding bounds (`z = 0.033`). Verdict: `REPRODUCED_CLEAN`.
6. `chk-registry-nct02859311` (`registry_diff`): `NCT02859311` was submitted on `2016-04-14`, 7 days before the paper's `2016-04-21` enrollment start, lists `50` estimated enrollment against `51` enrolled (`50` completing the randomised phase), and matches the 6-month heart failure relapse endpoint. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 4, six of the eleven rows (LVEF, LVEDVi, LAVi, systolic blood pressure, diastolic blood pressure, and VO2 max) satisfy exact weighted-mean conservation within 0.1 units, confirming that the Overall column represents the sample-weighted average of the `Primary endpoint met` and `Primary endpoint not met` strata. For SAQ, the Overall change (`0.1`, 95% CI `-0.1 to 0.3`) has an implied standard error of `0.10` (SD ~ `0.71`), matching the scale used in Table 3 (`2.3 [0.7]` and `2.1 [0.7]`), whereas the two Table 4 subgroup estimates (`1.5 [-2.9 to 5.9]` and `0.77 [-1.9 to 3.4]`) have implied standard errors of `2.24` and `1.35` (SDs ~ `10.0` and `7.3`), matching the `0-185` raw score scale reported in Table 1 (`median 11` and `10`). Thus, the SAQ row appears to combine two different scoring scales across its Overall and subgroup columns. For heart rate and exercise time, smaller offsets (`0.42` bpm and `0.54` s) cannot be explained by rounding of one-decimal printed means.

## Falsification Checks & Alternative Explanations

We checked Table 4 footnotes and the Statistical analysis section (`cesec70`) for any covariate adjustment or differential missingness across columns that could cause the Overall mean to diverge from the subgroup weighted average. The Methods specify paired t-tests rather than regression-adjusted estimates, and Table 4 prints identical sample sizes (`20 + 29 = 49` for SAQ and heart rate; `17 + 24 = 41` for exercise time) across the Overall and subgroup columns. We also noted an additional numerical inconsistency in Table 4 not counted as a separate kernel check: for diastolic blood pressure among patients meeting the primary endpoint (`n=20`), the printed estimate `6.4 (95% CI 1.7 to 11.0)` implies `t ~ 2.88` (`df = 19`, two-sided `p = 0.0096`), whereas Table 4 prints `p < 0.0001`.

## Limitations & Scope of Verdict

This audit does not re-execute individual-participant time-to-event models or echocardiographic and CMR core-lab readings. Importantly, the cached PMC JATS XML (`PMC6319251_fullText.xml`) contains a formatting conversion artifact in Table 3's 6-month rows where every standard deviation in parentheses duplicates the cell mean (for example, `59 (59)` and `51 (51)` instead of `59 (5)` and `51 (5)` in the published journal and PMC HTML versions); that JATS export artifact is explicitly excluded from our findings. The confirmed Table 4 discrepancies affect secondary non-randomised symptom and physiological comparisons and do not alter the trial's headline primary outcome or clinical conclusions.
