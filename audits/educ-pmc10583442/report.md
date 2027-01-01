# Audit Report: Impact of perceived social support and psychological capital on university students' academic success: testing the role of academic adjustment as a moderator

- Work ID: `educ-pmc10583442`
- Track: `education-policy`
- DOI: `10.1186/s40359-023-01385-y`
- PMCID: `PMC10583442`
- Journal: BMC psychology

## Target Work & Canonical Source Anchors

The target is a 2023 article reporting a cross-sectional survey of 373 university students in Pakistan, collected by convenience sampling and analysed with partial least squares structural equation modelling in Smart PLS 3.0 (abstract). The canonical source is the full-text JATS XML from the PubMed Central efetch endpoint, SHA-256 `eb56038472ca8fc375b1787750e95a60cce411b25d88b6a16e97dab661dec01e`, recorded in `source_snapshot.json`. The XML prints six tables: Table 1 (demographics, N = 373), Table 2 (outer loadings, composite reliability, average variance extracted, VIF), Table 3 (discriminant validity matrix), Table 4 (direct paths H1 to H5), Table 5 (indirect or moderation paths H6 and H7) and Table 6 (R-squared and cross-validated redundancy). One figure, a conceptual framework, is listed in the XML; its image was not examined. No supplement is listed in the source, and precheck raised no retraction, expression of concern or prior public scrutiny.

The sample size is stated as 373 in the text and in the Table 1 caption. The text gives t values for the five direct paths; those values agree with beta divided by S.E. within rounding for all five (derived), which supports reading the printed t values as beta divided by the printed standard error.

## Audited Claims & Verbatim Quotes

- Table 1 demographics: the printed counts and percentages for gender, marital status, age and qualification, with the caption "Demographics of the participants ( N = 373)".
- Table 4 direct paths: "Perceived social support—> Outcomes of success 0.306 0.157 .000 Supported" (H2); "psychological capital—> Outcomes of success 0.245 0.182 .061 Not-Supported" (H4); "Academic adjustment—> Outcomes of success 0.335 0.173 .000 Supported" (H5).
- Table 5 indirect paths: "Psychological capital -> Academic adjustment -> Outcomes of success 0.211 0.079 .000 Supported" (H7), and the H6 row with S.E. 0.034 and p .001.
- Results text for H6: "(β = 0.326, t = 1.660, p < 0.001), thus supporting hypothesis 6."
- Results text for H7: "(β = 0.211, t = 1.807, p < 0.000), thus supporting hypothesis 7."
- Results text for H2 and H5: "(β = 0.306, t = 1.946, p < 0.05)" and "(β = 0.335, t = 1.936, p < 0.05)".
- Methods: "Frequencies, percentages, mean, standard deviation, structural equation modelling, correlation, and moderation were tested to verify the hypotheses."

## Deterministic Forensic Verification

The bundle holds 15 checks: 4 contingency checks on Table 1, 10 regression_consistency checks on Tables 4 and 5 and on the results sentences, and 1 claim_consistency check on the VIF range. Of these, 6 reproduce and 9 are sealed as findings.

Rows run and outcomes, counted from the bundle after the final build:

- Table 1: 12 percentage rows in four blocks (gender, marital status, age, qualification) ran as contingency checks. 12 of 12 reproduce at two decimals. No Table 1 row fails.
- Table 4 and Table 5 path rows: 7 rows (H1 to H7) ran through regression_consistency on beta, S.E. and printed p. 2 pass (H1, H3), 4 are sealed as findings (H2, H4, H5, H7), and 1 is not sealed (H6, see below).
- Results sentences: 4 statements of t and p ran (H2, H5, H6, H7). H6 and H7 are sealed; H2 and H5 are not sealed.
- Text t against Table 5 beta over S.E.: 2 rows (H6, H7) ran and both are sealed.
- VIF range: 1 comparison ran and is sealed.

Sealed findings (1 to 8 are `regression_consistency`, reference normal, two-sided unless stated; 9 is `claim_consistency`):

