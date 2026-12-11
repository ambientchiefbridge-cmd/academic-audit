# Audit Report: User Intentions to Use ChatGPT for Self-Diagnosis and Health-Related Purposes: Cross-sectional Survey Study

- Work ID: `psyc-pmc10233444`
- Track: `psych-behavior`
- DOI: `10.2196/47564`
- PMCID: `PMC10233444`
- Journal: JMIR Human Factors (2023)

## Target Work & Canonical Source Anchors

The audited article is a cross-sectional online survey of 607 individuals who used ChatGPT at least once per month, collected in February 2023. The Results section states that 607 individuals participated (printed). The analysis combined descriptive statistics for four-point Likert items with a partial least squares structural equation model (PLS-SEM) that tests three paths: performance expectancy to decision-making, risk-reward appraisal to decision-making, and decision-making to the intention-to-use construct. The paper reports standardized path coefficients, bootstrap standard errors, t values, 95 percent intervals, and the explained variance of the two endogenous constructs.

The canonical source is the PMC JATS XML record for PMC10233444. The cached copy was fetched from the NCBI efetch endpoint, and its SHA-256 hash is recorded in the source snapshot for this bundle. All quotations below were resolved against that cached file with the desk quote tool, so every quoted string appears verbatim in the article body, abstract, or table markup. Table 3 of the article holds the direct, indirect, and total effects, and it is cited through its table-wrap element rather than through prose.

## Audited Claims & Verbatim Quotes

The audit examined five claims that can be recomputed from printed numbers. The first claim concerns sample size and the proportion willing to use the tool. The abstract and Results state: "Most respondents were willing to use ChatGPT for self-diagnosis (n=476, 78.4%)." The Results also state: "A total of 607 individuals participated in the study, providing comprehensive responses to the questionnaire."

The second through fourth claims concern the structural paths. The Results report: "significant positive association between performance expectancy and decision-making (β=.547, t =14.715) and between risk-reward appraisal and decision-making (β=.245, t =5.850)." For the decision-making to intention path the Results report "(β=.565, t =16.928)". The indirect effects are reported as "mediated by decision-making (β=.309, t =10.911)" and "via decision-making (β=.138, t =5.191)".

The fifth claim concerns explained variance. The Results state: "When adjusting for the number of predictors in the model, the R 2 values were 52.2% for decision-making and 37.9% for the intent to use ChatGPT for self-diagnosis." The unadjusted values, 52.4 percent and 38.1 percent, appear in the same section.

## Deterministic Forensic Verification

Each path was checked with the regression consistency verifier using the printed beta, the printed standard error, the printed 95 percent interval, and the printed sample size of 607. The verifier computes the implied interval from beta and standard error with a t critical value at 606 residual degrees of freedom and compares it with the printed interval. All five paths passed. The largest discrepancy between the implied and printed interval bounds was 0.0025, at the upper bound of the risk-reward path. The printed intervals for the decision-making to intention path and the indirect paths are bootstrap percentile intervals and need not be symmetric, which accounts for the small residuals.

Values in this section are classified as follows. Printed values are beta, standard error, t, interval bounds, the sample size, and the reported percentages. Derived values are the ratios beta divided by standard error, the products of direct paths, the adjusted R-squared values, and the sample proportion. No value was read from a figure.

The sample proportion 476 divided by 607 is 78.42 percent, which rounds to the printed 78.4 percent. The printed t values were compared with beta divided by SE. At the printed values these ratios are 14.784 (printed 14.715), 5.833 (printed 5.850), 17.121 (printed 16.928), 11.036 (printed 10.911), and 5.308 (printed 5.191). Allowing each printed beta and SE to vary by half of its last printed digit, the ratio ranges are 14.573 to 15.000, 5.753 to 5.916, 16.851 to 17.400, 10.825 to 11.255, and 5.189 to 5.431. Every printed t value falls inside its range.

The indirect effects equal the products of their direct paths within rounding. Performance expectancy times decision-making to intention gives 0.547 times 0.565, which is 0.30905 and rounds to the printed 0.309. Risk-reward appraisal times the same path gives 0.245 times 0.565, which is 0.13843 and rounds to the printed 0.138.

