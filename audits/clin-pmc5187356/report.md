# Audit Report: Two-Year Outcomes of Vagal Nerve Blocking (vBloc) for the Treatment of Obesity in the ReCharge Trial.

- Work ID: `clin-pmc5187356`
- Track: `clinical-trials`
- DOI: `10.1007/s11695-016-2325-7`
- PMCID: `PMC5187356`
- Journal: Obesity surgery

## Target Work & Canonical Source Anchors

This audit covers the 24-month follow-up report of the vBloc arm of the ReCharge Trial, a double-blind randomized trial with a 12-month sham-controlled phase and open-label follow-up. The canonical sources pinned for this bundle are the PMC JATS full text and the ClinicalTrials.gov record for NCT01327976, with SHA-256 digests recorded in `source_snapshot.json`:

- `pmc_pmc5187356` (`jats_xml`), SHA-256 `eed55e804560b7ea8a6e82c15a90c3f6254edace4f7b9c3a969c91d33afe191e`.
- `ctgov_nct01327976` (`clinicaltrials_json`), SHA-256 `7264aec206ba83770a799e10c275f8c666b8d58eae3ac08b75810f589eddcea0`.

The printed design counts are internally consistent. The Results text states that 162 participants were randomized to the vBloc group and that 123 (76 %) remained in the trial at 24 months. The registry enrollment count is 239, and the report states that 77 were randomized to the sham arm, so 162 + 77 = 239 matches the registry count. The 24-month presenting group is n = 103, and 20 further participants remained in the study without presenting for the visit (123 - 103 = 20). The disposition counts (23 subject decisions, 9 adverse-event withdrawals, 2 lost to follow-up, 5 intra-operative exclusions) sum to 39, and 162 - 39 = 123, which matches the printed count still in the trial.

The registry record lists three primary outcomes, all at 12 months: a serious adverse event rate, a percentage excess weight loss by the BMI method, and a responder-rate endpoint. The report states that "The primary efficacy and safety outcomes were assessed at 12 months" and presents its own objectives as 24-month outcomes. The 24-month focus is disclosed in the text and was not treated as a registry divergence.

## Audited Claims & Verbatim Quotes

The audit targeted the printed percentages and counts in the tables, because the report prints no test statistics or p-values for its within-arm changes. The Methods state that the analysis used paired t tests for continuous changes and that "No statistical hypothesis tests were used for categorical parameters." The categorical tables are the portion checked with the contingency kernel; the subgroup means and standard deviations were tested separately, as described in the verification section.

The printed threshold table reports, for the 24-month column, "60 (58 %)" for the at-least-5 % total body weight loss threshold, with the table note stating complete-case analysis. The metabolic syndrome table reports "Normal at follow-up 64 (86 %)" and "Developed metabolic syndrome 10 (14 %)" for participants normal at baseline at 12 months, and "Improved to normal at follow-up 28 (50 %)" for participants with metabolic syndrome at baseline. The pre-diabetes table reports "Normal at follow-up 48 (87 %)" and "29 (78 %)" at the two time points. The adverse-event table reports "Pain, neuroregulator site 61 (38)" with a printed denominator that the paper does not state. The Methods sentence used as the methods anchor is: "All analyses are reported as complete case analyses without imputation or adjustment for multiple comparisons."

Five checks were run against these printed values. Each check uses the count and the printed percentage as shown in the table, and the denominator is the one the table row or column header implies. For the adverse-event table, the denominator is not printed; the check used 162, the randomized vBloc count, and the result is reported with that assumption stated.

## Deterministic Forensic Verification

Each check was run with the `contingency` kernel in `tools/forensics/stat_consistency.py`. The kernel tests row totals and whether each printed percentage equals its count over its denominator after rounding to the printed decimal place. It returned `REPRODUCED_CLEAN` with no anomalies for all five checks.

- chk-1 (Table 4, 12 months, normal at baseline, n = 74): 64/74 = 86.49 %, printed 86 %; 10/74 = 13.51 %, printed 14 %. Both values are derived by me from printed counts.
- chk-2 (Table 4, 12 months, metabolic syndrome at baseline, n = 56): 28/56 = 50.00 %, printed 50 % for both rows.
- chk-3 (Table 5, 24 months, normal at baseline, n = 37): 29/37 = 78.38 %, printed 78 %; 8/37 = 21.62 %, printed 22 %.
- chk-4 (Table 1, 24 months, n = 103): 60/103 = 58.25 %, 46/103 = 44.66 %, 35/103 = 33.98 %, 28/103 = 27.18 %, and 22/103 = 21.36 %. The printed values 58, 45, 34, 27, and 21 match these after rounding to whole percentages.
- chk-5 (Table 7, denominator 162 assumed): 61/162 = 37.65 %, 42/162 = 25.93 %, 13/162 = 8.02 %, 15/162 = 9.26 %, 14/162 = 8.64 %, and 6/162 = 3.70 %. The printed values 38, 26, 8, 9, 9, and 4 match.

The rounding bounds for each printed percentage are the half-unit intervals of the printed value, for example 85.5 to 86.5 for a printed 86. Every derived value lies inside its interval. The closest case is 64/74 = 86.49, which lies 0.01 percentage point below the upper bound of its interval. That margin is small but inside the bound, so the check reports it as consistent.

