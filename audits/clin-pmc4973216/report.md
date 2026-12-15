# Audit Report: Effect of liraglutide 3.0 mg in individuals with obesity and moderate or severe obstructive sleep apnea: the SCALE Sleep Apnea randomized clinical trial.

- Work ID: `clin-pmc4973216`
- Track: `clinical-trials`
- DOI: `10.1038/ijo.2016.52`
- PMCID: `PMC4973216`
- Journal: International journal of obesity (published 2016-04-26 per editorial metadata)

## Target Work & Canonical Source Anchors

The canonical sources are the PMC JATS XML for PMC4973216 (source id `pmc_pmc4973216`, SHA-256 `4a2850d31490e54917f897512497af80059361e6b5fbce36e78148f0b3a2d34d`) and the ClinicalTrials.gov record NCT01557166 (source id `ctgov_nct01557166`, SHA-256 `8f03560cc696672ff935dfbe75b5bfdbd29cdb9ea82c32bbfc520bf9871b57ec`). The trial is a 32-week, double-blind, placebo-controlled randomized trial of liraglutide 3.0 mg with diet and exercise counseling, with 359 randomized participants (180 liraglutide, 179 placebo). The audit covered the baseline table (Table 1), the adverse-event table (Table 2), the odds ratios and P values quoted in the Results text, and the registry primary outcome and enrollment. The AHI treatment comparison and the model-based estimates in Supplementary Table E4 were not available and were not recomputed. No figure image was read.

## Audited Claims & Verbatim Quotes

The primary end point is stated as "The primary efficacy end point was change in AHI" (Methods, verified by `desk.py quote`). The efficacy analysis population is stated as "The efficacy analyses were performed on the data from the full analysis set, which included all randomized participants." Table 1 prints arm counts with percentages: "Female 51 (28.3) 50 (27.9) Male 129 (71.7) 129 (72.1)" and "Moderate (AHI 15-29.9 events/h) 60 (33.3) 58 (32.4) ... Severe (AHI⩾30 events/h) 120 (66.7) 121 (67.6)". Table 2 prints "Nausea 47 (26.7) 59 65.9 12 (6.7) 14 14.6". The Results text gives "OR: 19.0 (95% CI, 5.7-63.1), P <0.0001" and "odds ratio (OR) 4.4 (95% CI, 0.9-21.0), P =0.07".

## Deterministic Forensic Verification

Six checks were run. Three were contingency checks on printed counts and percentages, two were odds-ratio checks on printed intervals and P values, and one compared the registry record with the paper. All six reproduced cleanly.

Check `chk-1` (contingency, Table 1 sex) used the arm totals 180 and 179 as row totals. The printed female percentages 28.3 (51 of 180) and 27.9 (50 of 179), and the male percentages 71.7 and 72.1, all reproduce at one decimal place.

Check `chk-2` (contingency, Table 1 severity) used the same arm totals. The moderate percentages 33.3 (60 of 180) and 32.4 (58 of 179), and the severe percentages 66.7 and 67.6, all reproduce.

Check `chk-3` (contingency, Table 2 nausea) used the safety-set sizes 176 and 179. The printed nausea percentages 26.7 (47 of 176) and 6.7 (12 of 179) reproduce. The no-nausea column is derived as row total minus count, so only the printed percentages were tested.

Check `chk-4` (log-scale odds-ratio midpoint, OR 19.0 with interval 5.7 to 63.1 and P<0.0001) found the geometric midpoint at 18.97 (derived), an asymmetry z of 0.003 (derived), and an implied Wald P of about 1.6 times 10 to the minus 6 (derived). This is consistent with the printed P value.

Check `chk-5` (OR 4.4, interval 0.9 to 21.0, P=0.07) found the geometric midpoint at 4.35 (derived), an asymmetry z of 0.015 (derived), and an implied Wald P of 0.065 (derived). This is consistent with the printed P value and with an interval that includes 1.0.

