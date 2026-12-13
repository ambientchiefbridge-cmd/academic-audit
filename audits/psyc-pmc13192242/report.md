# Audit Report: Pandemic-related stressors and social resources differentially predict competence and problem behavior trajectories of young children born during the pandemic.

- Work ID: `psyc-pmc13192242`
- Track: `psych-behavior`
- DOI: `10.1093/chidev/aacaf041`
- PMCID: `PMC13192242`
- Journal: Child development

## Target Work & Canonical Source Anchors

The target is a longitudinal cohort study of 407 mother and child pairs drawn from the Phase 1 sample of a Connecticut cohort of children born during the pandemic (N = 1,505). Mothers completed a T1 survey and two later virtual assessments (T2 and T3). The printed mean child age is 15.0 months at T1 (SD = 3.4), 23.4 months at T2 and 38.2 months at T3. The analytic sample has 358 mothers with T3 data, as stated in the text. The article prints five tables and three figures. The canonical source is the JATS XML record for PMC13192242 retrieved by the audit toolchain, anchored by the SHA-256 digest in `source_snapshot.json`. The precheck found one supplement file, which was not analyzed.

Derived quantities used below are the non-participant group (1,505 minus 407 = 1,098, which matches the Table 1 footnote), the two-tailed normal p value for each printed Wald ratio (z = B / SE), and the uncorrected Pearson chi-square for each Table 1 comparison. Each derived value is labeled where it appears.

## Audited Claims & Verbatim Quotes

Three groups of printed statistics were audited. The first is Table 1, whose footnote states that comparisons are between the 407 analytic participants and the non-participants, with the printed statistic given as a chi-square or Fisher value and a p value. The second is Table 3, which prints unstandardized path estimates (B), standard errors (SE) and p values for intercepts and slopes. The third is Table 5, which prints the same statistics for externalizing paths stratified by child sex.

The footnote phrase used as the methods anchor is "Statistical comparisons are between the 407 in the current study", which is the only quoted text in this report. Numeric cells are cited as printed values. The source locators for every check are stored in `proof.json`.

## Deterministic Forensic Verification

Five checks were counted and all five reproduce within rounding bounds. Two checks cover Table 1. For child sex, the 2 by 2 table of study participants (208 boys, 199 girls) against non-participants (595 boys, 503 girls) gives an uncorrected Pearson chi-square of 1.1346 (p = .2868). The printed value is 1.13 with p = .2868. For maternal education, the 2 by 5 table gives chi-square(4) = 12.0377 (p = .0171), against printed 12.04 and p = .0171. The Yates-corrected chi-square for child sex would be 1.014 (p = .314), which does not match, so the printed test is the uncorrected Pearson test. Other categorical rows in Table 1 were also recomputed. Their chi-square values and p values fall within the rounding bounds of the printed values, with the poverty row printed as chi-square 0.01 and p = .9119, consistent with a derived chi-square near 0.012.

Three checks cover Table 3. The internalizing intercept for pandemic-related stressors gives z = 2.8224 and a two-tailed p of .0048 (rounding-bound range .0045 to .0050), against printed .005. The externalizing intercept for pandemic-related stressors gives z = 2.6875 and p = .0072 (range .0066 to .0078), against printed .007. The competence intercept for child sex gives z = 2.5047 and p = .0123 (range .0121 to .0124), against printed .012. The z values are derived from the printed B and SE, since the article does not print test statistics. The bounds were computed by moving B and SE each by half of the last printed digit.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each Wald check: printed B and SE give z, z gives a two-tailed normal p, and that p is compared with the printed value and the .05 threshold. Printed values are B, SE and p from Tables 1, 3 and 5. Derived values are z, the recomputed p, the rounding bounds and the chi-square values. No figure image was read, so no value was taken from a figure.

For the rows that were counted, the rounding bounds are narrow enough that no decision changes. For the boys-only externalizing intercept for prenatal social support in Table 5 (B = 0.558, SE = 0.276, printed p = .050), the derived z is 2.0217 and the two-tailed normal p is .0432 (rounding range .0426 to .0438). The one-tailed p is .0216. Under a normal reference, the printed p would require an SE of about 0.285 with B held at 0.558, or a B of about 0.541 with SE held at 0.276. Neither value lies within the rounding bounds of the printed numbers. This row is reported in the falsification section and is not counted.

## Falsification Checks & Alternative Explanations

For the counted checks, the Table 1 comparison footnote fixes the denominators, and the Table 3 and Table 5 p values use the printed B and SE, so no model specification can change the recomputed p. Table 1 comparisons were also checked against the study-versus-total denominator (N = 1,505), which does not reproduce the printed chi-square values; the footnote's 1,098 denominator is the one that does.

The boys-only row in Table 5 was checked under the alternatives that the paper does not rule out. The article does not state the reference distribution for its Wald tests, and it states that the models used the MLR estimator, under which a normal reference is the usual choice. Under a two-tailed t reference with about 39.6 degrees of freedom, the printed .050 is reproduced. The boys subsample has about 208 children (Table 1), so a df near 40 is not what a path model of this size would normally report, but the paper does not rule out a different df. Under the audit rules, a p matching under a different df the paper does not rule out is not counted. The row therefore appears here as a discrepancy only. The alternative explanations are a different df, a typo in the SE or p, and a different estimator. The paper does not give enough information to distinguish them.

Discrepancies that were seen but not counted:

- Table 3, externalizing intercept for PIMICC: printed p .078. From B = 0.068 and SE = 0.127, z = 0.535 and p = .592. Both values are nonsignificant, so the significance decision is unchanged.
- Table 3, competence slope for prenatal social support: printed p .576. Recomputed p = .505 (z = -0.667). Both values are nonsignificant.
- Table 5, boys, PIMICC intercept: printed p .995. The recomputed p lies between about .32 and .84 across the rounding bounds. Both values are nonsignificant.
- Table 5, girls, infancy social support intercept: printed p .674. Recomputed p = .664 (z = 0.435, range about .660 to .667). Both values are nonsignificant.
- Table 1, child age and maternal age t tests: the non-participant mean and SD are not printed. Under the printed rounding bounds, the Welch statistic for child age lies between about 2.6 and 4.0 (printed 3.45), and for maternal age between about 2.3 and 3.6 (printed -2.68), so neither can be decided. The Results text describes these comparisons against the full T1 sample (N = 1,505), which is a different denominator from the Table 1 footnote.
- Results text, BITSEA rates: the plus-minus values are not defined. The T1 internalizing rate implies a standard error with n near 1,516 to 1,543, and the T2 competence rate implies n near 397 to 402. Neither matches the printed sample sizes, but the definition is not given, so this is not counted.

## Limitations & Scope of Verdict

The verdict covers the five counted checks: two Table 1 contingency tests and three Table 3 Wald tests. Table 1 other rows and Table 5 rows beyond the boys-only intercept were recomputed as consistent, but only the rows listed in `proof.json` are counted. The Table 2 correlations were not recomputed, because the pairwise sample sizes are not printed, and their significance markers cannot be tested. The Table 4 AIC and BIC values were not recomputed, because the log-likelihoods are not printed. The text of the Results section includes model-level statements that depend on the figures, and the path diagrams in Figures 1 to 3 were not used. The supplement, including Table S1 and Table S2, was not analyzed.

The boys-only row in Table 5 is the one place where a printed p does not reproduce under the normal reference. Under the audit rules for alternative df, it is not a counted finding, and the verdict is REPRODUCED_CLEAN for the checks listed. The verdict is limited to the printed values of this article and does not assess the underlying data, the measurement model, or the substantive conclusions.
