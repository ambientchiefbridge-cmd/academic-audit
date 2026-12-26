# Audit Report: Digital Mental Health Intervention Plus Usual Care Compared With Usual Care Only and Usual Care Plus In-Person Psychological Counseling for Orthopedic Patients With Symptoms of Depression or Anxiety: Cohort Study.

- Work ID: `appl-pmc9118017`
- Track: `applied-econ`
- DOI: `10.2196/36203`
- PMCID: `PMC9118017`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

The audited article is a single-center retrospective cohort study (JMIR formative research, 2022) comparing 2-month changes in PROMIS Depression, Anxiety, Pain Interference and Physical Function scores in three cohorts of 51 orthopedic patients each: a digital mental health intervention (Wysa) plus usual care, usual orthopedic care alone, and usual care plus in-person psychological counseling. The analysed sources are the JATS full-text XML (`pmc_pmc9118017`) and the ClinicalTrials.gov record NCT04640090 (`ctgov_nct04640090`), both from the cached copies pinned in `source_snapshot.json`. Figures were not used for any number in this report. Supplementary files: none were printed or deposited. Trial registry alignment was not examined in this audit.

Every number below is either printed in the article, derived by arithmetic from printed numbers (stated where used), or read from the table text. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The abstract and Results state that the digital intervention cohort improved by 2.8 to 3.7 points on the four PROMIS measures (P of .02 or lower), that the between-group differences from usual care were 2.6 to 4.8 points (P of .04 or lower), and that physical function improved more than in the counseling cohort (2.4 points, P=.04). The main table quotes are: the usual-care depression row, `1.3 (-2.9 to 0.4) .12` (Table 2), and the Table 1 medical-history row, `Hyperlipidemia 31/49 (63) 30/48 (64) -1% (-21 to 19) >.99` (Table 1). The methods sentence used for the percentage-difference tests is "percentage differences via 2-sample t tests for equality of proportions with Yates' continuity correction".

## Deterministic Forensic Verification

Rows run: 25 Table 1 rows (sex, race, ethnicity, area deprivation, pain location, medical history and hyperlipidemia), 75 printed percentage cells in all, each recomputed as count / denominator. Table 2 (12 within-group changes and their 95% CIs) and Table 3 (8 between-group differences and CIs) were recomputed from the printed means. In addition, 50 percentage-difference intervals in Table 1 were recomputed with a Yates-corrected Wald interval.

Sealed: 8 checks. Six `contingency` checks pass (chk-1 to chk-6): the sex, race, ethnicity and area-deprivation blocks, each with column totals of 51 that reconcile, plus pain location and the medical-history rows, which are multi-select or have their own denominators and carry no totals. One `contingency` check fails (chk-7, hyperlipidemia, usual-care cell). One `regression_consistency` containment check fails (chk-8, Table 2 usual-care depression).

Results of the failing checks are summarised in the table below.

| Check | Printed | Recomputed | Result |
| --- | --- | --- | --- |
| chk-7, Table 1 hyperlipidemia, usual care | 30/48 (64%) | 30/48 = 62.5% | Fails. Neither 62 nor 63 is 64; no count out of 48 prints as 64%. |
| chk-8, Table 2 depression, usual care | 1.3 (-2.9 to 0.4) | estimate 1.3 vs interval centre -1.25 | Fails. Estimate lies outside its own interval. |

Rows that pass but sit near a threshold: Table 2 PROMIS Physical Function, counseling cohort, printed change 1.0 against printed means 34.1 and 35.0, which give 0.9 (inside the half-unit range 0.8 to 1.0). Table 2 depression, counseling cohort, printed -3.8 against means 52.3 and 48.4 (range -4.0 to -3.8, at the edge). Table 3 anxiety, usual care, printed -1.6 against changes -3.7 and -2.0 (range -1.8 to -1.6, at the edge). Table 3 physical function, counseling, printed 2.4 against changes 3.3 and 1.0 (range 2.2 to 2.4, at the edge). Table 1 percent differences for low back (counseling, printed 28%) and sleep apnea (usual care, printed -18%): from the exact percentages the differences are 27.45 and -17.45, which round to 27 and -17. The printed values reproduce from the one-decimal percentages (82.4 minus 54.9 = 27.5; 10.0 minus 27.5 = -17.5). These are not sealed. They are within the spread of two rounded integers and are reported here so a reviewer can judge them.

