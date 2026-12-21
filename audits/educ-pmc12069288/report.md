# Audit Report: Research on the mechanism of the impact of physical activity on negative emotions of middle school students, and the chain mediating role of social competence and interpersonal relationships

- Work ID: `educ-pmc12069288`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1577987`
- PMCID: `PMC12069288`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12069288 (`pmc_pmc12069288`, SHA-256 `de106dd615aab9bb45d6b97f84ea6491e50c23e8eacd0f1a91e4d642b31cb0e9`). The paper reports a cross-sectional survey of 9,504 students drawn from 186 middle and high schools in 17 cities of Shandong Province, China, during the 2020-2021 academic year. The sample comprises 4,533 boys (47.7%) and 4,971 girls (52.3%), with mean age 16.07 years (SD 1.26). Physical activity was measured with the PAQ-A, social competence with the social competence subscale of the School Social Behavior Scale (32 items), interpersonal relationships with three QLSCA dimensions, and negative emotions with the anxiety and depression items of the SCL-90. The analysis used Pearson correlations in SPSS 26.0 and the PROCESS 3.5 macro for a chain mediation model with bootstrap confidence intervals.

The JATS record contains five tables and two figures. It lists no trial registration (no NCT identifier), no supplementary files, no linked code repository, and no data deposit URL; the data availability statement names a national database. Precheck returned no prior-scrutiny notices. The citation lookup returned HTTP 429 during precheck, so reference-level citation checks were not run.

## Audited Claims & Verbatim Quotes

Three groups of printed values were tested.

1. Table 2 reports boys and girls means and standard deviations for physical activity (PA), social competence, interpersonal relationships and negative emotions. Table 1 reports whole-sample means and standard deviations for the same four variables. Quote from Table 2 (`.//table-wrap[@id='tab2']`): "Social competence 120.34 ± 26.94 123.56 ± 22.58". Quote from Table 1 (`.//table-wrap[@id='tab1']`): "Social competence Continuous variable 9,504 122.02 24.81".
2. Table 5 reports the aggregate effect, the direct effect, the total indirect effect and three indirect paths, each with an SE and lower and upper 95% limits (LLCI, ULCI). Quote (`.//table-wrap[@id='tab5']`): "Indirect effects process PA → Social competence →Negative emotions -0.138 0.002 -0.017 -0.008".
3. The Results text gives bootstrap intervals for the indirect effects. Quote (Results, chain mediation section): "the indirect effect was −0.138, 95% CI [−0.210, −0.075], accounting for 12% of the total effect."

The regression statement in the Results is also printed: "PA significantly negatively predicted negative emotions (β = −1.193, p < 0.01)." Table 4 prints the same coefficient, which matches Table 5's aggregate effect.

## Deterministic Forensic Verification

Ten kernel rows were run and six were sealed. Four rows test the Table 2 subgroup conservation (boys and girls, n = 4,533 and 4,971) against the Table 1 totals, one row per variable, so that every sibling variable of the Table 2 block is checked. Two rows test the Table 5 aggregate and direct effects using their printed SE and interval. Four rows test the Table 5 indirect paths and total indirect effect using their printed SE and interval.

Six rows pass and are sealed: the four subgroup conservation rows, the aggregate effect row and the direct effect row. The four Table 5 indirect rows return REGRESSION_CI_STAT_IMPOSSIBILITY when the printed effect is paired with the printed SE and interval. On review these four rows were removed from the sealed checks, because the SE and interval columns match a standardized scale while the effect column is unstandardized (see the counterfactual section). The overall verdict is REPRODUCED_CLEAN.

Subgroup conservation (raw, unadjusted, unweighted means). Derived pooled means were 3.977 (PA, printed 3.98), 122.024 (social competence, printed 122.02), 42.609 (interpersonal relationships, printed 42.61) and 35.749 (negative emotions, printed 35.75). The derived pooled SD ranges were 1.3456 to 1.3574 (printed 1.35), 24.8011 to 24.8117 (printed 24.81), 7.7025 to 7.7129 (printed 7.70) and 15.2210 to 15.2318 (printed 15.22). All four rows pass.

