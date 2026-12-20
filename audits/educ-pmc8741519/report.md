# Audit Report: A sex-stratified multiple regression on Jordanian adolescents' life satisfaction using different elements of school climate

- Work ID: `educ-pmc8741519`
- Track: `education-policy`
- DOI: `10.1016/j.heliyon.2021.e08693`
- PMCID: `PMC8741519`
- Journal: Heliyon

## Target Work & Canonical Source Anchors

- `pmc_pmc8741519` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8741519&retmode=xml` (SHA-256: `8c9e2489e45ab6740f5adc299ebc6e4e3b8c652bd2d6ec4981c833b37db3b5e4`)

The source is the JATS XML of a cross-sectional survey. The Methods state that 2,141 students aged 13 to 18 (printed mean age 15.9, SD 1.4; 50.2 percent male) were surveyed online in public schools in Irbid governorate, Jordan, between October 2019 and January 2020. The outcome is life satisfaction, a five-item summed scale. The predictors are five School Climate Inventory subscales, age and self-assessed socioeconomic status. The analysis uses Pearson correlations (Table 1, boys above the diagonal and girls below), a full-sample enter regression (Table 2) and sex-stratified enter regressions (Table 3, printed n = 1,075 boys and n = 1,066 girls). The paper has three tables and no figures. Precheck recorded no supplement and no linked code repository. Precheck flagged one NHST row (the printed growth t-test), which is discussed below. The Table 1 notes state that the group comparisons are Student t-tests, and the printed degrees of freedom (2139) match n1 + n2 - 2.

## Audited Claims & Verbatim Quotes

The Results section (3.1) states the gender comparisons in this form: "while boys scored higher on disruptive behavior [ t (2139) = 3.3, p < .01]", and earlier in the same paragraph, "Girls scored higher on life satisfaction [ t (2139) = -8.2, p < .001], teacher responsiveness [ t (2139) = -8.1, p < .001], positive mutual bonds [ t (2139) = -12.1, p < .001], and growth [ t (2139) = -15.2, p = .001]." The Methods state: "Data were analyzed using SPSS statistics V25."

Five printed gender-comparison t statistics appear in the text. Four are sealed as checks (life satisfaction, teacher responsiveness, positive mutual bonds, disruptive behavior). The growth statistic is recomputed below but not counted.

## Deterministic Forensic Verification

Rows run and sealed. Four NHST rows were run and sealed as checks chk-1 to chk-4, all with claimed verdict REPRODUCED_CLEAN. Each recomputed two-tailed p-value, from the printed t and df = 2139, matches the printed p at the printed precision: life satisfaction t = -8.2 gives p = 4.1e-16 (printed p < .001); teacher responsiveness t = -8.1 gives p = 9.1e-16 (printed p < .001); positive mutual bonds t = -12.1 gives p = 1.2e-32 (printed p < .001); disruptive behavior t = 3.3 gives p = 0.00098 (printed p < .01). All four values are derived by the kernel from printed inputs.

Row run and not counted: growth. The printed statement is t(2139) = -15.2 with p = .001. The recomputed two-tailed p is about 1.3e-49. The printed p = .001 does not equal the recomputed value, but the significance decision (p < .05) is the same under both values. Per the scope rule it is listed here and not sealed.

Near-threshold row: boys disruptive behavior with life satisfaction. Table 1 and the text give r = 0.06 with the printed statement "p < .05" at n = 1,075. The recomputed p at r = 0.06 is 0.049. Under printed rounding (r in [0.055, 0.065)) the p ranges from 0.033 to 0.071, and p < .05 holds only for unrounded r above about 0.0598. The statement is therefore determined only by the rounded value. Listed, not counted.

Near-threshold row: classroom atmosphere gender difference. The text states the difference is not significant ("p > .05"). Computing a Student t from the Table 1 means and SDs (boys 3.1 (1.2), girls 3.2 (1.2)) gives t = 0.00 for a difference of 0.0 and t = 1.93 (p = 0.054) for a difference of 0.1. The printed means are rounded to one decimal, so the rounded difference can be anywhere from 0.0 to 0.2, and the non-significance cannot be confirmed from the printed summaries. Listed, not counted.

Star-level rows, not counted (the printed level is lower than the recomputed p supports; the decision is unchanged). Boys positive mutual bonds with disruptive behavior, r = 0.11, printed "*"; the recomputed p is 0.00030, which meets the p < .001 level. Boys teacher responsiveness with disruptive behavior, r = 0.08, printed "*"; the recomputed p is 0.0087, which meets the p < .01 level.

Other printed correlation statements. The other correlation significance statements in the text (for example teacher responsiveness, positive mutual bonds and growth with life satisfaction for both sexes, classroom atmosphere for girls with r = 0.12, and girls disruptive behavior with growth at r = -0.10) were recomputed by hand from the printed r and n (df = n - 2). Each is consistent with its printed p level. These were not sealed, because the four sealed NHST rows already meet the two-check minimum for REPRODUCED_CLEAN.

Gender mean t-tests from Table 1. Recomputing Student t from the printed means, SDs and group sizes, with each mean and SD varied over its one-decimal rounding interval, gives these ranges: life satisfaction point t = -8.20 (range -8.54 to -7.85; printed -8.2); teacher responsiveness -8.80 (range -11.55 to -6.30; printed -8.1); positive mutual bonds -11.51 (range -14.53 to -8.77; printed -12.1); growth -14.42 (range -17.74 to -11.43; printed -15.2); disruptive behavior 4.86 (range 2.31 to 7.70; printed 3.3). Every printed value lies inside its rounding range. These ranges are wide, so this step is a plausibility check only and was not sealed.

Correlation matrices. The boys matrix (upper triangle of Table 1, six variables) has a minimum eigenvalue of 0.370. The girls matrix (lower triangle) has a minimum eigenvalue of 0.473. Both are positive semidefinite, so no sign-flip test was needed and no correlation_matrix_forensics check was sealed.

Regression standardization checks, not counted. The printed standardized coefficient should equal B times the SD of the predictor divided by the SD of life satisfaction. Pooled SDs were computed from the Table 1 gender means and SDs (life satisfaction 8.02; teacher responsiveness 1.070; positive mutual bonds 1.036; growth 1.008; disruptive behavior 0.957; classroom atmosphere 1.201). For Table 2 (full sample): teacher responsiveness implied beta 0.213 (printed 0.22); positive mutual bonds 0.191 (printed 0.19); disruptive behavior -0.004 (printed -0.004); classroom atmosphere -0.011 (printed -0.01); age, using the Methods SD of 1.4, implied -0.044 (printed -0.04). Growth does not match: B = 0.33 implies beta of 0.041, while the printed beta is 0.16. Under printed rounding this gap cannot be closed.

For Table 3 (sex-stratified), the implied unstandardized B equals printed beta times the life-satisfaction SD (8.1 boys, 7.7 girls) divided by the SCI SD from Table 1. Boys: teacher responsiveness implied B = 1.25 (printed 0.25); positive mutual bonds 1.40 (printed 0.34); growth 1.99 (printed 0.51); classroom atmosphere -0.27 (printed -0.07). Girls: teacher responsiveness 2.00 (printed 0.40); positive mutual bonds 1.63 (printed 0.42); growth 0.39 (printed 0.08); classroom atmosphere 0.19 (printed 0.04). Rounding of the printed betas (plus or minus 0.005) does not close these gaps. Table 2 teacher responsiveness B (1.60) also exceeds both sex-specific B values (0.25 and 0.40) by a wide margin while its beta is similar. These gaps are listed as discrepancies and not counted, because no printed t value or confidence interval is available for these coefficients, so the regression_consistency check cannot bind them (see the falsification section).

Table 3 age and SES rows were not checked against a predictor SD, because the SES SD is not printed. The boys age row implies an age SD of about 1.47 (beta -0.08, B -0.44, life satisfaction SD 8.1), which is close to the Methods value of 1.4. The Table 3 constant and R-squared cells are misaligned in the JATS table (the R-squared row carries the girls constant), so those cells were not used.

Typographic note. Table 1 prints the girls mean for positive mutual bonds as "4,2 (0.9)". It was read as 4.2 and is not counted.

Counts. Rows run: 4 NHST rows sealed; 1 NHST row (growth) run and not counted; 12 printed correlation significance statements recomputed by hand, none sealed; 6 gender mean t-tests checked against rounding ranges; 2 correlation matrices checked for positive semidefiniteness; 14 standardized-coefficient comparisons (6 in Table 2, 8 in Table 3). Rows sealed: 4.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked is the printed t statistic on the same df-2139 Student comparison that the Table 1 notes describe. The sealed rows show that the printed t and the printed p are mutually consistent. A different df cannot rescue or break the sealed rows: with df set to 1000 the recomputed p for t = 3.3 is still 0.0010 (below the printed .01), and for t = 8.1, 8.2 and 12.1 the p stays far below .001. With Welch's unequal-variance df for the disruptive behavior comparison (about 2,119), p is 0.00098, unchanged.

Value that would reproduce the printed disruptive behavior t of 3.3 under the pooled SD (0.952) and printed group sizes: a mean difference of 0.136, against the printed difference of 0.2 from the one-decimal means. This is inside the rounding range, so no counterfactual is asserted. For the growth row, the printed t of -15.2 would require a mean difference of about 0.63 (given the printed SDs), against the printed difference of 0.6, which is also inside rounding. The growth p-value mismatch is therefore a reporting-precision issue. The regression mismatch (growth in Table 2, and the B values in Table 3) would require a different unstandardized coefficient for each row: for example, a Table 2 growth B of about 1.33 would give a beta of about 0.17 (close to the printed 0.16), given the printed SDs. This is shown only as the value the printed beta implies, not as a claim about what the authors computed.

## Falsification Checks & Alternative Explanations

For each sealed row the alternative explanations considered were: a different df (Welch's approximation, or a df near 1,000 for a clustered design), a different tails convention, and a different reading of the printed p. None changes a sealed decision.

Clustering: the Methods describe multistage cluster sampling (four districts, then schools). Clustering would widen the standard error and reduce the printed t values. The paper does not state whether clustering was modeled. This is an alternative explanation the paper does not rule out. Under it the printed t values would be overstated, but the audit cannot quantify the design effect from the printed information. This is noted, not counted.

Multiplicity: the paper reports many gender comparisons without a stated correction. Four sealed t-tests with p below .01 would remain below .05 under a Bonferroni correction for four tests (the disruptive behavior p of 0.00098 becomes 0.0039). The growth comparison would remain significant under any common correction.

Regression discrepancies: the Table 2 and Table 3 standardization gaps are not counted. The regression_consistency kernel requires a printed t or confidence interval to bind a beta and SE, and neither is printed for these coefficients. The gaps could arise from a transcription error in the B column, from a different outcome scale in the sex-stratified models, or from differing variable definitions between Table 1 and the regression; the paper does not state which. The audit cannot distinguish these explanations from the printed information.

Near-threshold text claims (boys disruptive behavior with life satisfaction at r = 0.06; classroom atmosphere non-significance) are listed in the Deterministic section and cannot be confirmed or refuted from rounded summaries.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the four sealed NHST rows. It does not extend to the regression tables, where no printed t value or confidence interval is available, or to the gender mean comparisons, which are checkable only within rounding bounds. The verdict does not assert that the regression coefficients are correct. The standardization gaps in Table 2 (growth) and Table 3 (all SCI subscales) are reported as discrepancies, not as findings, and a reader who wants them resolved needs the authors' raw output or the analysis syntax, neither of which is in the public record used here.

The audit used only the JATS full text from PubMed Central. No supplementary data were available (precheck found zero supplements). The survey is self-reported and cross-sectional, as the paper itself states. Results are limited to the printed values and the deterministic recomputations described above. No statement in this report concerns the authors' intent or conduct.