1. H2, Table 4: beta 0.306, S.E. 0.157, printed p .000. Derived t is 1.949, and the two-sided p is 0.0502 to 0.0524 over the half-unit bounds (derived). The printed value lies below that range for every degrees-of-freedom choice from 1 to the normal limit.
2. H4, Table 4: beta 0.245, S.E. 0.182, printed p .061. Derived t is 1.346 and the two-sided p is 0.1762 to 0.1803 (derived). The printed value lies below the whole range, including the one-sided reading (0.0881 to 0.0902).
3. H5, Table 4: beta 0.335, S.E. 0.173, printed p .000. Derived t is 1.936 and the two-sided p is 0.0518 to 0.0539 (derived).
4. H7, Table 5: beta 0.211, S.E. 0.079, printed p .000. Derived t is 2.671 and the two-sided p is 0.00705 to 0.00810 (derived).
5. H6, results sentence: t = 1.660 with p < 0.001. The two-sided p for this t is 0.0968 to 0.0970 (derived), so the printed bound lies below the derived value.
6. H7, results sentence: t = 1.807 with p < 0.000. The two-sided p for this t is 0.0707 to 0.0708 (derived).
7. H6, text t against Table 5: beta 0.326 over S.E. 0.034 gives t = 9.588 (derived), and the text prints 1.660.
8. H7, text t against Table 5: beta 0.211 over S.E. 0.079 gives t = 2.671 (derived), and the text prints 1.807.
9. VIF: the text gives the range as 1.459 to 2.624, and Table 2 prints 2.630 for item OP_2. Both are below the threshold of 3 that the paper uses.

Reproducing passes: H1 (t 3.863 to 3.904, p about 0.0001) and H3 (t 4.339 to 4.388, p about 0.00001) agree with their printed .000. The four Table 1 blocks reproduce as listed in the checks.

Not sealed:

- H6, Table 5: beta 0.326, S.E. 0.034, printed p .001. The derived t is 9.588 and the normal-limit p is effectively zero. The paper states no degrees of freedom for these bootstrap path statistics, and the range of p over degrees of freedom from 1 to the normal limit runs from 0.0000 to 0.067 (derived). The printed .001 lies inside that range near 3 degrees of freedom, so under the rule for unstated degrees of freedom it is not sealed. It is recorded here so the reader can judge it. The separate conflict between this standard error and the t in the text is sealed as finding 7.
- H2 and H5 in the results text: t = 1.946 and t = 1.936 with "p < 0.05". The derived two-sided p values are 0.0516 to 0.0517 and 0.0528 to 0.0529; the one-sided values are 0.026. The claim holds only under a one-tailed test, and the paper does not state its tails, so it is not sealed. The Table 4 printed p values for the same two paths are sealed above.
- Table 2 composite reliability and average variance extracted: no kernel mode covers these. Recomputed by hand from the printed loadings (AVE = mean of squared loadings; CR = (sum of loadings)^2 / ((sum of loadings)^2 + sum of (1 - loading^2))), the AVE for self-efficacy is 0.645 against 0.613 printed, for family support 0.704 against 0.623, for friends 0.677 against 0.578, and for significant others 0.663 against 0.602. The CR for hope is 0.894 against 0.840 printed, and for resilience 0.898 against 0.863. Seven of eight CR values printed are lower than the loadings give. These gaps exceed the rounding of three-decimal loadings, but they are not sealed because no kernel check tests them.
- Table 3: the diagonal of the discriminant validity matrix is empty in the source. No kernel mode covers the matrix. The off-diagonal entry for AA with SO (0.834) exceeds the square root of the AVE printed for AA in Table 2 (0.742). This is recorded, not sealed.
- Table 6: the Q2 values reproduce by hand (1 - 218.961/350 = 0.374; 1 - 77.068/150 = 0.486). No kernel mode covers Q2, so this is not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a mismatch between the printed statistics of each path. For the direct paths in Table 4 and the indirect paths in Table 5, the printed beta and standard error give a t value, and the printed p should follow from that t. For H2, H5 and H7 the printed p of .000 is not reachable by any tail or degrees-of-freedom choice. To reproduce .000 (p below 0.0005), H2 would need a standard error of about 0.088, H5 about 0.096, and H7 about 0.061, in place of the printed 0.157, 0.173 and 0.079 (derived from the normal quantile 3.481 for a two-sided p of 0.0005). For H4 to reproduce the printed .061, the standard error would need to be about 0.131, against 0.182 printed (derived from the normal quantile 1.873).

