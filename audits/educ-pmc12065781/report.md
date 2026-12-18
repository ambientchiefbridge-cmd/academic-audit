# Audit Report: Hierarchical event segmentation of episodic memory in virtual reality

- Work ID: `educ-pmc12065781`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00321-6`
- PMCID: `PMC12065781`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

The target is a within-subject virtual-reality study of episodic memory, published in NPJ Science of Learning in 2025. The canonical source is the PMC JATS XML record `pmc_pmc12065781`, retrieved from the NCBI efetch endpoint and recorded with SHA-256 `9b2c962cbb5ff07d4ad4bfca4584bb0657c7f7f519b758221e8a2a4db6653912`. Precheck found three tables and four figures, no retraction or expression of concern, no registered trial identifier, and no linked code repository. The Data availability statement names an OSF deposit that was not downloaded. The Methods report 26 participants, each completing six encoding blocks.

The design is a 2 x 2 within-subject manipulation. Mission boundary (within versus across customer) and spatial boundary (within versus across booth) are crossed. The outcome is accuracy on a recency discrimination test and confidence in correct responses. Accuracy was modelled with a binomial GLMM and confidence with a linear mixed model. Table 2 gives the fixed-effect coefficients of the confidence model. Table 1 and Table 3 give likelihood-ratio tests for the random-effect structure of the accuracy and confidence models. Only the confidence model prints fixed-effect coefficients. The accuracy model's fixed effects are reported in the text as p values only.

## Audited Claims & Verbatim Quotes

Claim 1, Table 2 coefficients for the confidence model. The table prints estimate, standard error, t value and p value for the intercept, mission boundary, spatial boundary, the mission-by-spatial interaction, and blocks. Quote from the table: "Err t p- value (Intercept) 2.30 0.07 34 <.001 *** Mission boundary -0.08 0.04 -1.9 .055 . Spatial boundary -0.19 0.04 -2.9 .004 **".

Claim 2, the reduced-model contrast in the Results text. Quote: "(estimate = 0.28, Std.Error = 0.1, Z -value = 2.7, p = 0.007)".

Claim 3, the likelihood-ratio tests in Tables 1 and 3. Quote from Table 1: "Model without repetition 7 4459 4502 -2222 4445 6.29 1 0.01*". Quote from Table 3: "Model without repetition 8 5364 5411 -2674 5348 3.55 1 0.059".

Claim 4, the test family for the fixed-effect p values. Quote: "p -Values are based on Wald-type tests for fixed effects."

Claim 5, the Results text on the spatial main effect. Quote: "significant main effect of crossing the spatial boundary (p = 0.004)".

## Deterministic Forensic Verification

Twelve printed rows were run through the regression-consistency and NHST checks. Ten of the twelve were sealed as checks in `proof.json`. Two rows were not sealed as checks and are listed below under the discrepancy heading. The rows are: the five Table 2 coefficient rows (intercept, mission boundary, spatial boundary, interaction, blocks), the reduced-model contrast from the Results text, and the six likelihood-ratio rows across Tables 1 and 3.

Table 2 and the reduced-model contrast were checked for internal consistency between the printed estimate, standard error and t value. The t value implied by the printed estimate divided by the printed standard error was derived for each row and compared with the printed t under standard rounding bounds for each value. Derived values are labelled as derived in the `counterfactual_summary` of each check. Printed values are the numbers in the source table or text.

Results for the sealed rows. The intercept derives a t of 32.86 against a printed 34, with bounds 30.6 to 35.5. The mission boundary derives a t of -2.00 against a printed -1.9, with bounds -1.67 to -2.43. The interaction derives a t of 2.17 against a printed 2.2, with bounds 1.92 to 2.45. Blocks derives a t of 2.00 against a printed 2.6, with bounds 1.0 to 5.0; this row is weakly constrained because its estimate and standard error are printed to one significant figure. The reduced-model contrast derives a z of 2.80 against a printed 2.7, with bounds 2.62 to 3.00. All five rows contain the printed value within bounds.

Results for the likelihood-ratio rows. The printed deviance differences were derived from the printed integer deviances. Table 1, without repetition: printed chi-square 6.29, derived difference 7 with bounds 6 to 8, derived two-sided p 0.0121 against printed 0.01. Table 1, without subID: printed chi-square 107.59, derived difference 108 with bounds 107 to 109, printed p below 0.001. Table 3, without repetition: printed chi-square 3.55, derived difference 3 with bounds 2 to 4, derived p 0.0595 against printed 0.059. Table 3, without subID: printed chi-square 118.83, derived difference 119 with bounds 118 to 120, printed p below 0.001. Table 3, without subID:objectID: printed chi-square 0.63, derived p 0.427 against printed 0.4 at one decimal. The AIC and BIC columns were also rechecked for the full models: AIC equals minus twice the log-likelihood plus twice the parameter count (4438 + 16 = 4454 for Table 1 and 5345 + 18 = 5363 for Table 3), matching the printed values.

Counts. Rows run: 12. Rows sealed as checks: 10. Four Table 2 rows (intercept, mission boundary, interaction, blocks) and the reduced-model contrast were sealed as regression-consistency checks. Five likelihood-ratio rows were sealed as NHST checks: Table 1 without repetition, Table 1 without subID, Table 3 without repetition, Table 3 without subID, and Table 3 without subID:objectID. Rows not sealed: 2, namely the spatial boundary row of Table 2 and the Table 1 without subID:objectID row, both listed in the discrepancy part of the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed quantities of the confidence model relate to one another. The estimate, standard error and t value of each Table 2 row should satisfy t equal to estimate divided by standard error, within the rounding bounds of the printed values. The likelihood-ratio rows should satisfy the deviance difference relation between the full and reduced models.

The spatial boundary row does not satisfy this relation. The printed estimate is -0.19 and the printed standard error is 0.04, which together imply a t of -4.75 with rounding bounds -4.11 to -5.57. The printed t is -2.9, and the printed p of .004 is consistent with the printed t and not with the printed estimate and standard error. Under the rounding bounds, the printed t cannot be produced by the printed estimate and standard error together.

Derived sensitivity. Changing the printed estimate from -0.19 to -0.12, a one-digit change in the second decimal, gives a derived t of -3.0 with bounds -2.56 to -3.57, which contains the printed -2.9. Changing the standard error instead would require a value near 0.065, which the printed 0.04 does not round to. The derivation above is arithmetic on the printed values. No value in this paper was read from a figure image.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, a rounding or transcription error in the spatial row. The printed estimate, standard error and t value cannot all be correct under the rounding bounds. A single-digit transcription error in the estimate would reconcile the row. Because the text and the printed t and p are consistent with each other, the row is listed here as a discrepancy and not as a checked finding.

Alternative explanation 2, a different estimation scheme. The Methods state that p values are Wald-type tests for fixed effects. A Wald t equal to estimate over standard error does not depend on the degrees of freedom, so a change in df would not alter the printed t. A different standard error, such as a robust or Kenward-Roger version, was not stated in the paper and was not tested here, because the paper does not say such a version was used.

Alternative explanation 3, the Table 1 subID:objectID row. The printed chi-square is 0 and the printed p is 0.9. An exact chi-square of 0 gives p of 1.0. A p of 0.9 is consistent with a chi-square near 0.016, which the integer-rounded deviance difference cannot exclude. This row is listed as a discrepancy and was not sealed as a check.

Alternative explanation 4, near-threshold rows. The mission-boundary coefficient has a printed p of .055 and the Table 3 repetition row has a printed p of 0.059. Both sit near the 0.05 decision threshold. The derived values in this audit do not change either decision at the 0.05 level.

Near-threshold list. The mission boundary row (t -1.9 printed, p .055), the Table 3 repetition row (chi-square 3.55, p 0.059), and the blocks row (weakly constrained bounds) are listed as rows near a threshold.

## Limitations & Scope of Verdict

This audit used only the printed values in the JATS XML and the printed tables and text. The participant-level data are in the OSF deposit named in the paper, and they were not downloaded or analysed. The accuracy model's fixed-effect coefficients are not printed, so the accuracy claims in the abstract were not recomputed beyond the likelihood-ratio tests. Post-hoc Sidak-adjusted values in the confidence section depend on an unstated number of comparisons and were not recomputed. The BIC values depend on the number of observations, which the paper does not state for the confidence model, and they were not used as checks.

The verdict of REPRODUCED_CLEAN applies to the ten sealed rows only. It does not cover the two rows listed above as discrepancies. The spatial-boundary row is a discrepancy between printed values, and a reader who treats the printed estimate as correct would treat that row as a finding. The audit does not establish which printed value is wrong. The verdict is scoped to the printed numbers and makes no claim about the underlying data, the participants, or the experimental procedure.