Check `chk-6` (registry_diff against NCT01557166) compared the paper's primary outcome, change in AHI at week 32, with the registered primary outcome "Change From Baseline in Apnoea-hypopnoea Index (AHI)". It also compared the analysed N of 359 with the registered ACTUAL enrollment of 359. No divergence was found.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the contingency checks, a percentage would have to differ from the exact count-over-denominator value by more than the half-unit at one decimal (0.05 points) to be flagged. For the odds-ratio checks, the kernel flags an asymmetry only when the printed ratio and the printed interval are not compatible under rounding and the asymmetry z is at least 0.35. The printed values here fall well inside both tolerances (derived from the kernel settings).

Several further values were recomputed by hand and found consistent. The 83 randomized participants who did not complete the trial (359 minus 276) are 23.1 percent of 359, matching the printed "approximately 23%" (derived). The discussion percentages for hypertension (42 percent), dyslipidemia (33 percent) and prediabetes (63 percent) match the combined arm counts in Table 1 (derived 42.3, 33.4 and 63.2 percent). The female and male splits within each severity group reconcile to the sex totals of 51 and 50 female participants (derived: 27 of 60 and 24 of 120 in the liraglutide arm, 26 of 58 and 24 of 121 in the placebo arm). The implied exposure years in Table 2, computed as the event count times 100 divided by the printed rate, are about 89.6 for the liraglutide arm and about 96.0 for the placebo arm across rows (derived), so the rate column is internally consistent.

The observed AHI means of -12.2 and -6.1 give an observed difference of -6.1 (derived), matching the printed estimated treatment difference of -6.1. The estimated treatment difference was not checked against model output.

## Falsification Checks & Alternative Explanations

The percentage checks could in principle be explained by a different denominator. For Table 2, the printed rates reproduce with the safety-set sizes (176 and 179) and not with any other base the text suggests. That is discussed under the discrepancies below.

The odds-ratio checks could be affected by a different interval method. The paper states that categorical end points used logistic regression with the same covariates as the covariance model. Because the kernel tests only the log-scale midpoint and the P value against the printed interval, a method that yields asymmetric intervals would be flagged only if the asymmetry was large. None was observed.

The registry check could be affected by an outcome amendment after completion. The registry last-update date is 2017-11-01, after the 2013 completion date, and the record was checked for a primary-outcome switch. No switch was found in the current record. Historical snapshots were not supplied, so a pre-completion change could not be tested.

Discrepancies seen but not counted as findings are listed here. First, the text says "Most participants experiencing AEs reported events that were either mild (liraglutide: 69.9%, placebo: 57.5%) or moderate (liraglutide: 50.0%, placebo: 36.3%)". Those percentages reproduce with the full safety-set sizes (123 of 176, 103 of 179, 88 of 176, 65 of 179; derived). They do not reproduce with the numbers of participants who had an adverse event (about 141 and 124, derived from 80.1 and 69.3 percent). For example, 69.9 percent of 141 would require 98.6 participants (derived), which is not an integer. The base is therefore the whole safety set, while the wording points to the subset with events. This is a wording and base issue and was not counted. Second, the pulse result is reported as an observed-mean change of 1.6 versus 0.8 beats per minute (raw difference 0.8, derived) and as an estimated treatment difference of 2.1 (95% CI 0.3 to 4.0). The model-based estimate can differ from the raw difference, and the model output was not available, so this was not counted. Third, the sample-size statement of 308 was not recomputed. Fourth, several withdrawal and response percentages (5.4 versus 1.2, 31.5 versus 21.7, 46.3 versus 18.5, and 23.4 versus 1.7) have no printed denominators in the text, so they could not be reproduced and were not counted.

## Limitations & Scope of Verdict

The verdict covers the printed baseline and adverse-event tables, the odds ratios and P values quoted in the Results, and the registry primary outcome and enrollment. It does not cover the primary AHI analysis, the model-based estimates in Supplementary Table E4, the imputation sensitivity analyses, or the figures. The supplementary materials were not available. The checks were chosen from printed values, and the percentages were reproduced at the stated rounding. The verdict does not evaluate the clinical conclusions or the safety interpretation of the trial. The snapshot records the registry JSON as retrieved, and historical registry snapshots were not supplied.
