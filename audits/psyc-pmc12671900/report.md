# Audit Report: The Effects of Ethnic Identity on Discrimination and Depression and Anxiety in a Sample of Arab American Adults.

- Work ID: `psyc-pmc12671900`
- Track: `psych-behavior`
- DOI: `10.1002/jcop.70068`
- PMCID: `PMC12671900`
- Journal: Journal of community psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12671900` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12671900&retmode=xml` (SHA-256: `d663b9523d4e17edc266e83c6723db7a77c1e3f1bf8fcf012e758b877c084e3c`)

The target study is a cross-sectional convenience survey of 286 Arab American adults in southeast Michigan, fielded between May and September 2019 in twelve community settings. The paper tests whether ethnic identity moderates the association between perceived discrimination and a latent depression and anxiety factor built from the four PHQ-4 items, and whether that moderation differs by sex. The cached JATS record lists receipt on 2024-02-07, acceptance on 2025-11-19, and publication on 2025-12-02. The record contains four tables and one figure. The figure is the standardized structural model and its image was not read. The supplementary material was not parsed, so Table 5 and the Johnson-Neyman plots were not examined.

## Audited Claims & Verbatim Quotes

The two checks that were counted concern the reported significance tests in the results. The first is the model fit test for the multiple group moderated moderation model, quoted from the cached XML:

> "( χ 2 = 25.70, df = 20, p = 0.18, RMSEA = 0.045, SRMR = 0.021, CFI = 0.994, TLI = 0.989)"

The second is the Wald test of constraint for the female-group interaction:

> "( χ 2 = 4.25, p = 0.039, df = 1)"

The manuscript also reports, in the text of section 3.1.1 and Table 4, the coefficient-level values for the interaction term in each group. Those values were recomputed as discrepancy rows and are described below. The sentence stating that the Wald tests of constraint were conducted is quoted in the falsification fields of the two sealed checks.

## Deterministic Forensic Verification

Values in this section are printed unless marked as derived. Derived values were computed by the audit from printed values with the chi-square and normal survival functions at the printed precision. No value was read off a figure image.

Significance rows run: twelve. Confidence-interval containment rows run: three (Table 4, total, female, and male rows). Count-sum rows run: nine (every block of Table 2). Other rows run: one RMSEA recomputation and one correlation-matrix positive-semidefinite test. Checks sealed: two (chk-1 and chk-2).

Sealed. The model fit chi-square of 25.70 with 20 degrees of freedom gives p = 0.1760 derived (0.1758 to 0.1761 across the printed rounding of the statistic), which matches the printed p = 0.18 at two decimals. The Wald chi-square of 4.25 with 1 degree of freedom gives p = 0.03925 derived (0.03914 to 0.03937), which matches the printed p = 0.039 at three decimals. The two checks use different printed statistics, so they count as two checks.

Not counted, significance mismatches that leave the decision unchanged. Table 4 prints p = 0.022 for the total-sample Wald chi-square of 4.97. The derived p is 0.0258 (0.0257 to 0.0259). Table 4 prints p = 0.144 for the male-group Wald chi-square of 1.90. The derived p is 0.168 (0.1675 to 0.1686). Table 4 prints p = 0.035 for the female coefficient, while the text reports p = 0.039 for the Wald test of the same interaction. A normal-theory p of 0.035 corresponds to a chi-square of 4.45, not 4.25. None of these changes a decision at 0.05.

Near a threshold. The male-group simple slope at the mean of ethnic identity is printed as t = 2.13, p = 0.04. The derived normal-theory p is 0.033, and the derived p under a t distribution with 100 degrees of freedom is 0.036. The degrees of freedom are not stated, so this row was not counted. The male-group slope at one standard deviation below the mean is printed as t = 1.87, p = 0.06, with a derived normal p of 0.061. The female simple slopes (t = 3.96, 2.62, and 0.27) reproduce at the printed precision under a normal approximation. Those rows were run and are listed in the inventory, not sealed.

Count sums in Table 2. Seven of nine blocks reconcile: sex (286), religion (281), nation of ancestry (286), immigration status (284), age (281), employment (280), and language (271). Two do not. The education block's category counts (16, 54, 74, 89, and 29) sum to 262 against a printed N of 279, a difference of 17. The income block's counts (78, 89, 66, and 38) sum to 271 against a printed N of 273, a difference of 2. The printed percentages in Table 2 are weighted, and they do not reproduce from the unweighted counts (for example, 176 of 286 is 61.5 percent, printed as 64.7 weighted). The count reconciliation is therefore not counted. The discrepancies are recorded here and in the inventory.

Table 1. The three-variable correlation matrix (discrimination and ethnic identity r = -0.026; discrimination and symptoms r = 0.24; ethnic identity and symptoms r = -0.12) has a derived determinant of 0.929, which is positive. The matrix is positive semidefinite. No test statistic or interval is printed, so this row is not a check.

Table 3 model fit. The moderation model's chi-square of 9.73 with 10 degrees of freedom gives a derived p of 0.464. Table 3 prints a threshold of p greater than 0.05 rather than a p value, so no comparison was made and no check was counted. The root mean square error of approximation printed for the multiple group model is 0.045. With chi-square 25.70 and df 20, the formula sqrt((chi-square minus df) divided by (df times (N minus 1))) gives 0.0316 at N = 286, 0.0328 at N = 266 (the sample after 20 missing), 0.0404 at N = 176 (female), and 0.0511 at N = 110 (male). A value of 0.045 is reproduced only at N of about 141 or 142. The N used is not disclosed, so this row is recorded but not counted.

