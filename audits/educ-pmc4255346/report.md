# Audit Report: Using small-scale randomized controlled trials to evaluate the efficacy of new curricular materials

- Work ID: `educ-pmc4255346`
- Track: `education`
- PMCID: `PMC4255346`
- Journal: CBE Life Sciences Education (2014)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC4255346, cached from the PMC efetch endpoint and used as the sole text source for this audit. The study is a small-scale randomized controlled trial of an epigenetics supplemental curriculum (GSLC module) against a comparison curriculum (NOVA scienceNOW materials) in five classes of one high school biology teacher. The cache metadata records receipt on 2013-08-21, acceptance on 2014-07-29, and publication on 2014-01-01. The record contains one table (Table 1, a textual summary of lesson content, with no numeric values) and one figure (Figure 1, a process diagram, with no numeric values). No supplement was attached.

Printed sample counts are as follows. The study started with 153 students (75 treatment, 78 comparison) and ended with 121 (63 treatment, 58 comparison). Printed statistics are a chi-square test on attrition, a pretest t test comparing dropped and retained students, and two ANCOVA F tests on posttest 1 and the 2-week retention posttest.

## Audited Claims & Verbatim Quotes

The audited claims are the attrition counts and percentages in the analytic sample paragraph, the chi-square result on attrition by group, the pretest t test on dropped and retained students, and the ANCOVA F statistics with their p values in the results. Each source locator was extracted with `desk.py quote`. The attrition paragraph states that the study lost 20.9% of the total students, or 16% of the treatment students and 25.6% of the comparison students. The chi-square result is printed as a chi-square of 2.15 with one degree of freedom and p = 0.143. The t test is printed as t (151) = -1.89 with p = 0.061. The ANCOVA results are printed as F (1, 118) = 4.88 with p = 0.029, and F (1, 118) = 0.84 with p = 0.362.

## Deterministic Forensic Verification

Four checks were run, each claiming REPRODUCED_CLEAN. The attrition check is a contingency check on the 2 x 2 table of dropped and retained students by group (12 and 63 treatment; 20 and 58 comparison). Its row totals (75 and 78) and column total for retained students (121) are printed, and the dropped column total (32) is derived as 153 minus 121. The printed percentages 16.0% and 25.6% reproduce from the counts (exact 16.00 and 25.64). The uncorrected chi-square on this table gives 2.1486 with p = 0.1427, which matches the printed 2.15 and 0.143 at printed precision. The kernel check passed on the uncorrected statistic.

The pretest t check recomputes the two-sided p from t = -1.89 and df = 151 (printed), giving p = 0.0607, which matches the printed 0.061. Degrees of freedom of 151 equal 153 minus 2, consistent with the printed sample size. Derived values were computed from the printed means and SDs: the pooled t from M = 1.43 and 1.85, SD = 0.87 and 1.20, and n = 32 and 121 (derived as 153 minus 121 and the retained count) gives t = -1.853 at the printed values. Allowing for the printed rounding of the means and SDs, the t range is -1.801 to -1.906, which contains the printed -1.89.

The two ANCOVA checks recompute the two-sided F-test p from F(1, 118). For F = 4.88 the derived p is 0.0291, which matches the printed 0.029. For F = 0.84 the derived p is 0.3613 and the F-rounding range is 0.3599 to 0.3627, which contains the printed 0.362. The denominator degrees of freedom of 118 equal 121 minus 3, consistent with one covariate and two groups, and this is a derived consistency check.

Printed values are the counts, percentages, means, SDs, t, F, MSE, and p values quoted above. Derived values are the dropped count (32), exact percentages, the chi-square statistic recomputed from the counts, the derived p values, the t range from rounding, and the denominator df check. No values were read from a figure image. Figure 1 is a process diagram without numeric content.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding was confirmed, so no counterfactual mechanism is asserted. The diagram shows the reconciliation path used for each check. Printed counts and statistics are compared with recomputed values at the printed precision. A p value is flagged only when it falls outside the rounding envelope of the printed statistic by more than the kernel tolerance.

Sensitivity was examined at two points. The first is the rounding envelope for F. For F(1, 117) = 2.49 the printed p of 0.118 is outside the derived range of 0.1169 to 0.1176 by a small margin, and for F(1, 117) = 0.63 the printed p of 0.431 is outside the derived range of 0.4271 to 0.4308 by about 0.0002. Neither difference changes a significance decision. The second is the chi-square correction. The uncorrected statistic reproduces the printed value, while a Yates-corrected statistic would give 1.61 with p = 0.205. The paper does not state a continuity correction, so the uncorrected value was used. The decision (not significant) is the same under both.

## Falsification Checks & Alternative Explanations

The methods statements quoted in each check were the falsification evidence. The ANCOVA description in the methods names the posttest and the pretest covariate, consistent with the F degrees of freedom. The t-test description in the attrition paragraph states the pooled comparison of dropped and retained students, consistent with df = 151. The attrition paragraph states that the chi-square test was used for group-by-attrition association, consistent with the 2 x 2 test recomputed here.

Alternative explanations were considered for the minor p differences. A different F-rounding convention, a different model with an additional parameter, or a different df could move a p value by these amounts. The paper does not report the model's full parameter list, so these alternatives cannot be excluded. Because none of them changes a decision, they are recorded as discrepancies and not as findings.

Several further discrepancies were recorded and not counted. The reported Cohen's d of 0.40 for posttest 1 is not reproduced by the common conversion d = 2 times sqrt(F / df error), which gives 0.407 (0.4065 to 0.4069 over the F rounding range of 4.875 to 4.885). The paper does not state the conversion, and adjusted means and SDs are not printed, so the difference was not counted. The homogeneity-of-slopes tests were not included as checks because their p values fall in the discrepancy range described above. The power analysis (102 to 156 students) depends on G*Power inputs that are not printed, so it was not recomputed. The internal reliability values (ICC at least 0.80) depend on rater data that are not printed, so they were not recomputed. The demographic percentages (41, 41, 8, 5, 4, and 1) sum to 100 and were checked only for that conservation.

## Limitations & Scope of Verdict

This verdict covers four deterministic checks on the printed attrition counts, the pretest t test, and two ANCOVA F tests in the cached JATS record. Two checks are substantive count and statistic recomputations, and the attrition check is a count-sum reconciliation with printed percentages that reproduce. The verdict does not address the adequacy of the sample size, the validity of the outcome instrument, the effect size interpretation, the ANCOVA model specification, or the causal interpretation of a single-school, two-day intervention. No supplementary file was present. The raw student-level data and the full pretest and posttest scores were not available, so the means and SDs were used only as printed.
