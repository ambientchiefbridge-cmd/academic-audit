# Audit Report: Meta-analysis of Gender Performance Gaps in Undergraduate Natural Science Courses

- Work ID: `educ-pmc8715812`
- Track: `education-policy`
- DOI: `10.1187/cbe.20-11-0260`
- PMCID: `PMC8715812`
- Journal: CBE Life Sciences Education

## Target Work & Canonical Source Anchors

The target is a meta-analysis of gender performance gaps in undergraduate biology and chemistry courses, published in CBE Life Sciences Education. The canonical source is the JATS XML full text, `pmc_pmc8715812` (`jats_xml`), which was the cached copy used for every quotation and binding in this bundle. The article reports 18 published studies covering 89 courses, plus 80 unpublished individual courses, which together give 169 courses, with 246 comparisons across more than 28,000 students. Its moderator analysis uses a mixed model fitted in the metafor package, with university and subject as nested random effects, and model selection by AIC. Table 1 lists three candidate models; Table 2 gives regression coefficients with standard errors and p values; Table 3 gives pairwise comparisons of assessment type with adjusted p values. The supplemental tables and figures were not retrieved.

## Audited Claims & Verbatim Quotes

The overall result is that the study "did not identify a significant gender gap in performance across all published studies and unpublished data (Hedges's g = -0.2268, p value = 0.4119)". The moderator results are that class size is significantly associated with gender gaps (p < 0.001), that course grades differ from exams by 0.142 SD, and that active pedagogy is associated with a difference of 0.262 relative to lecture. The Discussion states that an increase in class size from 50 to 250 students increases gender gaps by about 0.4 SD, and that focusing on course grades rather than exams changes the gap by about 0.14 SD.

The three coefficients audited with the regression kernel are read from Table 2, where the rows are printed as estimate ± SE with a p value. The methods sentence used to justify the reference distribution is "We used the metafor package ( Viechtbauer, 2010 ) for effect size calculations, models, and checking for publication bias". The pairwise adjustment sentence is "post hoc pairwise comparisons on assessment type using Tukey and Holm adjustments".

## Deterministic Forensic Verification

Three regression rows from Table 2 were run with the regression kernel. Each row compares a printed estimate and SE with its printed p value, using a normal reference and the printed decimals. All three were sealed as REPRODUCED_CLEAN. The active-pedagogy row (estimate 0.262, SE 0.089) gives z = 2.944 and a two-sided p of 0.00324, which reproduces the printed 0.003. The intercept row (0.273, SE 0.416) gives z = 0.656 and p = 0.5117, which reproduces 0.512. The CI-score row (-0.661, SE 1.631) gives z = -0.405 and p = 0.6853, which reproduces 0.685. Each printed p lies inside the range obtained from the rounding bounds of its estimate and SE.

Rows not sealed. The class-size row prints its SE as 0.000, so no p can be bound to it. The course-grade row (0.142, SE 0.040, p below 0.001) gives z = 3.55 and p = 0.00039, which is below 0.001 as printed; it is the same comparison as the Table 3 course-minus-exam row and was not counted twice.

The Table 3 pairwise p values (0.001, 1.000 and 1.000) are adjusted, and the text names two adjustment methods, Tukey and Holm, without saying which one was printed. The unadjusted normal p values are 0.00039 for course versus exams, 0.6855 for CI versus exams and 0.6227 for course versus CI. Holm adjustment gives 0.001, 1.000 and 1.000 respectively, which matches the printed values. Bonferroni adjustment (three times each raw p) gives the same three values. Tukey was not reproduced, and the printed method is not stated, so the adjusted values were not run through the unadjusted test and are not sealed.

Arithmetic checked by hand, not sealed. Each Table 3 z equals its estimate divided by its SE within rounding (3.546 against 0.142/0.040 = 3.55, with bounds 3.49 to 3.61; 0.492 against 0.803/1.631 = 0.492). The Course-CI estimate 0.803 equals 0.142 minus -0.661. The Table 1 Akaike weight ratios agree with exp(-delta/2) within rounding: w2/w1 = 0.552 against 0.554, and w3/w1 = 0.446 against 0.447. The class-size statement gives -0.002 x 200 = -0.40, with bounds of -0.50 to -0.30 from the printed rounding, which contains the stated 0.4 SD. The study-flow counts close exactly: 2822 minus 2689 is 133, and 18 + 25 + 39 + 51 is 133. The 9.76 per cent imputation figure equals 24 of 246 comparisons, which is one possible denominator. None of these is a statistic the kernel recomputes.

Count of rows: 3 regression rows run, 3 sealed, all passing. Two adjusted p values and the overall estimate are listed above as unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row, the printed estimate, SE and p are derived from the printed figures. The p value is the normal two-sided value of |estimate / SE|. The printed p values coincide with the normal-reference values, and the rounding bounds on the estimate and SE leave every printed p inside the reproduced range: for active pedagogy the bounds give p between 0.00302 and 0.00348; for the intercept between 0.5104 and 0.5129; for the CI-score contrast between 0.6850 and 0.6856. No value in this section was read off a figure image.

Sensitivity to the reference distribution: with a t reference and small residual degrees of freedom, the same estimates would give larger p values, so the printed p values are consistent with the normal reference (large degrees of freedom) and not with a small-sample t test. The residual degrees of freedom are not printed. For the adjusted pairwise values, Holm and Bonferroni adjustments give the printed values, and Tukey adjustment was not reproduced, so the method cannot be fixed from the printed table alone.

Effect of the class-size slope: the printed -0.002 per student gives -0.40 SD over 200 students, and the rounding bounds on the slope (-0.0025 to -0.0015) give -0.50 to -0.30. The stated figure of about 0.4 SD is inside that range. The direction language in the Results sentence on exam scores and the Discussion sentence on course grades describes the same 0.142 difference with the sign convention that positive values favour women; the two sentences do not conflict on the printed sign.

## Falsification Checks & Alternative Explanations

The falsification field for each sealed row is the methods sentence naming the metafor package for model fitting. The article does not state the reference distribution for its Table 2 tests in words. The normal reference is taken from the package's Wald-type model tests, and the printed p values are consistent with it. An alternative explanation is a t reference with a residual degrees-of-freedom value the article does not print. Under that alternative the printed p values would need large degrees of freedom to match; the article does not print them, so the normal-reference result is reported as a consistency check and not as a proof of the test used.

A second alternative is that the Table 2 coefficients come from a different model than the one the text describes, since the text says Table 1 selected a model that includes class size, assessment type and pedagogy, while Table 2 prints four rows for those factors (class size, course grade, CI and active pedagogy) plus the intercept. Table 2 matches that model, so this alternative was not pursued.

For Table 3, two alternative adjustment methods are named in the text. Both Holm and Bonferroni reproduce the printed values. Tukey cannot be recomputed from the printed table alone, so the adjusted p values remain unsealed.

## Limitations & Scope of Verdict

This audit covers the article's cached JATS XML text and its three tables. It does not cover the supplemental tables and figures, the 80 unpublished courses' underlying data, the funnel plot, the trim-and-fill and fail-safe calculations, or the overall Hedges's g standard error, which is not printed. The verdict is REPRODUCED_CLEAN on three regression rows, each with a normal reference. There are no sealed kernel failures in this article. The unsealed items are the Table 3 adjusted p values (method not identified), the class-size row whose SE prints as 0.000, the overall estimate's p value, and the Table 1 weights, for which the full candidate set is not printed. Checks sealed: 3, all passing. Rows checked by hand and not sealed include the Table 3 estimates and z values, the Akaike weight ratios, the class-size arithmetic and the study-flow totals.