Containment: all other Table 2 and Table 3 estimates lie inside their printed intervals. The 8 Table 3 between-group differences equal the differences of the printed changes within the half-unit range. Two of them (anxiety, usual care; physical function, counseling) sit at the edge of that range, as listed above.

Table 1 percent-difference intervals: 48 of 50 match the Yates-corrected Wald recomputation to the printed integer. Two do not: the area-deprivation quartile 4 usual-care interval prints an upper limit of 147 where the recomputation gives 13.7 (printed 14), and the depression counseling interval prints an upper limit of 230 where the recomputation gives 29.3 (printed 29). A kernel mode that tests percent-difference intervals is not available, so these two are not sealed. They are recorded here as unsealed printed values with both numbers.

p-values: the 20 p-values in Table 2 and Table 3 were compared with a normal approximation from the printed estimate and interval (z = estimate / ((upper - lower) / 3.92)). All are consistent with the rounding bounds of the printed estimate and interval. The Table 1 p-values for continuous rows and the Table 2 and 3 p-values were not run through `nhst`: no t statistic or degrees of freedom is printed for them, and the Welch degrees of freedom are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-7, the printed percentage 64 needs a count between 30.48 and 30.96 out of 48 (rounding bounds 63.5 to 64.5 percent). No integer lies in that range. The nearest counts are 30 (62.5%) and 31 (64.6%, which prints as 65%). A denominator of 47 would produce 63.8%, which prints as 64, but the same cell prints 48, so that alternative is excluded by the paper's own printed denominator. The baseline table reports the hyperlipidemia cell as a descriptor; the text makes no claim about it.

For chk-8, the printed means are 54.0 at baseline and 55.3 at follow-up, a change of +1.3 that equals the printed estimate. The printed interval has centre -1.25 and half-width 1.65. For a 1.3 estimate to lie inside it, the level would need to be about 99.75% or higher, and the paper states 95%. The printed p of .12 matches the point estimate: z = 1.3 / (3.3 / 3.92) = 1.54, two-sided p = 0.123. The interval (-0.4 to 2.9), which is the printed interval with its sign reversed, is centred on +1.25 and contains the estimate, so the printed limits are most likely reversed in sign. The between-group difference of -4.8 in Table 3 is computed from +1.3 and is not affected by the printed limits.

## Falsification Checks & Alternative Explanations

For chk-7 the methods statement says missing baseline descriptive data were omitted from relevant analyses. That explains a smaller denominator in some cells, but the cell prints its own denominator of 48 and the count of 30, so the printed percentage cannot be reconciled by any count of that cell. The table footnotes name no other denominator for this row. The percentage is not a text claim, so the headline is not affected.

For chk-8 the sign convention in Table 2 is follow-up minus baseline in every row, as shown by the printed means. A negative point estimate (-1.3) would contradict those means and the printed between-group difference. No confidence level stated in the paper makes the printed interval contain 1.3.

Benign alternatives checked for the Table 2 and 3 arithmetic: the normal-approximation p-values, the Yates-corrected percentage-difference intervals and the half-unit rounding ranges. None of these resolves the two sealed defects.

Discrepancies seen but not sealed, with reasons:
1. Table 1 percent-difference upper limits printed as 147 (area-deprivation quartile 4, usual care; recomputed 13.7, printed 14) and 230 (depression, counseling; recomputed 29.3, printed 29). These look like extra digits. No kernel mode tests percentage-difference intervals, so they are not sealed.
2. Adjustment for age and BMI. The Statistical Analysis section says the models were adjusted and then "unadjusted models are reported" because adjustment did not change them. The abstract says the between-group differences hold "after controlling for age and BMI", and the Results say adjustment had no meaningful effect. This is a conflict in prose between the methods and the abstract. It is not a kernel check and is not sealed.
3. Percentage-difference rounding for the low back (counseling) and sleep apnea (usual care) rows, described above. Within the rounding spread of printed integers; not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the JATS full text. It does not cover the raw cohort data, which is not public, the figures, the supplements, or the registry alignment. The two sealed findings are both printed-arithmetic defects in tables, and neither changes a comparison reported in the abstract. Welch and mixed-model p-values were compared only approximately, because degrees of freedom are not printed. The paper's Results and Abstract conflict with its Methods on covariate adjustment (see item 2 above), which this audit cannot resolve from the printed text. Findings are reported at the printed precision of each number.