Table 5 indirect rows (not sealed). For the social competence path, the printed estimate is -0.138 with SE 0.002 and interval [-0.017, -0.008]. The printed SE implies an interval of [-0.1419, -0.1341], and the printed estimate lies outside the printed interval. The same pattern holds for the interpersonal relationship path (estimate -0.445, SE 0.004, interval [-0.048, -0.031], implied [-0.4528, -0.4372]), the chain path (estimate -0.303, SE 0.003, interval [-0.034, -0.021], implied [-0.3089, -0.2971]) and the total indirect effect (estimate -0.887, SE 0.006, interval [-0.089, -0.068], implied [-0.8988, -0.8752]). The direct and aggregate rows of the same table are internally consistent, so the mismatch is confined to the indirect block. Ratios of each printed estimate to its printed interval midpoint are 11.04, 11.27, 11.02 and 11.30. The ratio of the printed Table 1 SDs of negative emotions and PA is 15.22 / 1.35 = 11.274. Dividing each printed estimate by 11.274 gives -0.0122, -0.0395, -0.0269 and -0.0787, against printed interval midpoints of -0.0125, -0.0395, -0.0275 and -0.0785. The SE implied by each printed interval width (width / 3.92) is 0.0023, 0.0043, 0.0033 and 0.0054, against printed SEs of 0.002, 0.004, 0.003 and 0.006. The SE and interval columns are therefore consistent with completely standardized indirect effects, which the PROCESS macro prints next to the unstandardized effects, and the effect column is unstandardized.

Derived values that are not sealed as checks. The chain path product 2.512 x 0.177 x (-0.680) gives -0.3023 at the printed central values; the rounding envelope is -0.3012 to -0.3035, and the printed -0.303 sits inside it near its edge. The three printed indirect effects sum to -0.886, against a printed total of -0.887; the difference of 0.001 is inside the combined half-unit rounding. The direct effect plus the total indirect effect gives -1.193, which equals the printed aggregate effect. The printed efficiency ratios (11.6%, 37.3%, 25.4%, 25.6%, 74.3%) reproduce from the printed effects to the stated decimal, within rounding.

Table 2 t values were not sealed. The PA t of 20.29 lies within the envelope of 20.03 to 20.76 derived from the printed means and SDs with a Welch statistic. The interpersonal relationship t of -3.792 lies inside the derived envelope of -3.774 to -3.900 (central Welch value -3.837) but close to its edge. No kernel path uses means and SDs to recompute a t value, so these rows are recorded here without a sealed check.

Discrepancies recorded without a sealed check. (a) Table 1 gives a mean of 1.48 for sex and 1.29 for only-child status. The Methods code sex as 1 = boy, 2 = girl, which gives 1.523, and only-child status as 1 = yes, 2 = no, which gives 1.707. The printed means match the reversed codings (1 = girl, 1.477; 1 = no, 1.293), so this is a labelling question for the coding, and no check was sealed on it. (b) The model-level F values in Table 4 (75.902, 797.593, 48.021, 264.694) do not match the printed R-squared values in their own columns under the predictor counts the table implies. Derived F values at n = 9,504 are 47.3 for the negative emotions model (six predictors, R-squared 0.029, envelope 46.4 to 48.1), 76.3 for the social competence model (six predictors, R-squared 0.046, envelope 75.5 to 77.2), 796.7 for the interpersonal relationship model (seven predictors, R-squared 0.37, envelope 779.8 to 813.9) and 264.1 for the final model (eight predictors, R-squared 0.182, envelope 263.2 to 265.0). The printed values match the neighbouring columns in three cases. No kernel check covers model-level F against R-squared, so this is described here and was not sealed.

Rows that sit near a threshold: the chain path product (-0.303 against a derived envelope of -0.3012 to -0.3035), the interpersonal relationship t (-3.792 against an envelope edge of -3.774 to -3.900), and the PA t (20.29 against a lower envelope edge of 20.03).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain model as printed in Table 4 and Table 5. The printed path coefficients are PA to social competence 2.512, PA to interpersonal relationships 0.654, social competence to interpersonal relationships 0.177, social competence to negative emotions -0.055, interpersonal relationships to negative emotions -0.680, and the direct path PA to negative emotions -0.306. Products of printed coefficients give -0.138 (social competence path, printed -0.138), -0.445 (interpersonal relationship path, printed -0.445) and -0.302 (chain path, printed -0.303).

