# Audit Report: Linking teacher caring to perceived course-related learning gains: the sequential mediating roles of academic self-efficacy and learning engagement

- Work ID: `educ-pmc13422389`
- Track: `education`
- DOI: `10.3389/fpsyg.2026.1901610`
- PMCID: `PMC13422389`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13422389, retrieved with the SHA-256 recorded in `source_snapshot.json`. The paper reports a cross-sectional, anonymous online questionnaire study of Chinese undergraduate students, conducted between April and May 2026. Printed dates are received 2026-06-06, accepted 2026-06-22, and published 2026-07-16. Of 632 returned questionnaires, 562 were retained (88.9%). The paper prints eleven tables and two figures, and precheck located two supplement files that were not read in this audit.

The analysis is a composite-score path model estimated by ordinary least squares, with bootstrap indirect effects, and a four-factor confirmatory factor analysis run as a measurement diagnostic. Precheck recorded no retraction, expression of concern or prior-scrutiny notice. Its zero for retracted references is not a completed check, because the citation lookup returned HTTP 429 and no references were checked.

## Audited Claims & Verbatim Quotes

Quote 1, the valid-sample composition (Methods 3.1): "Of the 562 valid responses, 318 participants (56.6%) were female and 244 (43.4%) were male." Quote 2, the year-of-study counts (Methods 3.1): "159 were first-year students (28.3%), 175 were second-year students (31.1%), 147 were third-year students (26.2%), and 81 were fourth-year students (14.4%)." Quote 3, the major categories (Methods 3.1): "194 students (34.5%) were in humanities and social sciences, 190 (33.8%) in science and engineering, 109 (19.4%) in business and management, and 69 (12.3%) in education and other fields." Quote 4, the region counts (Methods 3.1): "265 students (47.2%) were from central China and 297 (52.8%) were from eastern China." Quote 5, the sequential path (Results 4.7): "The sequential indirect association from teacher caring to perceived course-related learning gains, mediated first by academic self-efficacy and then by learning engagement, was 0.040 (95% CI [0.026, 0.057])." The locators for the four demographic quotes are stored in `proof.json`.

## Deterministic Forensic Verification

Rows run and sealed. Four text-printed demographic blocks were run as count-sum reconciliations: gender, year of study, major category and region. Each block sums to the valid N of 562, and each printed percentage reproduces at one decimal. These four checks are the only sealed checks. The sample-flow arithmetic, the factor-model fit ratios, the R-squared identities and the mediation products were recomputed by hand and are listed below. None of them was sealed, because no kernel mode matches them directly.

Sample flow. The initial 632 less 70 excluded responses equals the valid 562. The five exclusion categories (16, 14, 14, 14 and 12) sum to 70. The printed retention rate of 88.9% equals 562 divided by 632 (derived). Table 1 prints no percentages, so the flow was not sealed as a conservation check.

Power assumption. The printed sequential assumption of 0.0034 equals the product of the three assumed component paths, 0.15 times 0.15 times 0.15 = 0.003375 (derived), which rounds to 0.0034. The printed minimum N of about 540 is a Monte Carlo result that cannot be recomputed from the text.

CFA fit. The four-factor model chi-square of 875.754 on 489 degrees of freedom gives a ratio of 1.791, matching the printed value (derived). The printed RMSEA of 0.038 reproduces: sqrt((875.754 - 489) / (489 x 561)) = 0.0375, which rounds to 0.038 (derived). The common-method model gives a ratio of 867.793 / 488 = 1.778 (derived, not printed) and an RMSEA of 0.0373, which rounds to 0.037 and matches the printed value. The printed delta CFI of 0.001 equals 0.954 minus 0.953. The degrees of freedom for the four-factor model (489) are consistent with 33 indicators under a marker-variable parameterization (derived, 33 x 34 / 2 = 561 moments less 72 free parameters).

Bartlett tests. The Bartlett df of 528 equals 33 x 32 / 2, and the df of 36 for the nine learning-engagement items equals 9 x 8 / 2. The first eigenvalue of 4.796 for those nine items is 53.3% of nine (derived), matching the printed share.

