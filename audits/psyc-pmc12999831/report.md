# Audit Report: Traumatic birth experiences and maternal caregiving behaviors and attitudes in black and white women

- Work ID: `psyc-pmc12999831`
- Track: `psych-behavior`
- DOI: `10.1007/s00737-026-01682-6`
- PMCID: `PMC12999831`
- Journal: Archives of Women's Mental Health

## Target Work & Canonical Source Anchors

The audited article is a longitudinal cohort analysis of mothers recruited after childbirth in 2020. The abstract states: "A total of 255 mothers (106 Black and 149 White) who gave birth from April to December 2020 were examined." Caregiving outcomes were measured at 12 weeks (mother-infant bonding), 12 months (observed mother-infant interactions and observed positive parenting), and 24 months (parenting stress), with postpartum internalizing symptoms as a moderator in a second set of models. Table 1 gives sociodemographic and delivery characteristics by race. Tables 2 to 5 give unstandardized coefficients (B), standard errors, standardized coefficients (beta), p values, and false discovery rate (FDR) adjusted p values for self-reported birth trauma (Tables 2 and 3) and clinician-reported adverse birth events (Tables 4 and 5).

The canonical source is the PMC JATS XML record for PMC12999831, cached locally, with its SHA-256 recorded in the source snapshot for this bundle. Every quotation below was resolved against that cached file with the desk quote tool. Table content is cited through its table-wrap markup where the prose does not restate it.

## Audited Claims & Verbatim Quotes

The audit examined the sample description in Table 1, the regression tables, and the claim that the one significant association survives multiple-comparison adjustment. The Methods state: "Multiple linear regressions were run to analyze these relationships." The Methods also state: "Given the number of tests performed, the False Discovery Rate (FDR) procedure was used to adjust for multiple comparisons." The Results report the central association as "( β = 0.21, p <0.01, p FDR <0.05)" for positive parenting at 12 months.

Table 1 reports group counts and percentages, such as "Female 46 (43.4%) 75 (50.3%)" for child sex and "15 (14.2%) 6 (4.0%)" for 5-minute Apgar score of 8 or lower, and group means and SDs, such as "4.20 (3.49) 5.86 (4.24)" for mother-infant bonding and "-0.130 (1.05) 0.201 (0.743)" for observed positive parenting. The table footnote defines the significance markers: "* indicates p < 0.05, ** indicates p < 0.01, *** indicates p < 0.001." The Methods do not name the test used for the Table 1 group comparisons, so the tests used for the checks below were inferred and are identified as such.

## Deterministic Forensic Verification

Values in this section are classified as follows. Printed values are counts, percentages, means, SDs, group sizes, B, SE, beta, p, and FDR values as they appear in the article. Derived values are percentages recomputed from counts, pooled statistics, t statistics computed from printed summaries, and p values recomputed from those statistics. No value was read from a figure.

Group sizes are consistent across Table 1. The Black group totals 106 and the White group totals 149, for 255 in all, matching the abstract. For each categorical row, the counts and missing entries sum to the group size. All 23 printed percentage cells were recomputed from counts over the printed group size and round to the printed one-decimal value. Examples are 12 of 106 (11.3 percent) and 118 of 149 (79.2 percent) for income at or above $100K.

The pooled maternal age reproduces. Using the printed group means (31.0 and 34.4), SDs (5.63 and 3.86), and sizes (106 and 149), the pooled mean is 32.99, printed as 33.0, and the pooled SD is 4.96. Allowing each printed value to vary by half of its last printed digit gives a pooled SD range of 4.94 to 4.98, which contains the printed 4.97.

For the categorical p values in Table 1, a Yates-corrected chi-square test on the non-missing two-by-two counts reproduces all eleven printed values to the printed precision. The child sex value gives p = 0.33382 against the printed 0.334. The Apgar value gives p = 0.00804 against the printed 0.008. Uncorrected chi-square and Fisher exact values differ from the printed values for several rows, for example the child sex row, where the uncorrected p is 0.274. The Yates correction is therefore the variant that matches. The Methods do not name this test, so the match is an inference.

For the continuous p values, Student t tests computed from the printed means, SDs, and group sizes reproduce seven of seven printed values within rounding. The mother-infant bonding comparison gives t = 3.289 at 251 degrees of freedom and p = 0.00115, against the printed 0.001. The observed positive parenting comparison gives t = 2.419 at 170 degrees of freedom and p = 0.0166, against the printed 0.016. The Welch version gives 0.022 for that row and does not match. The parenting stress comparison (printed p = 0.926) is consistent with the rounding of its integer means, but the admissible range is wide, from 0.42 to 1.00, so it carries little information.

