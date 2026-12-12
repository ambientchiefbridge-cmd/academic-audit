# Audit Report: Psychometric Properties of the Difficulties in Emotion Regulation Scale (DERS) and Its Short Forms in Adults With Emotional Disorders.

- Work ID: `psyc-pmc5917244`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2018.00539`
- PMCID: `PMC5917244`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5917244, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5917244&retmode=xml` (SHA-256: `570c4512728032627cef74d0687418c70bd9d381f7d93b7e746d1143b763d6a3`). The paper analyzes intake and discharge data for N = 427 treatment-seeking adults with DSM-5 emotional disorders. It reports the psychometric properties of the 36-item DERS, the Awareness-excluded bifactor structure, three short forms (DERS-16, DERS-18, DERS-SF), and incremental-utility regressions and SEM for clinician-rated CGI and DASS-21 subscales. Discharge CGI is stated to be available for n = 202 participants. Table 1 gives demographics and scale descriptives, Table 2 gives bivariate correlations, Table 3 gives Cronbach alphas and short-form concordance, and Table 4 gives hierarchical regression increments.

The precheck counted four tables, three figures, no NCT identifiers, and no supplementary files. The precheck flag for non-positive-semi-definite correlation matrices was zero. The direct computation in the verification section found a negative eigenvalue in the printed Table 2 matrix, and that discrepancy is recorded below.

## Audited Claims & Verbatim Quotes

The audit tested the following printed claims. Quotations are verbatim from the JATS XML as returned by the quote tool, so line-internal spacing around superscripts and symbols follows the flattened source.

- Gender differences in subscales: "Women scored higher than men on Impulse [ t (407) = 2.33, p = 0.020] and marginally higher on Non-acceptance [ t (415) = 1.86, p = 0.064]."
- Model improvement in the SEM: "Model fit was significantly improved by this modification, Δχ 2 (5) = 28.69, p < 0.001"
- Discharge anxiety difference: "reported significantly greater anxiety, t (409.76) = 2.75, p = 0.006, and depression, t (414.31) = 2.16, p = 0.031, at intake compared"
- Discharge sample size: "Discharge CGI was available for n = 202 participants."
- Discharge CGI descriptives (Table 1): "Discharge CGI M = 3.35, SD = 1.23, range : 1-6"
- Bivariate correlation table (Table 2), including the row "(1) Awareness 0.42 ∗∗ -0.01 0.09 † 0.10 † 0.04 0.35 ∗∗ 0.14 ∗∗"
- Missing data handling: "Missing data represented less than 1% of all observations and was addressed using pairwise deletion."

