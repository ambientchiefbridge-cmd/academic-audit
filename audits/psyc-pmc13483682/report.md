# Audit Report: The IDEA3 pilot trial: feasibility, acceptability, and preliminary efficacy of an online adaptation of an evidence-based intervention for campus sexual assault prevention.

- Work ID: `psyc-pmc13483682`
- Track: `psych-behavior`
- DOI: `10.1186/s12905-026-04551-7`
- PMCID: `PMC13483682`
- Journal: BMC women's health

## Target Work & Canonical Source Anchors

The article reports a single-arm online pilot of an adapted campus sexual assault prevention workshop, delivered to students at one Midwestern university. Enrollment was 73 and 61 participants completed the post-test. The canonical source is the PMC JATS XML record (`pmc_pmc13483682`), and the registry records are ClinicalTrials.gov NCT04797741 and NCT06058455. Precheck found four tables and two figures. The article also describes a theater test and a four-group pilot (n = 64). Precheck found one supplement file, which was not read. Precheck flagged NCT04797741 for a retrospective registration check. Its listed start date is 2021-06-14 and its first submission is 2021-03-10, so it was registered before the listed start and the 90-day rule does not apply (derived from the record). Precheck found no retraction, expression of concern, or prior public scrutiny.

## Audited Claims & Verbatim Quotes

The audited claims are the demographic counts in Table 1, the survey and efficacy summaries in Table 2 and Table 4, and the primary efficacy result stated in the Results: "Self-defense self-efficacy increased significantly between the baseline and post-test surveys (39.61 to 51.79, p < 0.001; mean difference 12.18, 95%CI (10.32, 14.04))." The Table 1 counts are quoted as printed: "Year in School Incoming Freshman 3 (4.1) 3 (4.9) Freshman 54 (74.0) 44 (72.1)". The Methods state: "Efficacy analyses used data only from participants who completed the post-test (n = 61). Model-wise deletion was used to handle missing data."

## Deterministic Forensic Verification

I ran four substantive checks, all `supplement_conservation` in denominator mode on mutually exclusive Table 1 categories. Each check compared printed category counts with the printed total for that column. All four reconcile exactly: year-in-school enrolled (3 + 54 + 7 + 9 = 73), year-in-school completed (3 + 44 + 7 + 7 = 61), gender enrolled (70 + 3 = 73), and gender completed (59 + 2 = 61). Each of these also has printed percentages that reproduce from the counts. These four checks are the basis of the REPRODUCED_CLEAN verdict.

I also ran the same conservation logic against every other mutually exclusive block in Table 1. The race/ethnicity counts sum to 73 enrolled and 61 completed, and those sums reconcile. One printed percentage does not: Multiracial, enrolled, prints 11.9% for 8 of 73, which equals 10.96% (derived). The other race percentages reproduce and sum to 100.9 with the 11.9 value. This single-cell discrepancy is recorded here and not counted, because the other cells and the count of 8 agree with the 73 total. The sexual-orientation block sums to 77 against 73 enrolled. The paper does not state these categories as mutually exclusive, so the sum is not counted.

I computed GRIM-type consistency at two decimals for each integer-scale mean in Table 4 (the self-efficacy, rape myth, belief, and strategy-count rows) across denominators from 40 to 73. A common denominator does not fit every row. Self-defense baseline (39.61) fits 61 but not 58. Rape myth baseline (21.14) and the post-test verbal and physical strategy counts fit 58 but not 61. Post-test belief (6.73) fits neither 58 nor 61, but it fits 59 and 60. Because the Methods state model-wise deletion, per-variable denominators are a plausible reading, and under that reading every row is consistent. These rows are therefore not counted.

For the four Table 4 rows with a printed mean difference, confidence interval, and p value, I computed the p value implied by the printed interval under a t reference with 60 degrees of freedom. The implied values are below 0.001 for self-defense (t = 13.10) and perceived risk (t = 6.98), 0.0453 for rape myth (printed 0.045), and 0.0167 for belief (printed 0.017). These are derived and agree with the printed values. They are not sealed as separate checks because the standard error is derived from the interval, not printed.

The Table 4 verbal-strategy difference is printed as 12.00 while the exact percentages from 32/58 and 39/58 give 12.07. The 0.07-point gap is within the 0.2-point threshold and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All numbers in this section are printed or derived as stated. The printed enrolled and completed totals are 73 and 61. Each of the four counted checks has a counterfactual of zero difference, since the counts sum exactly to the totals. For the year-in-school and gender blocks, the sum of the printed category counts equals the printed total, so no printed count would need to change to reproduce the total.

For the single-cell race discrepancy, the printed 11.9% would reproduce from a count of 8.7 out of 73, which is not an integer. The count 8 gives 10.96%, a 0.94-point gap that is far outside the half-unit rounding tolerance of 0.05. The count 8 is the value consistent with the other race cells and with the 73 total, so the printed percentage is the isolated value.

For the GRIM rows, the sensitivity test varied the denominator from 40 to 73. Post-test belief (6.73) reproduces at 59 or 60 and at no value in 61 or 58. The derived result depends on which denominator the authors used, and the paper does not state per-variable denominators.

## Falsification Checks & Alternative Explanations

The principal alternative for the GRIM rows is model-wise deletion, which the Methods state explicitly and which permits different denominators per variable. Under that reading the rows reconcile. A second alternative is a mixed summary: the caption N = 61 may refer to the post-test only, with baseline cells computed on a different complete-case set. The printed binary rows use 58 denominators, which supports a complete-case subset of 58 for some rows but not all.

The Carlisle baseline-balance lead from precheck is not applicable. It tests between-arm balance in a randomized trial, and the paper states this was a single-arm pilot with no control group. Its input p values also do not match the printed Table 4 p values: the lead lists 0.067 for belief and 0.056 for verbal strategies, while the paper prints 0.017 and 0.026. The bounded-scale lead treats the belief row as a 1 to 7 single item, but the printed row is labeled as a 6 to 30 sum of six items, so a 1 to 7 single-item bound does not apply. Neither lead is counted.

A text inconsistency remains open. The pilot is described as four groups of 16 women (n = 64), while Table 1 enrolls 73. The theater test may account for part of the difference, but the paper does not state the allocation of the remaining participants, so the gap is recorded and not counted.

## Limitations & Scope of Verdict

The verdict covers printed table counts that the audit could reconcile and does not evaluate the efficacy or acceptability conclusions, the intervention, or the underlying survey responses. No patient-level data were available. The supplement was not read, and no figure value was used. The verdict is REPRODUCED_CLEAN on four exact count reconciliations, which test internal arithmetic only. Several discrepancies are recorded and not counted: the Multiracial percentage, the sexual-orientation sum, the per-row denominators in Table 4, the 12.00 versus 12.07 difference, and the 64-versus-73 group count. These are listed in the examination inventory with their reasons.