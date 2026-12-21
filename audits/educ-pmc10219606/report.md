# Audit Report: Children's peer relationships, well-being, and academic achievement: the mediating role of academic competence

- Work ID: `educ-pmc10219606`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2023.1174127`
- PMCID: `PMC10219606`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc10219606` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10219606&retmode=xml` (SHA-256: `5d4d884965c3cfb18545d70405a94c18da20b44e2a80e8760479183b8d7c489e`)

The target is a 2023 article reporting a cross-sectional survey of 650 Romanian fourth-grade children from seven public schools. It examines peer acceptance and perceived number of friends as predictors of life satisfaction and academic achievement, with perceived academic competence as a mediator. The canonical source is the PMC JATS XML listed above. The article has one table (Table 1, descriptives and zero-order correlations), one figure (Figure 1, a path diagram), and no supplement; the precheck record lists no supplement files.

Printed anchors used here: the sample is 650 children, with 45.7% boys (297 boys, derived from the printed percentage). The per-variable N values in Table 1 are 639, 640, 643, 627, and 623. The degrees of freedom in the printed t statistics equal the Table 1 N minus two for three of the gender comparisons (derived; see Falsification Checks).

## Audited Claims & Verbatim Quotes

The claims checked are the printed gender comparison of life satisfaction, the printed model-fit statistics of the path model, and the printed gender, family-status, and missing-data tests. Sentences were located with `desk.py quote`.

- Gender comparison of life satisfaction: "t (625) = 0.24, p = 0.81".
- Path model fit: "χ 2 (15) = 16.67, p = 0.33, χ 2 /df = 1.11; NFI = 0.97; CFI = 0.99, RMSEA = 0.01, [CI: 0.00; 0.04]".
- Indirect effect of peer acceptance on life satisfaction: "indirect effect estimate = 0.464 (SE = 0.148), 95% CI [0.184, 0.767]".
- Direct paths: "peer acceptance (β = 0.13, p < 0.001)" and "unilateral number of friends (β = 0.13, p < 0.001)".

## Deterministic Forensic Verification

Two checks were sealed as REPRODUCED_CLEAN candidates. chk-1 recomputes the printed t(625) = 0.24 with p = 0.81 (kernel nhst). chk-2 recomputes the printed RMSEA of 0.01 from chi-square 16.67, df 15, and N = 650 (kernel clinical_psych_algebra, sem_cfa_fit_consistency). Both are substantive and distinct statistics.

Precheck picked up three printed t statistics. A manual read of the text added t(621) = -3.18 (the precheck pattern did not parse the minus sign), t(601) = 2.35, and the two chi-square tests. Rows run: 3 precheck t-tests plus 3 manual additions (t(621), t(601), and the chi-square tests), plus 1 RMSEA recomputation. Sealed: 2.

The following printed values were recomputed but not sealed as checks. The derived p-values come from the t distribution with the printed df, two-tailed.

- t(641) = 2.72, p = 0.007: derived p = 0.00671. This rounds to the printed 0.007. The kernel flagged it because its p-interval is built from the rounding of the statistic alone.
- t(621) = -3.18, p = 0.002: derived p = 0.00155. This rounds to the printed 0.002. The same kernel behaviour applies.
- t(601) = 2.35, p = 0.02: derived p = 0.0191. This rounds to the printed 0.02 at two decimals.
- t(598) = 2.98, p = 0.004: derived p = 0.00300. The printed value differs from the derived value in the last printed digit. Both values are below 0.05. This is recorded here and was not sealed as a check.
- chi-square(156) = 156.38, p = 0.47: derived p = 0.4764. The printed 0.47 is the truncated value; rounding would give 0.48.
- chi-square(15) = 16.67, p = 0.33: derived p = 0.3390. The printed 0.33 is the truncated value; rounding would give 0.34. The two chi-square p-values follow the same truncation pattern.

Table 1 gender subgroup means for achievement and competence were not reconciled with the overall means, because the subgroup counts are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a p-value printed to two decimals the half-unit is 0.005, so a row would flag only when the derived and printed values differ by more than 0.01. For chk-1, the derived p is 0.8104 against the printed 0.81, a difference of 0.0004. The kernel p-interval from the rounding of t = 0.24 is [0.8065, 0.8143], which contains 0.81.

For the RMSEA, the printed value 0.01 at two decimals has a rounding bound of [0.005, 0.015). Using the formula with N - 1 in the denominator, the derived RMSEA is 0.0131. Using N, it is 0.0126. Both are inside the bound. Derived here: the RMSEA would reach 0.015 only if the chi-square were about 17.19 with df 15 and N = 650, against the printed 16.67.

The indirect-effect interval is sensitive to the interval method. The printed SE of 0.148 with a normal-theory interval would give [0.174, 0.754] around the estimate 0.464 (derived). The printed interval is [0.184, 0.767]. The printed interval is asymmetric, consistent with the asymmetric method the paper cites.

## Falsification Checks & Alternative Explanations

The degrees of freedom support the reading that the gender comparisons are two-group tests on the Table 1 samples. Life satisfaction has N = 627 in Table 1, and t(625) implies 627 - 2 (derived). Academic competence has N = 643, and t(641) implies 643 - 2. Academic achievement has N = 623, and t(621) implies 623 - 2. All three agree. The paper does not name the test used for these comparisons, and the methods text does not describe the test type, so the t-test reading rests on the df and the Table 1 N values.

For the family-status comparisons, the printed df (601 and 598) would imply N = 603 and N = 600. These N values are not printed elsewhere, so they were not checked against a source.

For the path model, a different sample size changes the RMSEA only slightly. Using N = 623 instead of 650 gives 0.0134 (derived), which still rounds to 0.01. The model used full information maximum likelihood, so the analysed N per equation may differ from 650. The printed RMSEA is consistent with any N between about 600 and 650 (derived).

The asymmetric indirect-effect interval is a candidate alternative explanation for the difference between the printed interval and the normal-theory interval. This explanation is consistent with the method the paper cites. Figure 1 was not read for values, and the path coefficients were not recomputed because the paper prints no standard errors or t statistics for them.

Discrepancies observed and not sealed as checks: the last-digit mismatch in t(598) = 2.98 (printed p 0.004, derived 0.00300), and the two truncated chi-square p-values. The printed truncation pattern appears in two chi-square p-values in the same paper.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two sealed statistics. It states that the printed t(625) and the printed RMSEA agree with their printed inputs at printed precision. It does not evaluate the measures, the sampling, the mediation model, or the causal reading of the path coefficients. The path coefficients and indirect effects were not recomputed. Figure 1 was not read, and no value was taken from it. The GRIM-type checks on Table 1 means were not run, because the per-variable N values are large and the subgroup counts are not printed. No supplement exists in the precheck record. All derived values in this report come from the printed statistics and df, and each is marked as derived where it appears.
