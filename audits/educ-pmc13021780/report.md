# Audit Report: The effect of generative artificial intelligence literacy on academic achievement: the mediating role of academic self-efficacy and the moderating role of critical thinking

- Work ID: `educ-pmc13021780`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1761562`
- PMCID: `PMC13021780`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

This audit covers a cross-sectional questionnaire study in *Frontiers in psychology* on generative artificial intelligence literacy, academic self-efficacy, critical thinking, and academic achievement among university students in mainland China. The Methods text reports that 1,000 students completed questionnaires and that 744 remained after questionnaires with poor response quality were excluded. Data were collected through Wenjuanxing between September 1 and November 1, 2025, and the sample comprised 744 participants aged 16 to 28 years.

The audit relies on the canonical PubMed Central JATS XML full text, anchored as `pmc_pmc13021780` (`jats_xml`, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13021780&retmode=xml`, SHA-256: `7d7a1fa67482d7048f95bae0f2abd2196e9449527002661dde81d67bbba80fb4`). The cached editorial metadata lists receipt on 2025-12-05, acceptance on 2026-02-23, and publication on 2026-03-13. The bundle metadata carries a publication date of 2026-01-01, which was left unchanged from the scaffold. The precheck found no supplementary files, no registered trial identifiers, and no funding or conflict statements beyond the standard no-support declaration. The reference-integrity lookup returned HTTP 429 and was not completed, so no reference-level result is reported here.

## Audited Claims & Verbatim Quotes

Four printed quantities were anchored and recomputed. The Table 1 descriptive statistics and intercorrelations supply the correlation-matrix check and the GRIM check on the academic self-efficacy mean. The verbatim Table 1 rows are:

> "4.42 0.87 0.51 *** 0.49 *** 0.47 *** 0.50 *** 0.23 *** 1 7. Academic achievement 3.98 1.20 0.45 *** 0.44 *** 0.41 *** 0.46 *** 0.42 *** 0.33 *** 1" (`.//table-wrap[@id='tab1']`)

> "5. Academic self-efficacy 4.58 1.12 0.40 *** 0.39 *** 0.38 *** 0.42 *** 1" (`.//table-wrap[@id='tab1']`)

The moderation claim rests on Table 3 and the accompanying sentence in the Results:

> "Awareness × critical thinking 0.21 0.03 5.98 ***" (`.//table-wrap[@id='tab3']`)

> "the interaction term of awareness and critical thinking ( β = 0.21, t = 5.98, p < 0.001, [0.14, 0.27])" (`.//sec[@id='sec16']`)

The mediation decomposition uses Table 2. The awareness rows read:

> "Awareness → academic achievement Total effect 0.45 0.03 0.39 0.51 13.72 ***" (`.//table-wrap[@id='tab2']`)

> "Awareness → academic self-efficacy 0.40 0.03 0.33 0.47 11.88 ***" (`.//table-wrap[@id='tab2']`)

The methods statements used as falsification anchors are:

> "Firstly, we used SPSS 24.0 to obtain descriptive statistics and Pearson’s correlation for artificial intelligence literacy," (`.//sec[@id='sec8']`)

> "Model 7 in the Process macro and the bias-corrected percentile bootstrap method (sampling times 5,000) were used to determine the significance" (`.//sec[@id='sec16']`)

## Deterministic Forensic Verification

Four checks are recorded in `proof.json`, all with the `REPRODUCED_CLEAN` verdict. Printed values are taken from the tables and text. Derived values were computed in an audit scratch script and are labeled as derived below. No value was read from a figure image; Figure 1 was not used.

1. **Correlation matrix positive semi-definiteness (`chk_table1_corr_psd`, `correlation_matrix_forensics`, mode `psd_feasibility`, decimals 2).** The seven-variable matrix was entered from the printed lower triangle with a unit diagonal. The minimum eigenvalue is 0.3001 and the maximum is 3.9037 (derived). The matrix is positive definite. Under a worst-case rounding perturbation of 0.005 per entry, the minimum eigenvalue stays at or above 0.2651 (derived).

2. **Interaction regression consistency (`chk_table3_interaction_regression`, `regression_consistency`).** For the awareness by critical thinking term, the printed beta is 0.21 and the printed SE is 0.03, so the ratio is 7.00 (derived). Allowing each printed value to move within its rounding interval gives a t range of 5.86 to 8.60 (derived), which contains the printed t of 5.98. The printed bias-corrected interval [0.14, 0.27] contains beta. The printed t of 5.98 is reproduced only if the unrounded SE lies between 0.03426 and 0.03499 (derived).

3. **Reported p-value (`chk_table3_interaction_nhst`, `nhst`, two-tailed t, df 740).** The printed t of 5.98 gives p = 3.47e-9 with 740 degrees of freedom (derived). The degrees of freedom are an assumption from the sample size and model, not a printed value. The printed inequality p < 0.001 holds at df = 10 (p = 1.36e-4), df = 50 (p = 2.35e-7), and df = 100 (p = 3.47e-8), and fails only at df = 1 (p = 0.106) (derived).