R-squared identities. In a standardized regression, R-squared equals the sum of each beta times its zero-order correlation. For M1, 0.357 squared is 0.127, matching the printed value. For M2, 0.333 times 0.450 plus 0.327 times 0.446 is 0.296, matching. For M3, 0.177 times 0.415 plus 0.233 times 0.450 plus 0.346 times 0.529 is 0.361, matching the printed 0.361 and the 36.1% in the text. For the total model, 0.415 squared is 0.172, against a printed 0.173; the printed value is reached only at the upper corner of the rounding interval (0.4155 squared is 0.1726), so this is recorded as within rounding and not as a discrepancy.

Mediation products. The self-efficacy indirect effect is 0.357 times 0.233 = 0.0832, matching the printed 0.083. The sequential indirect effect is 0.357 times 0.327 times 0.346 = 0.0404, matching the printed 0.040. The learning-engagement indirect effect is 0.333 times 0.346 = 0.1152, which sits at the upper edge of the rounding interval for the printed 0.116. The printed total indirect effect of 0.239 equals the sum of the three printed indirect effects. The direct effect of 0.177 plus 0.239 gives 0.416, and the printed total of 0.415 is within rounding of that sum. The bootstrap intervals cannot be recomputed without the raw data.

Discrepancy I did not count. The common-method model reports 488 degrees of freedom, one fewer than the four-factor model (489). A method factor that loads on all 33 indicators would ordinarily remove about 33 degrees of freedom, and a model of that kind would sit near 456. The paper does not state whether the method-factor loadings are constrained, so the printed df cannot be reconciled from the text. I did not count this, and it is recorded as an unresolved specification question for the authors.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the JATS source, through the four sealed demographic checks, to the verdict. Printed values are the 632, 70, 562, 88.9%, every demographic count and percentage, the chi-square and df values in Table 6 and Table 7, the RMSEA and delta CFI values, every standardized coefficient and R-squared in Table 8, and every bootstrap point estimate in Table 9. Derived values are the R-squared sums, the mediation products, the RMSEA recomputations, the ratio of 867.793 to 488, and the moment count for the CFA. No value was read off a figure image.

Sensitivity. If the common-method model had 456 degrees of freedom instead of 488, its RMSEA would be larger, roughly 0.04 under the same chi-square, and the conclusion of negligible common-method change would need to be re-examined. That is a hypothetical on an unstated specification, and no sealed check depends on it. At the lower rounding bounds (0.3325 times 0.3455) the product is 0.1149, which rounds to 0.115 rather than the printed 0.116; the printed value therefore depends on the upper part of the rounding interval.

## Falsification Checks & Alternative Explanations

Reverse or non-sequential orderings. The paper acknowledges that its cross-sectional design cannot establish the temporal order of teacher caring, self-efficacy, engagement and gains. The reported indirect effects are consistent with the stated order, but the same arithmetic would be produced by other orderings of the three mediators, and this report does not test those orderings.

Common-method variance. Harman's single-factor test gives 32.05%, and the common-method-factor CFA changes CFI by 0.001. Both results are reported in the paper and reproduce arithmetically. Because all variables are self-reported, these diagnostics cannot exclude method variance, as the paper also states. The unresolved degrees-of-freedom question in the previous section bears on how much weight the common-method comparison can carry.

Composite scores versus latent variables. Structural paths use standardized composite scores and OLS rather than a latent-variable SEM. The R-squared identities above therefore verify internal arithmetic of the composite model, not the measurement model. The paper states this limitation.

Control variables. The robustness model in Tables 10 and 11 keeps the focal paths similar to the baseline model. Its coefficients were not recomputed beyond the bootstrap point-estimate sums, because the covariate-adjusted standard errors are not printed.

## Limitations & Scope of Verdict

This verdict covers the printed sample-composition blocks in Methods 3.1 and the printed text and tables as read from the JATS source. It does not cover the raw survey data, which the paper does not provide; the bootstrap intervals, the reliability and HTMT values, and the loading matrix therefore remain untested. The two supplement files were not read, and the two figures were not used. Citation lookups returned HTTP 429, so the 59 reference DOIs were not checked.

The verdict is REPRODUCED_CLEAN with four sealed checks. Those checks recompute printed counts and percentages from text-printed demographic blocks. They do not establish that the survey was conducted as described, that the measurement model is adequate, or that the mediation results are valid. The common-method degrees-of-freedom question, the composite-score specification and the cross-sectional design are disclosed above. Resolving the degrees-of-freedom question would require the authors' model syntax.
