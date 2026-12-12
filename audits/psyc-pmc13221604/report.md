# Audit Report: Contextual Factors Associated With Readiness to Implement Universal Prevention Programs in Rural Schools.

- Work ID: `psyc-pmc13221604`
- Track: `psychology`
- DOI: `10.1177/26334895261456680`
- PMCID: `PMC13221604`
- Journal: Implementation research and practice

## Target Work & Canonical Source Anchors

The target is a cross-sectional baseline survey analysis from a cluster-randomized Type 3 effectiveness-implementation trial of Schoolwide Positive Behavioral Interventions and Supports (SWPBIS) in 40 rural Idaho schools. The trial is registered as NCT03736395 (listed in the JATS metadata). The canonical source is the JATS full text cached as `PMC13221604_fullText.xml` (`jats_xml`). The article has three printed tables and no figures. One supplement (an appendix of scales) is listed and was not in the cache.

The analytic sample is 157 implementation team members from 40 schools (printed, Sample section), derived from 166 respondents less nine excluded (166 - 9 = 157, derived). The school-staff aggregate uses 574 non-team staff (printed). The outcomes are team-level organizational readiness and perceived staff readiness, analysed with multilevel linear regression and 100 multiply imputed datasets (printed, Table 2 and Table 3 notes).

The precheck found no fabricated-data leads, no retracted references and no linked code repository. No data deposit URL is listed.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The Results state, verbatim: "The correlation between the two dependent variables was moderate ( r = .60, p < .001)". This is the only zero-order test in the text that is recomputed here.

Table 2 prints, for belief in SWPBIS on organizational readiness: "Belief in SWPBIS (D) 0.27 0.10 2.73** 0.08 0.46 0.27". Table 2 prints, for school resources at the school level: "School resources a (R) 0.56 0.25 2.20* 0.06 1.05 0.75".

Table 3 prints, for system support on perceived staff readiness: "System support (S) 0.57 0.10 5.72*** 0.37 0.76 0.55". Table 3 prints, for transformational leadership at the school level: "Transformational leadership a (R) 0.20 0.10 1.99* 0.00 0.39 0.56".

The Sample section states: "The final analytic sample includes 157 implementation team members from across the 40 schools, with each school having between one and six respondents (M = 4.0; SD = 1.2)."

## Deterministic Forensic Verification

Five checks are recorded in `proof.json`. Two are `nhst` checks and three are `regression_consistency` checks. All five return REPRODUCED_CLEAN.

The correlation check treats r = 0.60 with an assumed N = 157 (derived from the analytic sample). The recomputed t(155) is 9.34 and the two-tailed p is 1.0e-16, consistent with the printed p < .001. The assumption of N = 157 is derived and is not printed as the sample size for that correlation.

The single-asterisk marker for school resources is checked as a z test. The printed z = 2.20 gives a two-tailed p of 0.0278, consistent with p < .05 across the printed rounding of z.

The three regression checks test whether the printed estimate, standard error, z and 95% interval can coexist under a symmetric interval, with the normal critical value and a large residual df. For belief in SWPBIS, the bounds are reproduced for estimates between 0.26501 and 0.27499 and standard errors between 0.09500 and 0.09949, which implies z between 2.714 and 2.855 and contains the printed 2.73. For system support, the feasible estimates are 0.56500 to 0.56999 and the feasible standard errors 0.09695 to 0.10204, with z between 5.537 and 5.828 and the printed 5.72 inside. For transformational leadership, the feasible estimates are 0.19500 to 0.19999 and the feasible standard errors 0.09695 to 0.10204, with z between 1.911 and 2.011 and the printed 1.99 inside.

The rounding ranges in this section were computed by a grid search over the printed rounding of each input. They are derived, not printed. No value in this section was read from a figure image; the paper has no figures.

A derived consistency check on Table 1 was also run. The printed percentages of team members (22.9, 60.5 and 16.6) reproduce as integer counts 36, 95 and 26 out of 157, which sum to 157. The school-type counts (23, 8, 4 and 5 of 40) reproduce the printed percentages exactly. The explained-variance figures in the text (43% and 98% in Table 2, 44% and 97% in Table 3) match the printed R-squared values.

Several printed values were seen but not counted, because no kernel check type takes them as input. The mean respondents per school is printed as 4.0. The 157 respondents are spread over 40 schools, which gives a mean of 3.925 (derived). A mean of 4.0 would require 39 schools, since 157 / 39 = 4.026. The staff percentages do not reproduce from a single denominator. At n = 574, the printed 13.0% male has no integer count (74 gives 12.9% and 75 gives 13.1%), and the printed 2.2% other ethnicity has no integer count (12 gives 2.1% and 13 gives 2.3%). At n = 681, the printed 13.0% male and 4.9% no-response also have no integer counts. The mean of 14.4 staff respondents per school equals 574 / 40 = 14.35, which rounds to 14.4 only under half-up rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual values for each regression check were computed directly. With the printed estimate and standard error taken as exact, the normal-based intervals do not round to the printed bounds. For belief, the interval is (0.074, 0.466), which would print as (0.07, 0.47). For system support it is (0.374, 0.766), which would print as (0.37, 0.77). For transformational leadership it is (0.004, 0.396), which would print as (0.00, 0.40). The printed bounds are reproduced only when the estimate and standard error are allowed to sit within their rounding ranges, as listed above. Each of these three checks therefore depends on rounding, and none needs a value outside the printed precision.

Using a t critical value at df = 100 instead of the normal value moves the belief interval to (0.0716, 0.4684) for exact inputs, and the feasible standard-error range narrows to about 0.0933 to 0.0983 for the belief row. The residual df of the multiply imputed model is not printed, so the normal-based result is the working assumption.

For the correlation, the p-value is below .001 for any N above roughly 30 at r = 0.60, so the printed inequality does not depend on the exact sample size.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed intervals come from a different critical value. The check above shows that a t(100) critical value changes the feasible ranges only slightly, and the printed bounds still fall in the feasible set under the rounding grid. This alternative is not excluded for every row, but it is not required to explain the printed values.

The second alternative is that the correlation's significance was computed with cluster-adjusted standard errors, as the Table 1 note states. The cluster-adjusted p-value for r = 0.60 was not computed. At this magnitude any reasonable adjustment keeps p below .001 for the sample sizes involved, but this was not verified numerically.

The third alternative concerns the staff percentages and the school-level mean. These could reflect different denominators or sample definitions in different parts of the analysis. Those discrepancies were not counted as defects.

The fourth alternative is that the regression tables reflect multiply imputed estimates whose intervals use Rubin's rules with finite df. The normal and t(100) checks bracket that case for these rows.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, based on five recomputed statistics: one correlation test and three regression coefficient rows, plus one z-based significance marker. The verdict covers only the printed values in the text and tables. The underlying data, the multiply imputed datasets, the cluster-adjusted significance tests in Table 1 and the supplementary appendix were not available, so those were not recomputed.

The staff-percentage and mean-per-school discrepancies are recorded as seen but not counted. They are not defects under the kernel, and they do not change the verdict on the statistics that were recomputed. No value in this report was read from a figure, and the paper has no figures. The audit does not evaluate the design, the sampling, or the conclusions beyond the printed statistics.