For the text sentences, a printed p below 0.001 requires a two-sided t of at least 3.291 (derived). The printed t values of 1.660 (H6) and 1.807 (H7) fall well short. Substituting the Table 5 standard errors, the implied t values are 9.588 for H6 and 2.671 for H7 (derived). The text's t and the table's standard error therefore describe different statistics for the same paths, and the paper does not say which is correct.

Sensitivity to rounding is small. Half a unit in each printed beta and standard error moves every derived t by less than 0.05, and the resulting p ranges are listed in the checks. Sensitivity to tails is the one choice that moves a result across 0.05: for H2 and H5, a one-tailed test gives p about 0.026, which would support the text's "p < 0.05" but still not the printed .000. Sensitivity to degrees of freedom is negligible for these paths because the sample is 373 (derived df of 369 changes the two-sided p by 0.001 or less in every case reported).

## Falsification Checks & Alternative Explanations

Alternative 1, one-tailed testing. Under a one-tailed test the derived p values are roughly half the two-sided values: H2 0.0251 to 0.0262, H4 0.0881 to 0.0902, H5 0.0259 to 0.0269, H7 0.00353 to 0.00405, and for the text H6 0.0484 to 0.0485. Every sealed printed p still falls outside these one-tailed ranges. The text's H2 and H5 statements are consistent with the one-tailed ranges, which is why they are not sealed.

Alternative 2, degrees of freedom. The paper states no degrees of freedom for PLS bootstrap path statistics. Using degrees of freedom of 369 (sample size minus three predictors minus one, for the outcome equation) moves the two-sided p values by 0.001 or less. Using 5 degrees of freedom moves H2 to 0.107 to 0.110 and H4 to 0.234 to 0.238 (derived), further from the printed values. The sealed findings hold under every choice from 1 degree of freedom to the normal limit, because the printed values lie below the whole range.

Alternative 3, multiple-testing correction. A correction for the seven paths raises p and cannot lower it. Applied to the derived values, seven-fold Bonferroni would move H2 from about 0.051 to about 0.36, which still does not reproduce .000.

Alternative 4, the printed t values are from a different calculation. The printed t values for H1 to H5 agree with beta divided by S.E. within rounding, so that reading is consistent with the direct paths. For H6 and H7 the text and table disagree, and the two sources cannot both be the statistic for one path. The report states both readings and does not choose between them.

Alternative 5, a single mistyped p value. A single mistyped p would not explain the pattern, since H2, H4, H5 and H7 each differ from their own beta and standard error. The text's t values for H2 and H5 agree with the table's beta and S.E.; the text's t values for H6 and H7 do not agree with the table.

Effect on the headline. The significance of H2 and H5 at .05 depends on the tails: about 0.052 two-sided and 0.026 one-sided. The text t values for H6 and H7 give 0.097 and 0.071 two-sided, and 0.048 and 0.035 one-sided. The hypotheses are directional, and the text calls t = 1.946 and t = 1.936 significant at .05, which fits one-tailed testing. The Table 5 standard errors give t values for H6 and H7 that are significant either way. The printed p values therefore do not follow from the statistics beside them, but the printed numbers do not show that any supported hypothesis loses support at .05. The headline impact is recorded as `unclear`.

## Limitations & Scope of Verdict

This verdict covers the printed values in the XML tables and results text only. No raw data, no analysis script and no supplementary file are available, so it cannot be determined whether the printed p values came from a bootstrap with a different resample count or from a different test. The figure was not examined beyond its caption. The PLS bootstrap settings (number of resamples, confidence interval method, and whether the t values are normal or Student) are not stated, and the degrees of freedom used for the path statistics are not stated. The findings are restricted to the listed checks. The composite reliability, average variance and discriminant validity values in Tables 2 and 3 are recorded above but not sealed, because no kernel mode tests them. The verdict does not say which printed value is correct, and it makes no claim about the underlying data. It states only that the printed p values, t values and standard errors cannot all be reproduced together.