![Mechanism diagram](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Six checks were run. Each returned REPRODUCED_CLEAN. Every printed input is taken from the paper; every p-value, eigenvalue, rounding band, and witness is derived by the audit tools.

1. Impulse gender t-test (nhst). Printed t = 2.33 with df 407 gives a recomputed two-tailed p of 0.02029. The printed p of 0.020 agrees at three decimals.
2. Non-acceptance gender t-test (nhst). Printed t = 1.86 with df 415 gives a recomputed two-tailed p of 0.06359. The printed p of 0.064 agrees at three decimals.
3. Discharge anxiety Welch t-test (nhst). Printed t = 2.75 with df 409.76 gives a recomputed two-tailed p of 0.00622. The printed p of 0.006 agrees at three decimals.
4. SEM model-improvement chi-square (nhst). Printed chi-square 28.69 on 5 df gives p = 2.67e-05, which satisfies the printed bound p < 0.001. The paper states that DIFFTEST was used. The check reproduces the printed p against a standard chi-square(5) reference only.
5. Discharge CGI mean and SD (GRIMMER). For n = 202 integer ratings on the 1 to 7 scale, the printed mean 3.35 and SD 1.23 are feasible. A witness with integer sum 676 and integer sum of squares 2564 gives mean 3.3465, which rounds to 3.35, and SD 1.22524, which rounds to 1.23.
6. Table 2 positive semi-definiteness (correlation_matrix_forensics). The 13 by 13 matrix was reconstructed from the printed upper triangle with a unit diagonal. The printed values alone have a minimum eigenvalue of -0.00740, so they are not positive semi-definite as printed. Within the two-decimal rounding box, a positive semi-definite matrix exists with a maximum entry change of 0.00397, which is below the half-width of 0.005. No 3 by 3 principal minor was impossible within rounding.

Discrepancies seen but not counted:

- Age SD: Table 1 prints SD = 14.31, while the Participants paragraph prints SD = 14.39.
- Awareness reliability: Table 3 prints alpha = 0.82 for Awareness, while the Discussion describes internal consistency as "poor (α < 0.80)".
- Subscale means: Table 1 subscale means sum to 89.90, against a printed Total of 89.33. Awareness (15.55) plus Total without Awareness (73.96) gives 89.51, also against 89.33. Pairwise deletion, which the paper reports, would allow different denominators, so this was not counted.
- Age and total DERS: the printed correlation r = -0.16 with p = 0.002 is not reproduced at N = 427, where the recomputed p is 0.00091. The printed p is reproduced only for n of roughly 360 to 390. The n for this correlation is not stated, so this was not counted.
- Awareness and age: the printed correlation r = -0.004 with p = 0.240 gives a recomputed p of 0.934 at N = 427. A p of 0.240 at that r would require n near 86,300, far above the stated N. The tool classifies this as minor nhst drift. No significance decision changes, so it was not counted, but it is a printed-value inconsistency.
- Covariates: the Results text says CGI regressions control for age and gender, while the Table 4 footnote says the CGI analyses include only age at step 1.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the analysis chain reported in the paper: DERS items load on a general factor and five specific factors, the factors predict a clinical-severity latent variable, and the factors predict discharge CGI. The diagram is a schematic and was not read from a figure image; all numeric values in this section are printed or derived.

Sensitivity to rounding was assessed for each reproduced statistic. For the three t-tests, the rounding band of the printed statistic (half-width 0.005) gives p-value bands of 0.02003 to 0.02056 (Impulse), 0.06289 to 0.06431 (Non-acceptance), and 0.00613 to 0.00632 (discharge anxiety). Each printed p-value lies inside its band. For the chi-square, the band of the statistic gives p in 2.661e-05 to 2.673e-05, and the printed bound p < 0.001 holds across it.

For Table 2, the printed matrix is not positive semi-definite, but the minimum change needed to reach a positive semi-definite matrix is 0.00397 per entry. That change is below the rounding half-width of 0.005, so the printed correlations are consistent with a valid correlation matrix at two-decimal precision. Pairwise deletion with under 1 percent missing data is a second, unmodeled explanation for the printed non-positive-semi-definite status.

The GRIM test was not used for the DERS total or the CGI mean at N near 427 or 202. At two-decimal precision, the granularity 1/n is below the rounding width, so the test cannot return an impossibility result. The GRIMMER variance check at n = 202 was informative and is reported above.

## Falsification Checks & Alternative Explanations

Rounding was tested as an alternative explanation for the p-value agreements and for the Table 2 eigenvalue. The rounding bands in the previous section show that the printed p-values agree within rounding, and the Table 2 matrix admits a positive semi-definite completion within its rounding box.

Pairwise deletion was tested as an alternative explanation for the non-positive-semi-definite raw matrix. The paper reports pairwise deletion and missing data below 1 percent. This explanation is consistent with the raw matrix, but the audit did not model the per-pair sample sizes, which are not printed. The check therefore did not separate pairwise deletion from rounding, and both remain candidate explanations for the raw eigenvalue.

The DIFFTEST chi-square was tested against a standard chi-square(5) reference. A scaled difference test can differ from that reference, so the match reported here is a consistency check and does not verify the scaled statistic itself.

The discrepancies in the verification section were checked against the printed values. Each was recomputed or bounded where the printed inputs allowed, and none changes a significance decision in the paper. They are reported so a reader can weigh them, not as counted defects.

Alternative explanations that were not tested include selection of the reported subset, and differences between the stated N and the analytic sample for each table. The audit has no access to item-level data, so those explanations cannot be ruled in or out from the printed values.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN within the scope of six deterministic checks on printed statistics. The audit had no raw data, no item-level responses, and no supplementary files; the precheck counted none. Cronbach alphas in Table 3 cannot be recomputed without item covariances, and the short-form bifactor fit statistics cannot be recomputed from printed values. The intake CGI sample size is not stated, so no GRIMMER check was run on the intake CGI descriptives.

The DIFFTEST check reproduces a printed p-value against a standard chi-square reference only. The Table 2 positive-semi-definite check uses the printed two-decimal values and a symmetric reconstruction of the upper triangle. The verdict does not assess the psychometric conclusions of the paper, its factor-model choices, or its treatment-outcome inferences, and it makes no claim about the validity of the DERS as a measure of emotion regulation.

The discrepancies listed in the verification section were not counted. They include a printed p-value that is not reproduced at the stated sample size, a reliability description that conflicts with a printed alpha, and subscale means that do not sum to the printed total under the stated sample. Each is a printed-value question for the authors, and none changes a significance decision in the paper. The audit reports them so that they are visible.
