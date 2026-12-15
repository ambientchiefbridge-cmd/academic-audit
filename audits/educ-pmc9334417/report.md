# Audit Report: Predicting implementation of active learning by tenure-track teaching faculty using robust cluster analysis

- Work ID: `educ-pmc9334417`
- Track: `education-policy`
- DOI: `10.1186/s40594-022-00365-9`
- PMCID: `PMC9334417`
- Journal: International journal of STEM education

## Target Work & Canonical Source Anchors

- `pmc_pmc9334417` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9334417&retmode=xml` (SHA-256: `83afe0eb9e13ff3b70d16fba59f6b4a5445f01bf5811664d01f1e307b9b0eabd`)

The canonical source is the PMC JATS XML for PMC9334417. The study reports classroom observations of 125 STEM undergraduate courses across three campuses (printed in the Data collection section and in Table 4). Table 4 splits these courses into a traditional-lecture cluster of 78 courses and an active-learning cluster of 47 courses (printed as n0 = 78, n1 = 47, n = 125). The main analysis is a logistic regression of cluster membership on instructor and classroom characteristics, reported in Tables 6 through 8, with the final model in Table 8. The paper contains eight tables in total. Table 3 and Table 5 print test statistics, but the Statistical analyses section does not name the test used, so those statistics were not recomputed (see the limitations section).

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit tested four printed claims. Each quote below was extracted with `desk.py quote`. Table cells are shown as printed, including the spacing in the flattened JATS XML.

1. Cluster totals. The Table 4 block prints `n 0 = 78` for the traditional cluster and `n 1 = 47 n = 125` for the active cluster and the total.
2. Faculty-type split. The Table 4 row for lecturers prints `Lecturers 22 (28%) 12 (26%) 34 (27%)`, and the teaching-faculty and research-faculty rows print 39 and 52 for all classes.
3. Research-faculty odds ratio. The Table 8 row prints `Research faculty 0.28 (0.10, 0.79)`, with a Wald statistic of -2.39 and p = 0.02 in the same row.
4. Campus odds ratio. The Table 8 row prints `Campus 3 Campus 2 0.19 (0.04, 0.92)`, with a Wald statistic of -2.06 and p = 0.04 in the same row.

The sample-size sentence and the modeling sentence used as methods quotes are: "Live COPUS observations were conducted in 125 STEM undergraduate courses across the three study campuses (Table 4 )." and "To accomplish this, we fit a logistic regression model utilizing the stats package in R (R Core Team, 2019 )."

## Deterministic Forensic Verification

The audit ran four substantive checks. All four returned REPRODUCED_CLEAN from the kernel, and the proof file records the same verdict for each.

- chk-1, `supplement_conservation` (denominator_conservation). Main-text n = 125 (printed). Subgroups 78 and 47 (printed). The derived sum is 125, so the discrepancy is 0 and the declared missing or excluded count is 0.
- chk-2, `supplement_conservation` (denominator_conservation). Main-text n = 125 (printed). Faculty-type subgroups 39, 52, and 34 (printed, all-classes column). The derived sum is 125, so the discrepancy is 0. Within each cluster column, the faculty-type counts sum to 78 (17 + 39 + 22) and 47 (22 + 13 + 12), both derived and both matching the printed cluster totals.
- chk-3, `regression_consistency` (Table 8, research faculty). Printed OR 0.28, interval (0.10, 0.79), Wald statistic -2.39. Derived on the log-odds scale: beta = ln(0.28) = -1.2730, implied SE = 0.5326 (derived from |beta / -2.39|). The derived interval on the log scale is (-2.3169, -0.2290). The printed log bounds are (-2.3026, -0.2357). The differences are 0.0143 and 0.0067, both inside the kernel tolerance of 0.03. The derived two-sided p from z = -2.39 is 0.0168 (derived), which rounds to the printed 0.02.
- chk-4, `regression_consistency` (Table 8, campus 2 against campus 3). Printed OR 0.19, interval (0.04, 0.92), Wald statistic -2.06. Derived: beta = ln(0.19) = -1.6607, implied SE = 0.8062. The derived log-scale interval is (-3.2408, -0.0806), against printed log bounds (-3.2189, -0.0834). The differences are 0.0219 and 0.0028, inside the 0.03 tolerance. The derived two-sided p from z = -2.06 is 0.0394 (derived), which rounds to the printed 0.04.

For the two regression checks, the log transform and the normal reference were chosen by the auditor, not printed by the paper. A Wald interval for an odds ratio is symmetric on the log scale, so the transform is the one under which the printed interval is expected to be symmetric. The degrees of freedom were set to 1,000,000 to approximate the normal reference for a Wald statistic.

Table 4 percentages were also recomputed for 54 printed cells (18 categories in each of the traditional, active, and all-classes columns). Each count divided by its column total, rounded to a whole percent, reproduces the printed value. These percentages were not entered as separate kernel checks; they support the denominator checks above.

## Counterfactual Mechanism & Sensitivity Analysis

The two regression checks depend on printed values rounded to two decimals. For the research-faculty row, the printed odds ratio 0.28 can be anywhere from 0.275 to 0.285, and the printed bounds 0.10 and 0.79 can each be off by 0.005. Over that rounding box, the derived lower bound falls between 0.0952 and 0.1020 and the derived upper bound falls between 0.7910 and 0.7996 (derived). Both ranges overlap the printed rounding intervals, so the printed interval is consistent with the printed statistic. For the campus row, the derived lower bound falls between 0.0370 and 0.0413 and the derived upper bound falls between 0.9178 and 0.9272 (derived), which also overlap the printed rounding intervals.

Three further Table 8 rows (large classes, physical sciences, and medium classes) were run through the same kernel and flagged on the log-scale lower-bound comparison. The derived lower bounds differ from the printed log bounds by 0.031 (large classes, printed lower bound 0.08), 0.058 (physical sciences, printed 0.03), and 0.040 (medium classes, printed 0.04), all derived. The printed lower bounds carry rounding intervals of roughly plus or minus 0.06 to 0.09 on the log scale (derived), which is wider than the kernel tolerance of 0.03. For these rows the CI-implied z range over the rounding box is -2.37 to -2.17 (large classes), -2.99 to -2.55 (physical sciences), and -3.25 to -2.82 (medium classes). Each printed Wald statistic (-2.30, -2.84, and -2.98) lies inside its range. The flags therefore reflect the precision of the printed bounds and are not counted as findings.

The counterfactual for the research-faculty row is that a printed Wald statistic outside -2.52 to -2.32 (derived from the rounding box) would have been inconsistent with the printed interval. The printed value of -2.39 is inside that range.

## Falsification Checks & Alternative Explanations

Each check carries the methods quote required for a REPRODUCED_CLEAN verdict. For the denominator checks, the quote is the Data collection sentence stating 125 courses. For the regression checks, the quote is the sentence stating the logistic-regression method.

Alternative explanations for the count checks were considered. The table column is headed "All classes", so the unit is the course, which matches the 125 courses in the text. The cluster columns each sum to their printed totals, so no courses appear to be dropped between the two clusters. No whole rows of Table 4 or Table 8 are duplicated, and the traditional and active columns differ in every row.

Alternative explanations for the regression checks were also considered. The printed interval could have been built on the odds-ratio scale rather than the log scale, but the printed bounds are not symmetric around the printed point estimate, which is the pattern expected from a log-scale Wald interval. The log-scale reconstruction matches the printed interval within rounding in both checks.

Three printed p-values were not counted because they do not change the decision at the 0.05 level. These are the Table 8 intercept (printed z = 2.99, printed p below 0.001, derived two-sided p = 0.0028), the physical-sciences row (printed z = -2.84, printed p below 0.001, derived p = 0.0045), and the medium-class row (printed z = -2.98, printed p below 0.001, derived p = 0.0029). The Table 3 asterisk on the student-listening row (printed p = 0.01, marked significant) conflicts with the Bonferroni threshold of 0.0013 stated in the Results. The asterisk convention is not defined in the text, so this was noted and not counted.

## Limitations & Scope of Verdict

The verdict covers four checks: two count-sum reconciliations in Table 4 and two Wald coefficients in Table 8. It does not cover the cluster algorithms, the choice of cluster number, the covariate selection, or the causal reading of the odds ratios, all of which lie outside what a deterministic check can test from the printed values.

Table 3 and Table 5 print F and p values for the cluster and faculty-type comparisons. The Statistical analyses section does not name the test, and the degrees of freedom are not printed, so those statistics were not recomputed. Table 6 and Table 7 are earlier model fits; they were not checked in detail because Table 8 is identified as the final model.

The supplementary material (Additional file 1, cited in the text as Figures S1 to S38 and Table S1) was not retrieved. The raw COPUS observations are not part of the canonical source, so all checks rely on printed values only. Figure values were not read off any image for these checks.

The counts and percentages were recomputed from the printed Table 4 values. The regression checks use printed point estimates, intervals, and Wald statistics, together with log-scale and normal-reference conversions chosen by the auditor. Numbers in this report are labeled as printed or derived. The verdict REPRODUCED_CLEAN applies to the four checks listed above and does not assert that other printed values are correct or incorrect.