4. **GRIM feasibility of the academic self-efficacy mean (`chk_grim_academic_self_efficacy_mean`, `grim`).** The scale has eight items rated 1 to 7, with n = 744. Attainable means are integer item totals divided by 5952. Fifty-nine integer totals, from 27231 to 27289, produce means from 4.5751 to 4.5849, and every one rounds to the printed 4.58 (derived). The printed mean is arithmetically feasible.

Several further values were recomputed by hand but were not written into `proof.json`. The GRIM arithmetic for the other six Table 1 means (awareness and usage at 4.69, evaluation at 4.63, ethics at 4.67, critical thinking at 4.42, and academic achievement at 3.98) was feasible under the item counts stated in the Methods (derived). The demographic percentages reconcile with the printed values: boys 382 of 744 is 51.34 percent (printed 51.3), girls 362 of 744 is 48.66 percent (printed 48.7), grade-level counts 118, 238, 227, and 161 are 15.86, 31.99, 30.51, and 21.64 percent (printed 15.9, 32.0, 30.5, and 21.6), and urban 428 and rural 316 are 57.53 and 42.47 percent (printed 57.5 and 42.5). Each partition sums to 744 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the awareness path, the parallel dimensions reported in Table 2, and the critical thinking moderator reported in Table 3. Mediation is tested here only as arithmetic consistency: the printed total effect should equal the printed direct effect plus the product of the two printed paths. For awareness, a = 0.40 and b = 0.29 give a times b of 0.116, with a rounding range of 0.1126 to 0.1195 (derived). Adding the printed direct effect of 0.33 gives 0.446, with a range of 0.4376 to 0.4545 (derived). That range overlaps the printed total of 0.45, whose rounding range is 0.445 to 0.455 (derived).

The same decomposition for the other dimensions also overlaps the printed totals (derived). For usage, a = 0.39, b = 0.29, and direct = 0.33 give 0.443 (range 0.4347 to 0.4515) against a printed total of 0.44. For evaluation, a = 0.38, b = 0.31, and direct = 0.30 give 0.418 (range 0.4094 to 0.4263) against 0.41. For ethics, a = 0.42, b = 0.28, and direct = 0.34 give 0.458 (range 0.4491 to 0.4661) against 0.46.

The sensitivity bounds for the moderation result are those given in the verification section. Within the printed precision, the interaction t of 5.98 is compatible with beta between 0.205 and 0.215 and SE between 0.025 and 0.035, but it is reproduced exactly only near the upper end of the SE interval. The indirect-effect confidence intervals are not printed in Table 2, so the significance of the indirect effects cannot be recomputed from the paper. For the moderation effect the printed bootstrap interval is the only interval available.

## Falsification Checks & Alternative Explanations

Each check was run against the printed values, and each was tested for an alternative reading. The first alternative is that the printed agreement is coincidental at this precision. The rounding bounds reported above show that the printed values fall inside the feasible sets for all four checks, so the agreement is not an artifact of loose tolerances.

The second alternative concerns the degrees of freedom in the p-value check. The printed p < 0.001 holds at df = 10, 50, 100, and 740 in the computations reported above and fails only at df = 1, so the result does not depend on the assumed value of 740. The third alternative concerns the estimator. The text says moderation was tested with PROCESS Model 7 using bootstrap confidence intervals, while the t statistics are reported alongside standard errors. The regression check treats t as beta over SE. If the t values came from a different estimator, the bounds would change, but the printed t remains inside the bounds computed here.

The fourth alternative is that the mediation paths come from a structural equation model fitted in Amos, as the Methods also state, rather than from a single regression. The decomposition check treats the printed total, direct, and path values as one linear model. Under that assumption the overlap holds for all four dimensions. A fifth alternative is common-method variance, since all measures are self-report from one survey wave. Positive semi-definiteness is necessary but not sufficient for the matrix to have come from these respondents, and common-method variance cannot be tested from printed values.

Several discrepancies were seen but not counted in the verdict. The Methods describe the achievement scale as a 6-point scale with anchors running from 1 to 7, which is internally inconsistent as written. The bundle publication date of 2026-01-01 does not match the editorial publication date of 2026-03-13 in the cached metadata. The awareness path to self-efficacy is 0.30 in the Table 3 equation and 0.40 in Table 2, but these come from different models, one with the interaction and critical thinking terms and one without, so they are not comparable.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed values in Table 1 (the correlation matrix and one mean), Table 2 (the decomposition for four dimensions), and Table 3 (one interaction coefficient and its p-value), together with one GRIM feasibility test. The audit used only the JATS XML full text. No raw data or analysis files were available, and the precheck found no supplementary materials. The CFA fit indices, the Cronbach alpha values, the other Table 3 coefficients, and the indirect-effect bootstrap intervals were printed but not recomputed. The external registry lookup returned HTTP 504 and the reference-integrity lookup returned HTTP 429, so neither was completed.

The `REPRODUCED_CLEAN` verdict means that the four recomputations agreed with the printed values at their stated rounding. It is not an assessment of the study design, the causal wording, or the validity of the self-report instruments. Printed values, derived values computed in the audit, and any value read from a figure are kept separate in this report, and no figure values were used.