Three further arithmetic relations were derived and found consistent. First, the threshold counts decrease monotonically across the five thresholds in each column. Second, the sub-counts in Tables 4 and 5 sum to their stated subgroup totals (in Table 4 at 12 months, 74 + 56 = 130; in Table 5 at 24 months, 37 + 34 = 71). Third, the mean excess weight loss of 21 % (95 % CI 16 to 26) is compatible with the mean total weight loss of 8 % when the BMI 41 kg/m2 baseline and the BMI 25 kg/m2 reference used in the text are applied: 0.08 / (1 - 25/41) = 0.205, and the rounding interval of the printed 8 % (7.5 to 8.5) maps to an EWL interval of 19.2 % to 21.8 %, which overlaps the interval 20.5 % to 21.5 % implied by the printed 21 %. This relation uses the mean baseline BMI and is an approximation, so it is reported as consistent and not as a counted check.

The subgroup mean and standard deviation pairs in Tables 2 and 3 were tested for feasibility with a separate script that bounds each printed mean and standard deviation to its rounding interval. For the waist circumference row the feasibility test passes at some rounding corners, so it was not counted. For the HbA1c row the outcome depends on the lower bound assumed for the complement subgroup (see the discrepancy list below), so it was not counted either.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram is the arithmetic path from a printed count and denominator to a printed percentage. The counterfactual being tested is whether any different count in the same row would have reproduced the printed percentage. For chk-1 the printed 86 % is reproduced by 64 of 74 and by no other integer count in the range from 60 to 68 when the denominator is held at 74. A count of 63 would give 85.14 % and a count of 65 would give 87.84 %, both outside the printed rounding interval. The printed value therefore constrains the count to a single integer for each row, and the printed counts are the ones that reproduce the printed percentages.

For the adverse-event table the denominator is not printed, so its sensitivity was scanned. Over the integers 150 to 170, all six printed percentages in chk-5 reproduce together only for denominators 159, 160, 161, and 162. Denominator 162, the randomized vBloc count, is the one value in that window that the paper also prints. The pain, neuroregulator-site row alone (61 printed as 38 %) reproduces for denominators 159 to 162 within the scanned range, and the emesis row (6 printed as 4 %) reproduces for every denominator in the range, so the rows narrow the window without fixing it. The check uses 162 and reports the result with that qualification.

No counterfactual value was needed for the verdict. The mechanism diagram shows the same chain for all five checks.

## Falsification Checks & Alternative Explanations

The `contingency` verdict `REPRODUCED_CLEAN` requires a methods quote. The methods quote is the complete-case sentence quoted above, which states that no imputation and no multiple-comparison adjustment were applied. The printed percentages are consistent with complete-case denominators: the denominators used in the checks (74, 56, 37, 103, and 162) are the printed subgroup sizes or the randomized count, and none of them is larger than the printed presenting or randomized group.

An alternative explanation for a rounding mismatch would be a different denominator such as the presenting count instead of the randomized count. The adverse-event table is the one place where the denominator is not printed. Denominators 159, 160, and 161 reproduce the same printed values as 162, so the printed values do not single out 162; it is used because it is the printed randomized count. The adverse-event check is therefore reported with its assumption stated, and no adverse-event percentage is treated as independently confirmed.

Another alternative is that the printed percentages were computed from unrounded counts, which would not be visible in a table of integer counts. The check does not depend on that possibility: every printed percentage in the checked rows reproduces from integer counts at the stated denominators.

## Limitations & Scope of Verdict

The verdict covers five contingency-style checks on the printed categorical tables. It does not verify the paired t tests, the 95 % confidence intervals in Tables 2, 3, and 6, the excess-weight-loss estimates beyond the approximation above, or any p-value, because the paper prints no test statistics or p-values for within-arm changes. No individual participant data were available, so none of the means or standard deviations could be checked against raw data.

The registry comparison was not run as a check. The registered primary outcomes are 12-month outcomes and this report presents 24-month outcomes; the report says so in its Methods, so the difference is disclosed and was not counted as a divergence. The adverse-event table denominator is not printed; 162 was used, and denominators 159 to 161 also reproduce the printed values. The paper's Table 7 contains a printed truncation ("Dysphagia 14 (9") that was not counted.

The verdict is limited to arithmetic consistency of printed values. It makes no statement about the efficacy, safety, or clinical significance of the device, and it does not assess the sponsor relationship described in the conflict-of-interest statement.

## Discrepancies Noted But Not Counted

- Table 7 prints "Dysphagia 14 (9" with the closing parenthesis missing. This is a printed-truncation pattern and was not counted.
- The HbA1c row of Table 3 gives an overall mean of 5.7 with SD 0.6 (n = 149) and an abnormal subgroup (HbA1c at or above 5.7) of mean 5.9 with SD 0.2 (n = 53). The complement of 96 participants therefore has an implied mean near 5.59. I computed the feasibility of a complement SD consistent with values below 5.7 on a 0.1 resolution, bounded below by a physiological floor. At a ceiling of 5.6 the required complement sum of squares exceeds the maximum possible at every rounding corner when the floor is 2.5 % or higher, with a best slack of -0.99; at a floor of 1.0 % the combination is feasible. The result therefore depends on the assumed floor, no subgroup-bounded check exists in the kernel set, and it was not counted.
- The Results text reports 103 participants presenting at 24 months, while the SBP and DBP rows of Table 2 report n = 102 at 24 months. A one-participant difference is disclosed as missing data and was not counted.
- The Results text states a 94 % mild-or-moderate share of adverse events and an 83 % resolved share. Neither can be recomputed because the event denominators are not printed.
