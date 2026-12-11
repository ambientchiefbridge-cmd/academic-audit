# Audit Report: The AI Revolution in Virtual Try-Ons: A Means-End Chain Model Perspective.

- Work ID: `psyc-pmc13404438`
- Track: `psyc-behavior`
- DOI: `10.3390/bs16071070`
- PMCID: `PMC13404438`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The target is a 2026 empirical article in Behavioral sciences (Basel). The canonical source is the PMC JATS XML record `pmc_pmc13404438` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13404438&retmode=xml` with SHA-256 `53d8232528fae8a97e62cc5abb306165556b0d0c01cb1482d5224a35249638c7`.

The study reports an online survey of U.S. online apparel shoppers. The sample is printed as n = 509 in Section 4.1, and Table 3 prints N 509 in its fit statistics. The article tests a structural model linking perceived quality of AI virtual try-ons to value equity, satisfaction, and loyalty, and it adds moderation tests for two variables, clothing in relation to self as structure and concern for physical appearance. This audit covers only the two two-way ANOVA moderation statements in Section 5.5, which print an F statistic, degrees of freedom, and a p-value, and the two multigroup chi-square difference tests printed in Table 4. Two chi-square over df fit ratios, printed in Section 5.3 and Section 5.5, were also recomputed as a consistency check.

## Audited Claims & Verbatim Quotes

Claim A (moderation of value equity to satisfaction by clothing in relation to self as structure). The verbatim source text is: "interaction between clothing in relation to self as structure and value equity on satisfaction , F (1, 505) = 10.59, p = 0.059. Clothing in relation to self as structure did not moderate the link between value". The surrounding text states that there was not a significant interaction.

Claim B (moderation by concern for physical appearance). The verbatim source text is: "significant interaction between concern for physical appearance and value equity on satisfaction , F (1, 505) = 33.09, p = 0.11. Concern for physical appearance did not moderate the link between value". The surrounding text states that there was not a significant interaction.

Method statements. The moderation tests are described as: "To examine the moderating effect of clothing in relation to self as structure , a two-way ANOVA was performed as well." and "Furthermore, a two-way ANOVA was performed. Value equity (scale/continuous variables) was dichotomized using a median split at 4.75." The sample is described as: "Data were collected from U.S. online apparel shoppers ( n = 509) using a consumer panel via an online self-administered survey."

Claim C and D (multigroup chi-square difference tests). The source reads "groups were significantly different for the relationship between value equity and satisfaction (Δ χ 2 = 4.98, Δ df = 1, p = 0.026)" and "were not significantly different for the relationship between value equity and satisfaction (Δ χ 2 = 2.28, Δ df = 1, p = 0.131)."

## Deterministic Forensic Verification

Four `nhst` checks were run. The two ANOVA checks returned `DECISION_P_MISMATCH`. The two chi-square checks returned `REPRODUCED_CLEAN`.

Check chk-1 uses F(1, 505) = 10.59 with printed p = 0.059. The recomputed upper-tail p is 0.00121. Across the rounding band of the printed F, [10.585, 10.595], the recomputed p lies between 0.0012100 and 0.0012164. The printed text treats the result as non-significant at alpha 0.05, and the recomputed value falls below 0.05.

Check chk-2 uses F(1, 505) = 33.09 with printed p = 0.11. The recomputed upper-tail p is about 1.5 x 10^-8, with rounding band 1.52 x 10^-8 to 1.53 x 10^-8. The printed text again treats the result as non-significant, and the recomputed value is far below 0.05.

Check chk-3 uses chi-square(1) = 4.98 with printed p = 0.026. The recomputed p is 0.02564, with a band of 0.02557 to 0.02572 for the statistic rounded to two decimals. The printed value is consistent at three decimals.

Check chk-4 uses chi-square(1) = 2.28 with printed p = 0.131. The recomputed p is 0.13105, with a band of 0.13063 to 0.13148. The printed value is consistent at three decimals.

Two additional ratios were recomputed by hand from printed values, not by a registered check. The CFA chi-square 3545.56 over 1767 df gives 2.0065, which rounds to the printed 2.01. The structural chi-square 3875.04 over 1785 df gives 2.1709, which rounds to the printed 2.17. Both match.

Derived values: the denominator df of 505 equals N minus 4, or 509 minus 4. This matches a 2 by 2 between-subjects ANOVA with no covariates, so the printed df are consistent with the printed sample size. The two-tailed t equivalents of the F statistics, computed as the square root of F, are 3.25 for F = 10.59 and 5.75 for F = 33.09. No values were read from any figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed F statistic and degrees of freedom to the recomputed p-value, and from that p-value to the significance decision. The mismatch can only be resolved by changing one of the printed values, or by identifying a different test that produced the printed p-value. The article does not identify a different test for these two statements.

Counterfactual values were computed with the F distribution at (1, 505) degrees of freedom. For the printed p of 0.059 to hold with these degrees of freedom, the F statistic would need to be about 3.58, with a band of 3.57 to 3.60 for p in [0.0585, 0.0595]. The printed F of 10.59 is about 2.96 times that value. For the printed p of 0.11, the F statistic would need to be about 2.56, with a band of 2.49 to 2.64 for p in [0.105, 0.115]. The printed F of 33.09 is about 13 times that value. Both counterfactual values are single-model calculations and do not identify which printed number is in error.

Sensitivity to rounding is small. Across the printed rounding bands, the recomputed p-values for both ANOVA statements remain on the same side of 0.05 as the recomputed point values, so rounding of the printed F statistics does not account for the mismatch. The 0.05 critical value for F(1, 505) computed for this audit is 3.86, and both printed F statistics exceed it.

## Falsification Checks & Alternative Explanations

The required falsification fields for `DECISION_P_MISMATCH` were recorded for chk-1 and chk-2. For each, `model_adjustment_checked` is true because the methods text describes two dichotomized predictors and no covariates, and the printed df2 of 505 matches the unadjusted design. `tailedness_verified` is true because an F test with one numerator degree of freedom is equivalent to a two-tailed t test on the square root of F, and the two-tailed equivalence yields the same p-value as the upper-tail computation. A one-tailed reading would halve the recomputed p, and the value would still be about 0.0006, far below the printed 0.059. The methods quote field records the sentences that introduce each two-way ANOVA.

Alternative explanations were considered. First, the printed p-values could come from a different model, such as a model with covariates, a bootstrap, or a Wald test within the structural model. The article does not state such a test for these two statements, and a covariate-adjusted model would print a smaller df2, which is not what is printed. Second, the F statistics could be transcription errors. This audit cannot determine that, because the raw survey data are not available. Third, the mismatch could reflect a reporting shorthand for a different contrast. Nothing in the text supports that reading. The two chi-square difference tests in Table 4 are internally consistent with their printed p-values, which indicates that the mismatch is specific to the two ANOVA statements rather than to every test in the article.

## Limitations & Scope of Verdict

The verdict is `FINDING_CONFIRMED` and is provisional. It rests on the internal consistency of printed values: a printed F statistic, printed degrees of freedom, a printed p-value, and the text's significance statement. It does not rest on the raw survey data, which are not available to this audit, so the F statistics were not recomputed from data.

Printed values used: F and df for both ANOVA statements, the chi-square statistics and p-values in Table 4 and the Section 5.5 text, the sample size n = 509, and the CFA and structural chi-square and df values. Derived values: recomputed p-values, rounding bands, counterfactual F values, the critical F value, the t equivalents, and the N minus 4 df check. No values were read off figure images.

Not counted: the structural model t-values and significance markers in Table 3 were not recomputed as checks, and the H3 and H4 entries were not evaluated for significance. The ANOVA p-value of 0.11 for H9 and the Table 4 chi-square p-value of 0.131 for H9 describe different tests and are not compared with each other. No other discrepancy was observed in the printed values that were checked.

The verdict does not state why the printed p-values differ from the recomputed values, and it does not characterize the authors' intent. The verdict is limited to the consistency of the printed numbers and the statements in the text.
