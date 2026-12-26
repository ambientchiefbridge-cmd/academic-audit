# Audit Report: Enhancing the prediction of acute kidney injury risk after percutaneous coronary intervention using machine learning techniques: A retrospective cohort study.

- Work ID: `nutr-pmc6258473`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002703`
- PMCID: `PMC6258473`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6258473` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6258473&retmode=xml` (SHA-256: `18e20cc1e362d3d9640318c46c3e9730ba5bf337078ad77488385ede59c289a5`)

The paper is a retrospective cohort study that uses National Cardiovascular Data Registry CathPCI data from 947,091 percutaneous coronary intervention procedures (2009 to 2011) to compare a regression baseline model (Model 1, 11 variables) with machine-learning models, the best being an XGBoost model with 13 variables (Model 8). Each of 100 random experiments develops models on 662,935 patients (70%) and evaluates them on 284,126 (30%). A temporal validation cohort of 970,869 procedures is also reported. The supporting-information tables (S1 to S9) and the figure images were not retrieved, so the checks below use the main-text JATS only.

## Audited Claims & Verbatim Quotes

Three printed count statements were tested for internal arithmetic: the Methods split sentence (662,935 plus 284,126 against the 947,091 cohort), the Results paragraph on the shift table (103,556 off-diagonal patients against components 42,167 and 61,388), and the Results cohort sentence giving 636,078 women as 32.8%. The start date of the temporal validation cohort was compared between the abstract and the Methods. Two abstract percentages (69,826 of 947,091 as 7.4%; 72,954 of 970,869 as 7.5%) and the raw observed-rate cells of Table 2 were also tested. Verbatim quotation windows for each check are stored in `proof.json`; this report cites the printed numbers only.

## Deterministic Forensic Verification

Sixteen checks were sealed. Four are findings and twelve reproduced. Counts: 10 weighted-mean conservation checks on Table 2 raw observed rates, 2 abstract contingency percentages that reproduce, and 4 defect checks. Count-only sums (row and column totals of Table 2, the 1,254,089 cohort flow) were run by hand, reproduce exactly, and are not counted as substantive.

Findings (all derived values are computed from printed numbers):

1. Off-diagonal total. The Results print 103,556 off-diagonal patients, 42,167 underestimated and 61,388 overestimated. The components sum to 103,555 (derived). The flow check fails with a one-unit difference.
2. Cohort split. 662,935 plus 284,126 is 947,061 (derived), against the printed cohort of 947,091: a 30-patient difference. The cohort figure itself is reproduced by the printed exclusions: 1,254,089 minus 32,999, 41,570, 208,158 and 24,271 gives 947,091 (derived, exact).
3. Women count. 636,078 of 947,091 is 67.16% (derived). The printed 32.8% equals the complement count 311,013 (derived), 32.84% of the cohort. The contingency percentage check fails.
4. Validation window. The abstract dates the 970,869-patient temporal validation cohort from July 1, 2016, and the Methods date the same 970,869 procedures from July 1, 2015. Both end on March 31, 2017.

Reproduced checks. Table 2 has five Model 1 columns and five Model 8 rows, and an All row and column. Each sealed weighted-mean check uses the printed cell n's and rates (one decimal), and the kernel tolerance is twice the half-unit, 0.10. Results (implied weighted mean against printed total): Model 1 <5%: 3.56 vs 3.6; Model 1 5%-10%: 6.52 vs 6.5; Model 1 10%-25%: 15.81 vs 15.8; Model 1 25%-50%: 34.69 vs 34.6 (gap 0.09, near the tolerance); Model 8 <5%: 3.02 vs 3.0; Model 8 10%-25%: 15.41 vs 15.4; Model 8 25%-50%: 34.37 vs 34.3; Model 8 over 50%: 56.82 vs 56.8; All row by Model 1: 7.38 vs 7.4; All column by Model 8: 7.35 vs 7.4. All ten pass.

Rows run: 12 weighted-mean runs on Table 2 (5 columns, 5 rows, and 2 overall partitions), plus the cell-level flow arithmetic. Sealed: 10 of the 12. Not sealed: the Model 8 5%-10% row and the Model 1 over-50% column, because each contains a one-patient cell printed as NA (1). Both rows pass whether that patient's rate is 0% or 100%, except that the over-50% column passes only at 0% (51.43 at 0%, 51.51 at 100%; the 100% case is the sole failure in the sibling set and is listed as inconclusive, not as a finding). The printed 51.4% is consistent with 668 events in 1,299 (derived from the integer event counts 5, 240 and 423 implied by the printed rates of the three larger cells), which requires that patient to have no AKI.

Abstract percentages. 69,826 of 947,091 is 7.37% (derived), rounding to 7.4. 72,954 of 970,869 is 7.51% (derived), rounding to 7.5. Both pass.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the off-diagonal count, the printed total is 103,556. Subtracting the printed underestimated count of 42,167 leaves 61,389 (derived), and the upper triangle of Table 2 sums to 61,389 when the one-patient cell is included (derived). The printed overestimated count of 61,388 is therefore one below what the total and the cell arithmetic imply. A one-unit change to 61,389 would close the mismatch. The printed 21.6% cannot distinguish the two values, since 61,388 and 61,389 are both 21.60% of 284,126 (derived). The Discussion's 103,555 equals the component sum, so it agrees with 61,388 and not with the Results total.

For the cohort split, the development count that would close the mismatch is 662,965 (947,091 minus 284,126, derived), a one-digit change from 662,935. The printed 70% and 30% shares are unchanged by either value (derived: 70.00% and 30.00%). The evaluation count of 284,126 is independently printed in Table 2.

For the women count, the printed count 636,078 is 67.16% of the cohort and the printed percentage 32.8% is the share of the complement count 311,013. A printed percentage must equal the exact value rounded to its printed decimal, so a 34-point gap cannot be a rounding effect.

For the weighted-mean checks, the kernel flags a mean gap above 0.10 (twice the half-unit). The nearest sealed value is the Model 1 25%-50% column, at 0.089 (derived). The one-patient over-50% column would move the implied mean to 51.51 (derived), a gap of 0.108, which would be flagged if that patient had an event.

## Falsification Checks & Alternative Explanations

The falsification fields for each finding are stored in `proof.json`. In summary: (a) for the off-diagonal total, rounding cannot reconcile exact integer counts; excluding the one-patient cell from the overestimated count would reproduce 61,388 but would contradict the printed row and column totals (74,197 and 1,299) that include that patient; (b) for the cohort split, an undisclosed exclusion of 30 development patients would make the word 'remaining' inaccurate, and the paper describes no such exclusion; the 662,965 alternative passes its kernel; (c) for the women count, the paper's own denominator is the complete analytic cohort after exclusions, which lists only missing serum creatinine among the exclusion categories, so no missing-sex category explains the gap; the complement explanation passes its kernel; (d) for the validation window, the identical cohort size and end date show that both passages describe one cohort.

The reproduced Table 2 checks were run against the methods note that the number in parentheses is the cell's patient total and that rates are not computed for cells under 10 patients. The rates are raw observed AKI rates, not adjusted or weighted, so the conservation test applies. No missing data were disclosed for Table 2.

## Limitations & Scope of Verdict

The verdict covers the three arithmetic defects, the start-date mismatch and the reproduced conservation checks listed above, in the main-text JATS. It does not cover the supplementary tables, which were not retrieved; the figures, which were not read; or the discrimination, Brier, calibration and net-reclassification estimates, for which no standard errors are printed and patient-level data are not available. Table 1 lists variable names only. The defects are small in count, do not enter the headline performance comparison, and are reported as descriptive-text defects. The finding is provisional under the audit's rule for finding-confirmed checks until the supplementary S4 Table is checked for the sex count.