Table 4 confidence intervals. The printed coefficient for the interaction term (B = -0.001) lies inside the printed 95 percent interval in all three rows. Because the coefficient is printed to three decimals, the rounding bounds are wider than the coefficient, so the Wald statistic and interval cannot be recomputed from the printed standard errors. Containment is not substantive.

Table 3 female-group cell. The entry printed as 11783 cannot be parsed. If it is read as 11.78, the group chi-square values (11.78 and 13.92) sum to 25.70, the printed total. This reading is not counted.

Sibling and text-table comparisons. The text gives age bands of 30 to 44, 45 to 59, and 60 and older. Table 2 gives 30 to 45, 46 to 64, and 65 and older. The text gives 64 percent female, and Table 2 gives 64.7 percent. The text gives discrimination as ranging from 1 to 5.3 in the methods, and Table 1 gives a range of 1 to 6. The text describes the female-group discrimination coefficient (B = 0.016) as negatively associated, while the printed coefficient is positive. These wording and labeling differences are recorded and not counted.

Rows run: 12 significance rows, 3 containment rows, 9 count-sum rows, 1 RMSEA row, 1 correlation row, and 6 simple-slope rows included in the significance count. Rows sealed: 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the paths the paper tests: discrimination to the latent depression and anxiety factor, ethnic identity, and the discrimination by ethnic identity interaction, with sex as the grouping variable. It does not show estimated values.

Sensitivity of the two sealed checks. Across the printed rounding of the statistics, the derived p values stay within the printed rounding of their p values. A chi-square of 25.70 with 19 or 21 degrees of freedom would give derived p values of 0.139 or 0.218. Of the three values, only df = 20 reproduces the printed 0.18, so the sealed fit check depends on the stated degrees of freedom. For the Wald check, df = 1 is the only value consistent with a single constraint.

Counterfactual values for the unreproduced rows. For the total-sample Wald statistic to give the printed p = 0.022, the chi-square would need to be about 5.25 (derived). For the male-group Wald statistic to give the printed p = 0.144, it would need to be about 2.13 (derived). For the female coefficient p of 0.035 to correspond to a Wald test, the chi-square would need to be about 4.45 (derived), against the printed 4.25. These values are stated so that the orchestrator can see the size of each gap. They do not establish which number is correct.

Substantive reading of the sex comparison. The paper reports a significant Wald statistic in the female group and a non-significant one in the male group. The printed model fit for the multiple group model (chi-square 25.70, df 20) is reported without a constrained versus free chi-square difference, so the printed values do not, by themselves, test whether the interaction differs between groups. This is a description of what the printed numbers can and cannot show. The audit did not run that test because the constrained model is not printed.

## Falsification Checks & Alternative Explanations

Alternative degrees of freedom. The sealed model fit check is the only checked row where the degrees of freedom could plausibly differ. Under df = 19 or 21 the derived p would not round to 0.18, so df = 20 is the value consistent with the printed p.

Alternative denominators for the count sums. The education and income shortfalls could arise if some respondents were missing that category, if the printed N uses a different denominator, or if weights were applied to counts. The paper declares no exclusion for these blocks, and none of the alternatives was printed. The shortfall therefore remains in the printed record and is recorded as a discrepancy.

Alternative sample sizes for the RMSEA. Using the sex-specific sample sizes, the sample after missing data, or the total sample does not reproduce 0.045. The fit index may have been computed with an N that the paper does not print, or with a different formula. The audit does not assert which.

Alternative tests for the Table 4 p values. The female coefficient p (0.035) and the Wald p (0.039) are consistent with two different tests of the same parameter. A z test and a Wald test of constraint give slightly different p values for one parameter when the standard error is estimated with different methods. That explanation is consistent with the printed numbers but is not confirmed, so the discrepancy is recorded, not counted.

Alternative explanation for the male simple slope at the mean. The printed p of 0.04 is reproduced under a t distribution with about 100 degrees of freedom. A normal approximation gives 0.03. Degrees of freedom are not printed, so the match cannot be fixed.

Alternative reading of the sign. The sentence describing the female discrimination coefficient as negatively associated may refer to the sign of a conditional effect at low ethnic identity, not the printed coefficient. The printed coefficient is positive. Neither reading is confirmed by the text.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the two sealed checks: the model fit chi-square p value and the female-group Wald p value. Those checks use the printed statistics and degrees of freedom from the cached XML, and they do not test the sample, the measurement, the causal interpretation, or the sex comparison.

Parts of the paper were not examined. The supplementary material was not parsed, and it contains Table 5 and the Johnson-Neyman plots. Figure 1 was not read as an image. The raw survey data were not available, so no value could be regenerated from microdata. Table 4 is garbled in the cached XML, so the column mapping was inferred from the footnote order and the header labels, and that inference is a limitation of the audit.

Discrepancies not counted are listed in the sections above. Several of them are count-sum and p value differences that the rules for this audit do not treat as substantive checks. They are recorded so that a reviewer can judge them. The count-sum shortfalls in Table 2 for education (17) and income (2) are the discrepancies most likely to be read as findings by a reviewer, and the audit's reading that they are not counted rests on the printed percentages being weighted and not reproducible from the counts.

The verdict makes no statement about the study's conclusions, its theory, or the adequacy of its design. It describes only what the printed numbers reproduce.
