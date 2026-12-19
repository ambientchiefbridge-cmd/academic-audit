# Audit Report: Physical activity and diet just-in-time adaptive intervention to reduce blood pressure: a randomized controlled trial.

- Work ID: `clin-pmc12260109`
- Track: `clinical-trials`
- DOI: `10.1038/s41746-025-01844-3`
- PMCID: `PMC12260109`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

The target is a randomized controlled trial of a just-in-time adaptive mobile health intervention for blood pressure (myBPmyLife), published in NPJ digital medicine in 2025. The trial randomized 602 participants (control N = 304, intervention N = 298). Two canonical sources were pinned for this run: the PMC JATS full text (`pmc_pmc12260109`) and the ClinicalTrials.gov record for NCT05154929 (`ctgov_nct05154929`). The audit uses the single printed table (Table 1, participant demographics) and the numerical results stated in the Results text. The four figures and the supplementary tables were not examined, and no values were read off a figure image.

## Audited Claims & Verbatim Quotes

The table header and its denominator rule were verified with `desk.py quote`. The header reads "Table 1 Demographics of the participants in the myBPmyLife study Control ( N = 304) Intervention ( N = 298) Total ( N = 602)". The table note states "Unless otherwise noted, the total number for each variable is represented at the top of the column." That sentence is the basis for using 304, 298 and 602 as the denominators for every variable that has no separate N row.

The Results text reports the step-count outcome as "mean difference 489, 95% CI 22 to 956". For sodium intake it reports "The estimated daily dietary sodium intake decreased by 1145 mg" in the intervention group, with a between-group mean difference of -285 (95% CI -462 to -108). For the primary outcome, "The change in SBP from baseline to 6 months was -5.2" in the intervention group, with a mean difference of 0.5 (95% CI -2.4 to 3.3, p = 0.76). These text statistics are quoted for reference. Their claims were not sealed as checks, for the reasons given in the next section.

## Deterministic Forensic Verification

Ten checks were sealed, each with verdict REPRODUCED_CLEAN. Checks 1 to 5 are count reconciliations of the Table 1 partitions: sex, race, ethnicity, community, and drug regimen. Each partition was reconciled for the control, intervention and total columns, which is 15 column-sum reconciliations, each equal to the printed N. The 48 printed percentages in those partitions were checked at one decimal, and all reproduced. Checks 6 to 10 are weighted-mean conservation checks on raw baseline means (age, SBP, DBP, daily steps and sodium intake). Each combines the two arm means and tests the printed total mean and pooled SD. All five pass.

Sibling rule: every partition and every continuous row of Table 1 was run, and no sibling failed, so there are no failures to list.

Not sealed: 52 printed percentages on single-category and multi-select rows (comorbidities, medication classes, the BP goal row and the single-category health rows) were recomputed by script and reproduced at one decimal. Those rows are not mutually exclusive partitions, so they were not counted as conservation checks. The regression-type statements in the Results text were not sealed, because no standard error or t statistic is printed and a check would test only interval containment.

Rows run: 10 sealed, 0 released. Discrepancies seen but not counted:

- Daily step identity. The printed 6-month means (7439 intervention, 7643 control) minus the Table 1 baseline means (7416 and 7821) give changes of +23 and -178, not the printed +170 and -319. The sample behind the change scores is not printed, so this may reflect a different denominator. Not counted.
- Sodium identity. Using the Table 1 baselines (3081 and 3097) minus the printed changes (1145 and 860) gives 1936 and 2237, against printed 6-month means of 1841 and 2201. Not counted for the same reason.
- Step p-value. The printed CI (22 to 956) and p = 0.040 agree with each other. An unpaired pooled-SD test using the Table 1 baseline Ns (282 and 285) gives p = 0.0285. The test and the analysis N are not named. Not counted.
- Primary SBP. The printed mean difference (0.5) sits at the edge of the midpoint band inferred by the CI (0.45, with a 0.05 rounding band on each bound). The printed effect size of 0.029 is not reproduced by 0.5 divided by the printed SD of 15 (0.033); the SD used is not stated. Not counted.

Near-threshold rows: the daily-step weighted mean recomputes to 7617.43 against the printed 7617, 0.43 from the integer and inside the 0.5 bound. The age pooled SD recomputes to 13.590 against the printed 13.6. The SBP weighted mean recomputes to 132.378 against 132.38.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the verification path. Printed counts and means in Table 1 are recomputed from the arm denominators. The text change scores can be tested for internal consistency only if the sample behind them is printed, and it is not.

Counterfactual values computed for the uncounted discrepancies:

- Daily steps: the intervention 6-month mean that would reproduce the printed +170 change from the 7416 baseline is 7586, against a printed 7439. The control value that would reproduce -319 from 7821 is 7502, against a printed 7643.
- Sodium: the intervention 6-month mean inferred by 3081 minus 1145 is 1936, against a printed 1841. The control value inferred by 3097 minus 860 is 2237, against a printed 2201.
- Step CI: an equal-n approximation using the printed CI and the printed change SDs gives about 249 participants per group, or about 498 in total, against 282 and 285 at baseline.

Rounding bounds. Printed two-decimal means carry a half-unit of 0.005, and printed integers carry 0.5. The recomputed weighted means differ from the printed totals by 0.004 (age), 0.002 (SBP), 0.003 (DBP), 0.43 (steps, integer print) and 0.08 (sodium). All are inside their bounds. The values above are derived by script from printed inputs, not read from any figure.

## Falsification Checks & Alternative Explanations

Each sealed check records the table-note sentence as its methods quote. The four discrepancies above are left out of the checks. Each one disappears under a denominator the paper does not print, or cannot be tested because the analysis sample is not stated. Plausible benign explanations for the change-score gaps include change scores computed on completers only, a repeated-measures or mixed model, or a subset with both baseline and 6-month values. The text itself reports different analysis samples: 454 for the primary outcome, 516 in the sensitivity analysis and 626 in the mixed model. The samples behind each statistic are therefore not interchangeable. The p-value differences are consistent with a covariate-adjusted or model-based test, which the paper does not name.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN is limited to the arithmetic of Table 1 and the internal consistency of its raw baseline counts and means. It does not assess randomization, outcome measurement, the trial's conclusions or the registry record. The registry record was pinned, but no registry_diff check was run in this pass. The supplementary tables, including the Supplementary Table 1 that the text cites for the primary outcome data by arm, and the figures were not examined. Per-arm analysis sample sizes for the change scores are not printed in the main text, which is why the discrepancies above were left uncounted rather than sealed.