Counterfactual for the Table 5 intervals. A symmetric 95% interval about the printed social competence estimate of -0.138 with the printed SE of 0.002 would be [-0.1419, -0.1341]. The printed interval [-0.017, -0.008] has a midpoint of -0.0125, which is 0.1255 away from the estimate. The printed interval is about 0.0045 in half-width, so the midpoint and the estimate cannot both be reproduced by any SE. The midpoints of the other printed intervals are -0.0395 (estimate -0.445), -0.0275 (estimate -0.303) and -0.0785 (estimate -0.887). Each printed midpoint sits well away from its own estimate.

The text intervals are a different set of values. The bootstrap intervals given in the Results are [-0.210, -0.075] for the social competence path (half-width 0.0675, which implies an SE near 0.034), [-0.562, -0.341] for the interpersonal relationship path and [-0.412, -0.215] for the chain path. Each of these contains its own estimate. The printed Table 5 SE column (0.002 to 0.006) is therefore not consistent with the text intervals either.

Sensitivity. Every indirect interval, whether taken from Table 5 or from the text, excludes zero. The direction of all three indirect effects and of the total effect is the same under both sets of intervals. The aggregate and direct effects in Table 5 are internally consistent with their printed SEs and intervals. The mixed-scale layout of the indirect rows does not change the direction or significance of any reported effect.

## Falsification Checks & Alternative Explanations

Each indirect row was rerun under three reference assumptions: a normal reference, a t reference with 9,497 residual degrees of freedom (six predictors, n = 9,504) and a t reference with 30 degrees of freedom. All four rows return REGRESSION_CI_STAT_IMPOSSIBILITY under each assumption when the unstandardized effect is paired with the printed SE and interval. The reference distribution does not explain the rows; the scale explanation below does.

Alternative explanation 1: the Table 5 column of effects is on a different scale from its SEs and intervals in the indirect rows only. PROCESS prints standardized coefficients for indirect effects and not for the total and direct effects, so a scale difference confined to the indirect rows is expected under this explanation. The derived ratio of 11.274 (SD of negative emotions over SD of PA) maps each printed estimate onto its printed interval midpoint within 0.0006 and each printed SE to within 0.0007 of the width-implied SE. This explanation is supported by the printed numbers, so the indirect rows were not sealed as a finding.

Alternative explanation 2: the printed intervals are intervals for a different quantity, such as an effect expressed relative to a different total. The Methods name only the PROCESS 3.5 bootstrap mediation test, and no alternative quantity is named. An interval for the printed estimate cannot exclude that estimate.

Alternative explanation 3: rounding. The printed values carry two or three decimals. Rounding alone cannot close the gap between the unstandardized estimate and the interval midpoint; the scale explanation above does.

Table footnotes were checked. The Table 5 footnote defines only the PA abbreviation and states no interval method. The Methods quote used for the regression rows is: "Use SPSS macro program PROCESS 3.5 to conduct mediation effect test." The Results quote used for the bootstrap rows is: "The bootstrap method was used to test the mediation effect, and the results showed that three paths were significant (see Table 5 and Figure 2)."

Sex-split conservation was run on every sibling variable of Table 2 (PA, social competence, interpersonal relationships, negative emotions). All four pass, so no split passes while a sibling fails.

## Limitations & Scope of Verdict

The verdict rests on a deterministic recomputation from the printed tables and text. The raw survey data were not available, and the data availability statement names a database that was not retrieved. No supplementary file exists in the JATS record. Figure 1 and Figure 2 were not read from the image, and no value in this report is read from a figure.

The scaffold metadata lists the published date as 2025-01-01, while the JATS date block lists 2025-04-29. Neither date is used in any check. The verdict covers the Table 2 to Table 1 subgroup conservation and the Table 5 total and direct effect intervals. The Table 5 indirect rows are described under a standardized-scale reading and are not part of the verdict. It does not assess the causal wording of the Discussion, which the paper itself describes as cross-sectional with self-reported measures. The standardized-scale reading of the indirect rows is derived from printed SDs; the paper does not label the scale of the Table 5 columns.
