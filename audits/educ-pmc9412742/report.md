# Audit Report: The relationship between childhood trauma and post-traumatic growth among college students: The role of acceptance and positive reappraisal

- Work ID: `educ-pmc9412742`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.921362`
- PMCID: `PMC9412742`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9412742` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9412742&retmode=xml` (SHA-256: `0abd2249986979649957af56e3fedb24e18f2d23a6435e2abf56829de4192220`)

The article reports a cross-sectional survey of 1,028 college students in six Chinese cities, collected from April to June 2019 with paper questionnaires. It measures childhood trauma, the cognitive emotion regulation strategies of acceptance and positive reappraisal, and post-traumatic growth. The reported analyses are a bivariate correlation matrix (Table 2), a hierarchical regression (Table 3), a bootstrap mediation model (Tables 4 and 5, with Figure 1) and a moderated mediation model (Table 6, with Figure 2). The audit covers the cached JATS XML text and tables only. The publisher PDF and any supplementary material were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the sample composition, the correlations among the four study variables, the hierarchical regression, the mediation paths and indirect effect, and the moderated mediation estimates. The sample sentence reads "we gathered 1,028 college students. Among them, 384 (37.4%) were male students and 644 (62.6%) were female students; 314 (30.5%) were only-children and 714 (69.5%) had siblings." The correlation paragraph reads "the total score of childhood trauma was negatively correlated with acceptance ( r = -0.16, p < 0.01), positive reappraisal ( r = -0.16, p < 0.01) and post-traumatic growth ( r = -0.17, p < 0.01)." The matching Table 2 row prints "Total score of childhood traumatic experience -0.16 ** -0.016 ** 1". The Table 2 footnote reads "**P < 0.01". The text and the table disagree on the positive reappraisal value (-0.16 in the text, -0.016 in the table), and this is the first sealed discrepancy. The second is the Equation 3 interaction of acceptance with positive reappraisal: the text prints "(β = -0.06, t = 0.59, p > 0.05)" and the Table 6 row prints "-0.06 -0.59".

## Deterministic Forensic Verification

Five checks were run and sealed. Two are text-against-table comparisons that fail (chk-t2-pr-text-vs-table and chk-t6-eq3-t-sign, claim_consistency matched). Three one-row contingency checks on the Table 1 blocks pass (chk-t1-sex-pct, chk-t1-only-child-pct and chk-t1-left-behind-pct). The six Table 2 r-tests, including the two-star marking on the -0.016 cell, were recomputed by hand but could not be bound to the kernel. The kernel's df = N - 2 operand must be a comma-free printed token, and the printed N is written 1,028, so those rows are listed as unsealed.

The matched check compares -0.16 (text, two decimals) with -0.016 (table, three decimals). The gap is 0.144, and the combined half-unit tolerance is 0.0055. By hand, r = -0.016 with n = 1,028 (df = 1,026) gives t = -0.513 and a two-tailed p of 0.608 (one-tailed 0.304). The printed "**" requires p below 0.01, so the star is inconsistent with the value. This is the same defect as the text comparison, so it has no separate check.

The second matched check compares t = 0.59 (text) with t = -0.59 (Table 6). The gap is 1.18 and the tolerance is 0.01. The coefficient is -0.06 in both places, and a t statistic takes the sign of its coefficient, so the table value is the coherent one. The p value is the same for either sign. It is recorded at tier 3.

The inventory lists 22 claims. Besides the five sealed checks, the following were not sealed and are listed with reasons. Table 3 step 2 t tests for gender and childhood trauma (df not printed). Table 3 R-squared change from 0.03 to 0.05 with a printed t of -2.05, which implies an R-squared change of about 0.004 at df 1,020 (0.00396 to 0.00400), and no kernel mode covers it. Table 4 paths a and b, whose F values (7.50 with R-squared 0.02; 10.78 with R-squared 0.07) do not fit the single stated covariate, gender. Table 6 interaction and third-equation t tests (no df, covariates not listed). Table 6 R-squared and F values for all three equations, which imply more predictors than the three printed terms in Equation 1 (F about 10.6 at k = 3 against 8.39 printed) and Equation 2 (F about 96 at k = 3 against 27.82 printed). The paper does not list those predictors.

Computed without a seal: the relative mediating effect of 17.25% is reproduced from the printed paths (0.0417 / 0.2417). The Table 4 header prints "BootCI floor" twice. The abstract's "8 universities" cannot be checked because the Methods list six cities and no university count.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the correlation discrepancy. The text value and the table value cannot both be correct as printed. If the table cell is read as -0.16, the matched check closes and the star is consistent. If the cell is read as printed, the star would need |r| of at least 0.0803 at n = 1,028, and the printed -0.016 does not reach that. Across the rounding bounds of the printed value (-0.0165 to -0.0155) the two-tailed p runs from 0.597 to 0.620. Under two tails, p < 0.01 at r = -0.016 would need n of about 26,010, against the printed 1,028.

For the sensitivity of the regression findings, the partial R-squared for one added predictor is t squared divided by (t squared + df). With t = -2.05 and df = 1,020 this is 0.0041, so the Table 3 step change is about 0.004, against the printed 0.02. This is a computed value and is not sealed, because the kernel has no mode for incremental R-squared.

For the Table 4 paths, the F values imply a different number of model terms than the paper states. With R-squared 0.02 and the stated gender covariate only (k = 2, df = 1,025) the F would be 10.46 (range 7.80 to 13.13 across the printed R-squared rounding), against 7.50 printed. With k = 3 the F is 6.97 (range 5.20 to 8.75). The printed F sits between the k = 2 and k = 3 values, so the unstated terms cannot be determined from the paper.

## Falsification Checks & Alternative Explanations

For the sealed Table 2 discrepancy, the alternatives considered were a different sample, a subgroup, a covariate-adjusted value, a missing-data exclusion and a transcription error. The paper states no different sample or adjustment for this correlation, and the printed N of 1,028 is the only N given. The text value and the table's own star both support -0.16, while the table's value supports neither. A single inserted zero converts -0.16 into -0.016, which is one possible origin, but the paper does not state the cause.

For the five other Table 2 correlations, the same N of 1,028 and two-tailed tests were used by hand. Each reproduces its printed two-star marking, with p between 2.1e-52 and 8.2e-10 at df 1,026. Their text values agree with the table cells at the printed decimals. These rows are not sealed because the kernel could not bind the N.

For the Table 6 t value, reporting an absolute value was considered. The same paragraph prints other negative t values with their signs (-2.31, -0.60 and -2.54), so the text does not follow that convention.

For the Table 1 partitions, each block sums to 1,028 and each printed percentage reproduces at one decimal (37.4, 62.6, 30.5, 69.5, 49.2, 50.8). No rounding slack was used. The three blocks were each sealed as a one-row contingency check, because the kernel treats a multi-row table as a single set of subjects and would count the three partitions as 3,084 subjects.

For the t tests with unprinted df, the p values were checked by hand across df from 30 to 1,020. The Table 4 path b and Table 6 interaction stars hold at all df tested. The Table 3 gender star (p = 0.046 at df 1,020, 0.055 at df 30) depends on df, so it is listed as inconclusive. None of the sealed checks depends on an unprinted df.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML text and tables. The PDF, the supplementary material and any data were not retrieved, so the audit cannot confirm the typeset form of the tables. The number of observations for each correlation is taken as the printed total of 1,028; the paper states no missing-data exclusion, but also prints no separate n for the correlations or the regressions. Several model specifications are incomplete in the paper, so the F tests in Tables 4 and 6 and the t tests in Tables 3, 4 and 6 were not sealed. The two sealed discrepancies are a single descriptive correlation (tier 2) and the sign of one non-significant t value (tier 3). Both are recorded as not affecting the headline: the mediation and moderation estimates do not use the correlation, and the t value is non-significant with either sign. The verdict does not address the validity of the constructs or the causal reading of the mediation model.