The adjusted R-squared values use the standard adjustment, one minus (1 minus R squared) times (n minus 1) divided by (n minus k minus 1), with n equal to 607. For decision-making, which has two predictors in Table 3, the adjusted value is 52.24 percent, with a rounding range of 52.19 to 52.29 percent, which reproduces the printed 52.2 percent. For the intention construct, which has one direct predictor in Table 3, the adjusted value is 38.00 percent, with a rounding range of 37.95 to 38.05 percent. The printed 37.9 percent is reproduced only when the unrounded R squared lies between 0.3805 and 0.38052, the lower edge of its rounding interval. This value was not counted as a clean check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three-stage path used in the verification: the canonical source, the regression checks, and the final comparison. Each arrow corresponds to a set of printed numbers that were recomputed. The mechanism is arithmetic. If the printed beta or standard error were different, the implied t value or interval would move in proportion, and the rounding corners show how far the printed values can move before a check would fail.

For the intention construct, the sensitivity of the adjusted R squared to the number of predictors matters. With one predictor, the printed 37.9 percent requires an unrounded R squared at the bottom of its interval. With two predictors, the printed value is reproduced across most of the interval, from 0.38055 to 0.3815. Table 3 lists only the decision-making to intention path as a direct effect into that construct, so the one-predictor reading matches the described model, and the borderline result is reported here rather than counted.

The two-indicator decision-making construct was also checked for internal consistency. For a construct with two indicators, the average variance extracted and the composite reliability jointly constrain the loadings. At the printed central values, 0.751 and 0.858, no pair of real loadings satisfies both constraints, because the implied squared sum of loadings (3.009) exceeds four times the AVE (3.004). Across the rounding corners, 134 of 441 grid points are feasible, so the printed pair is consistent only in part of its rounding range. The reported Cronbach alpha of .668 implies an inter-item correlation of about .50, whereas the loadings implied by the composite reliability imply a product near .75 at the central values. These two readings are not counted as defects, because the paper does not report the item correlation matrix and PLS loadings need not reproduce alpha exactly.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for each mismatch is rounding, and each path check was run over its rounding corners before a verdict was assigned. A second alternative is that bootstrap percentile intervals are asymmetric, so a normal-approximation check could disagree with a printed interval. The observed interval discrepancies are at most 0.0025, which is inside the verifier tolerance of 0.03, so this explanation accounts for the small asymmetries without requiring any further assumption.

A third alternative is a reporting convention in which the printed t value uses the bootstrap standard error rather than the rounded standard error printed in Table 3. Under that convention the printed t values remain reachable within rounding, so the convention does not alter any verdict. A fourth alternative is that the adjusted R squared uses a different degrees-of-freedom convention for PLS. The paper does not state its adjustment formula, so the standard formula was applied and the result was reported as derived. The borderline result for the intention construct is the only value whose status depends on this choice, and it was not counted.

The methods statement that the analysis proceeded in two stages was used to anchor the falsification fields for every path check. The sentence reads: "The PLS-SEM analysis in our study was conducted in 2 stages: the assessment of the measurement model and the evaluation of the structural model." The reliability values described in the Results were examined as a separate observation and not counted toward the verdict.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency between the printed numbers and the printed statistics. It does not assess the validity of the survey instrument, the sampling frame, the choice of PLS-SEM over covariance-based methods, or the substantive conclusions about self-diagnosis. Raw response data were not available in the cache, so the descriptive means and standard deviations in Table 2 were not recomputed, and the kurtosis values were not tested. The Cronbach alpha, composite reliability, and AVE values were examined only for their mutual feasibility, because the item correlation matrix is not printed.

The adjusted R squared values rely on the standard formula and on the printed predictor counts. Figure 2 was not used for any value. The verdict of REPRODUCED_CLEAN rests on five regression path checks, the sample proportion, the mediation products, and the adjusted R squared for decision-making, which together exceed the minimum of two substantive verified checks. The borderline intention-construct adjusted R squared and the two-indicator reliability pair are reported as open observations for review, and they do not change the verdict under the rules applied here.