For the regression tables, each printed p value was recomputed as a two-sided t test from the printed B and SE, using approximately 230 residual degrees of freedom because the degrees of freedom are not printed. All 120 coefficient rows are consistent with their printed p values within rounding. The FDR values were tested as Benjamini-Hochberg adjustments applied within each outcome block of each model. All 120 printed FDR values reproduce within the rounding of their p values. The positive parenting self-reported trauma row, p = 0.009 with FDR 0.036 in Table 2 Model 1, matches the Results text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the order of recomputation: printed inputs from Table 1 and Tables 2 to 5, the recomputed quantities, and the comparison. The mechanism is arithmetic. If the printed group summaries were different, the recomputed Student t and Yates p values would move, and the rounding ranges show how far a summary could move before a printed p value would stop matching.

The checks are sensitive to the choice of test. The Yates-corrected variant matches for Table 1 categorical rows, while the uncorrected variant does not, and the Welch variant does not match the positive parenting comparison. These choices are reported because the Methods do not state them.

Four coefficient rows do not share a sign between B and beta. In an additive ordinary least squares model the two share a sign, because beta equals B times the ratio of predictor and outcome standard deviations. That identity does not hold for main effects in models with interaction terms when the standardized coefficients are estimated on standardized (centered) variables: B is then the conditional effect at a raw value of zero of the moderator, beta is the effect at the moderator mean, and the two can differ in sign. Model 2 in Tables 2 and 4 adds a race interaction (the race B changes between Model 1 and Model 2 with a much larger SE while beta is unchanged, which is the pattern centering produces), and Tables 3 and 5 are moderation models with internalizing-symptom interactions. The rows are Table 2 Model 2, observed mother-infant interactions, race (B = -0.11, beta = 0.11); Table 3, observed mother-infant interactions, internalizing symptoms (B = 0.05, beta = -0.03); Table 4 Model 2, positive parenting, clinician-reported events (B = -0.07, beta = 0.01); and Table 5, positive parenting, internalizing symptoms (B = -0.07, beta = 0.04). A further row, Table 3 positive parenting for internalizing symptoms (B = -0.35, beta = -0.01), is inconsistent with the scale of its own block: the race row in that block implies an outcome SD near 0.88, and an internalizing composite with an SD near 1 would then give a standardized value of roughly -0.38, not -0.01. Because every flagged row comes from a model with interaction terms, these discrepancies have a benign explanation in how the standardized coefficients were computed, and possibly in typesetting; they were not counted as defects.

## Falsification Checks & Alternative Explanations

The first alternative explanation for each mismatch is rounding, and each check was run over its rounding range. Rounding cannot change the sign of a printed beta, so the four sign discrepancies remain after the rounding check. The second alternative is that the standardized and unstandardized coefficients refer to differently centered versions of the same interaction model, as described above. The third is transcription error when the tables were typeset. The verdict does not depend on whether they are typesetting errors, because they concern standardized coefficients that were not used in any p-value check.

The asterisk on Table 4 Model 2, race, positive parenting (printed p = 0.050) is consistent with the significance marker only under a reading in which the unrounded p is below 0.05. The printed FDR of 0.248 implies an unrounded p of about 0.0496, so the marker is consistent with that reading. The Table 5 interaction between clinician-reported events and internalizing symptoms for positive parenting (p = 0.032, FDR 0.191) is nominally below 0.05 and is not discussed in the Aim 2 text, which refers to main associations. The interaction was noted and not counted.

The methods statement on multiple comparisons was used to anchor the falsification fields. The sentence reads: "Given the number of tests performed, the False Discovery Rate (FDR) procedure was used to adjust for multiple comparisons." The footnote defining significance markers was used for the Table 1 checks, because the Methods do not name the Table 1 test.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency between printed summaries, counts, and p values. It does not assess measurement validity, the choice of covariates, the handling of missing data, the winsorizing of self-reported measures, or the interpretation of the positive parenting association. Raw data are not available in the cache, so the regression coefficients were not refitted, and the degrees of freedom used for the coefficient p values are an approximation, not a printed value. The Table 1 test names are inferred, and the Welch and Student variants were both examined. The supplementary material referenced in the text (Table S1 and Table S2) was not retrieved for this bundle and was not used.

The verdict of REPRODUCED_CLEAN rests on four substantive checks: two contingency checks on Table 1 categorical counts and two Student t checks on Table 1 continuous summaries. The percentage recomputation, pooled age statistics, coefficient p-value recomputation, and FDR recomputation are reported as additional verified observations. The sign and magnitude discrepancies in the regression tables are reported as open discrepancies for review and do not change the verdict under the rules applied here.
