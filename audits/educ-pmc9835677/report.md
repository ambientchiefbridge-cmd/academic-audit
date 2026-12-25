# Audit Report: Relationship between university students' physical activity and mobile phone dependence: Mediating effect of subjective well-being and moderating effect of psychological capital

- Work ID: `educ-pmc9835677`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.983487`
- PMCID: `PMC9835677`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9835677` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9835677&retmode=xml` (SHA-256: `8728ab73c13ed52a1179ad4588f9d14179f5aadd64f7e4f31a85c835311e0fed`)

The study is a cross-sectional online survey of 9,569 university students from 38 institutions in Jiangsu Province, China, conducted March to April 2022. It tests a mediation model (Hayes Process Model 4) in which subjective well-being carries the association of physical activity with mobile phone dependence, and a moderated mediation model (Model 14) in which psychological capital moderates the second path. Tables 1 to 5 and the Results text were read from the cached JATS XML. No figure image values were read or used. The supplement was not retrieved, so no supplement-level check was run.

## Audited Claims & Verbatim Quotes

Claims tested by this bundle:

1. The sample is 9,569 students, and the demographic counts and percentages in Table 1 are arithmetically consistent with that total. Quoted from Table 1 and the Results text: "3,626 (37.9%) were male and 5,943 (62.1%) were female."
2. Male and female students differ on physical activity, psychological capital, subjective well-being and smartphone dependence (Table 2 and Results). Quoted from the Results text: "male students scored significantly higher than female students on physical activity (t = 17.52, p < 0.001)."
3. The overall means and standard deviations in Table 3 are the pooled values of the Table 2 subgroups.
4. The Table 4 standardized paths are internally consistent: each t equals beta divided by SE within rounding.
5. The direct effect of physical activity on smartphone dependence is reported as beta = -0.0325 (Table 4 and Results) and as -0.0340 (Table 5 and Results). Quoted: "the direct effect of physical activity on mobile phone dependence was -0.0340 (95% CI [-0.0534, -0.0145])."
6. The physical activity path is described as significant at p < 0.001. Quoted: "physical activity was a significant negative predictor of mobile phone dependence ( β = -0.0325, t = -3.2698, p < 0.001)."
7. Table 4 marks the Age row to subjective well-being with a significance star defined as p < 0.01.

## Deterministic Forensic Verification

Rows run: 16 checks in total. Sealed: 16 of 16 (no check was released). Of these, 12 reproduced and 4 are sealed discrepancies. Each sealed check is listed in `proof.json` with its quotes and parameters.

Table 1 (5 checks, all reproduced). Each block was run as a one-way contingency table with its printed counts, its row total against N = 9,569, and its printed percentages at one decimal. Gender, age, grade, school type and nationality all sum to 9,569, and every printed percentage reproduces at one decimal (for example 1,261/9,569 = 13.18%, printed 13.2%; 285/9,569 = 2.98%, printed 3.0%).

Table 2 against Table 3 (4 checks, 3 reproduced, 1 discrepancy). Each variable was run as a raw, unweighted subgroup conservation check: the male and female means and SDs with n = 3,626 and n = 5,943 against the printed overall mean and SD. The check covers every sibling variable of the table, and the results are:

- Physical activity: weighted mean 3,095.085 against printed 3,095.08 (inside tolerance); pooled SD 3,139.742 against printed 3,139.74 (inside tolerance). Reproduced.
- Psychological capital: weighted mean 119.5099 against printed 119.51; pooled SD 20.767 against printed 20.77. Reproduced.
- Subjective well-being: weighted mean 78.1793 against printed 78.20. The gap is 0.0207, and the maximum allowance from two half-units of the printed precision is 0.01. The pooled SD 11.826 against printed 11.83 is inside tolerance. Sealed discrepancy.
- Smartphone dependence: weighted mean 43.0525 against printed 43.05; pooled SD 13.934 against printed 13.93. Reproduced.

The weighted-mean check has no printed n for Table 3, so the n was taken from the Results text, which states that 9,569 participants "whose data were analyzed" form the sample and that the subgroup n's sum to it. The paper describes exclusion of incomplete questionnaires before analysis, and `missing_data_disclosed` was therefore set to false. This assumption is recorded in the check.

Table 4 and Table 5 (3 regression checks, 2 nhst checks, 1 claim check). Each standardized path was checked as beta divided by SE against the printed t: physical activity to subjective well-being (a = 0.0486, SE 0.0103, t = 4.7038) reproduces with bounds 4.691 to 4.746; subjective well-being to smartphone dependence (b = -0.2914, SE 0.0113, t = -25.9003) reproduces with bounds 25.670 to 25.907; the total effect (-0.0483, SE 0.0104, t = -4.6603) reproduces with bounds 4.617 to 4.672. The residual df is not printed and was not used by these checks.

Two p-value checks were run against the stated significance statements. Both use a normal reference (test_type z) because the residual df is not printed. At the residual df implied by N (about 9,562) the normal and t two-tailed probabilities differ by less than 0.00004, and the paper states a two-tailed test. For the two-tailed p at every df from 1 to infinity, see the counterfactual section.

The direct-effect claim check compared beta = -0.0325 (Table 4 and Results) with -0.0340 (Table 5 and Results) for the same quantity. Both are printed in the same Results paragraph.

Table 3 (1 correlation-matrix check, reproduced). The six printed correlations form a positive definite matrix at three decimals; the four eigenvalues are 0.482, 0.854, 0.979 and 1.686. The pairwise n is not printed, so the check assumes the full sample.

Rows I checked by hand and did not seal, with reasons:

- Table 2 pooled-variance t values recomputed from the means and SDs are 17.525, 5.0107, 6.9999 and -6.5533, against printed 17.52, 5.01, 7.00 and -6.55. These are inside rounding. No kernel mode takes raw means and SDs to a t value, so they are not sealed.
- Cohen's d for physical activity is printed as 0.355. The average-variance form, which divides by the square root of the mean of the two variances, gives 0.3554 and reproduces it. The pooled-SD form gives 0.369. For psychological capital the pooled form gives 0.1056 (printed 0.11) and the average-variance form gives 0.1034, which would print as 0.10. The other two values reproduce under both forms. No single form gives all four values, and the paper does not state its formula, so this is not sealed.
- The mediating effect is printed as -0.0143 (Table 5 and Results). The product of the printed paths is 0.0486 x -0.2914 = -0.01416, with rounding bounds -0.01418 to -0.01415, which excludes -0.0143. No kernel mode tests a product of two path coefficients, so this is reported here but not sealed.
- The F statistics (21.2163, 164.2336, 15.7244) are consistent with the printed R-squared values (0.0110, 0.0934, 0.0082) and the residual df implied by N and the predictor counts. Recomputed bounds are 21.17 to 21.37, 164.09 to 164.28 and 15.72 to 15.91. The kernel does not take R-squared, so these are not sealed.
- The remaining Table 4 t values (Gender, Age, Grade and National paths on both mediator and outcome) reproduce from beta and SE within rounding. The significance stars match the printed t values for every row except the Age row sealed above. The Grade and Age-to-smartphone and National-to-smartphone rows are unstarred, which matches |t| below 2.58.
- Table 5 bootstrap confidence intervals cannot be reproduced without the bootstrap draws. The direct-effect interval is consistent with a normal interval of -0.0340 plus or minus 1.96 x 0.0099.
- The moderation results have no printed model table, but some can be recomputed from the printed path a = 0.0486 and the simple slopes. The indirect effect at high psychological capital is 0.0486 x -0.3314 = -0.0161, as printed. At low psychological capital it is 0.0486 x -0.2515 = -0.0122. The difference between the two is therefore -0.0039. The text prints -0.0122 as the difference, which is the value of the low-group effect. No kernel mode tests a product of two coefficients, so this is reported here without a sealed check. The direction of the difference still agrees with the fourth hypothesis, but the printed interval [-0.0178, -0.0066] appears to belong to the low-group effect, so the significance of the difference cannot be confirmed from the paper.
- Harman's one-factor share (24%) and the Cronbach alphas cannot be recomputed without item-level data.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sealed discrepancy 1 (subjective well-being mean, check chk-t2-swb-mean-sd). The printed 78.20 would require the subgroup mean-weighted average to reach at least 78.195. The printed inputs give 78.1793. Changing the weights from n to n-1 gives 78.1793 again. Rounding each subgroup mean and the total to the extreme of its half-unit gives at most about 78.184. The printed value would be reproduced if the printed 78.20 were 78.18, a single-digit change in the last place. This value does not alter any inference in the paper.

Sealed discrepancy 2 (Age row significance star, check chk-t4-age-swb-star). The star is defined as p < 0.01. The printed t of -2.2161 gives a two-tailed p of 0.0267 at df 9,563 and at least 0.0267 at every df from 1 to infinity. The one-tailed value is at least 0.0133, which is also above 0.01. No benign alternative in the paper clears the star.

Sealed discrepancy 3 (physical activity path p-value, check chk-pa-sp-p-claim). The text states p < 0.001 for t = -3.2698. The two-tailed p is 0.00108 at df 9,562, and it is at least 0.00108 for every df from 1 to infinity. The one-tailed value of 0.00054 would satisfy the statement, but the paper states it uses a two-tailed test, so this alternative is ruled out. At the paper's own alpha of 0.05 and 0.01 the decision is unchanged.

Sealed discrepancy 4 (direct effect, check chk-direct-effect-matched). Table 4 gives -0.0325 and Table 5 gives -0.0340 for the same direct effect. The gap is 0.0015, against a tolerance of 0.0001. The Table 5 total (-0.0483) equals the Table 4 total, and the Table 5 indirect effect (-0.0143) plus the direct effect reproduces it. The Table 4 direct path plus the product of the printed paths gives -0.0467, which does not reproduce the total. The paper does not label the Table 5 direct effect as a point estimate or a bootstrap mean, but this does not clear the gap. In a linear mediation model fitted on one sample with the same controls, the total effect equals the direct effect plus the product of the two paths. The Table 4 point estimates fail that identity on their own, so the value of -0.0325 does not fit its own table. The total-effect F and R-squared values are consistent with the same five predictors, which supports the assumption of equal controls.

The relative effect shares in Table 5 (70.4% direct, 29.6% indirect) are derived from the Table 5 values. On the Table 4 direct path they would be about 67.3% and 29.3%. The headline direction and significance are not affected by this difference.

## Falsification Checks & Alternative Explanations

Each sealed discrepancy has its required falsification fields in `proof.json`. For the two p-value checks, the methods quote states "setting p < 0.05 (two-tail) as the required value", so the tailedness is documented. For the subgroup check the methods quote is the Results analysis paragraph. For the matched check the falsification fields record that the Table 5 scale is inferred from the matching total and that the Table 4 estimates do not add up to their own total.

Alternative explanations considered:

- Rounding. Each discrepancy was tested against the stated printed precision. The subjective well-being mean gap and the direct-effect gap are outside the half-unit tolerance. The p-value and star discrepancies are outside any df or tailedness choice the paper does not rule out.
- Denominator. For the subjective well-being mean, n-1 weighting gives the same result. No other denominator is stated in the paper.
- Missing data. The paper excludes incomplete questionnaires before analysis and states the analysed n of 9,569. Table 2 subgroup n's sum to 9,569. The weighted-mean check was run with missing data not disclosed, and the stated n was used.
- Estimator. A bootstrap-mean convention for Table 5 would not explain why the Table 4 point estimates fail to add up to the Table 4 total effect.

Benign alternatives checked and cleared: none of the four sealed discrepancies is cleared by a rerun. Every sealed pass reproduces under its stated assumptions.

## Limitations & Scope of Verdict

This audit covers the cached JATS full text only. The supplement was not retrieved. The moderation model (Model 14) has no printed table, so the moderation claims were recomputed only where printed paths and slopes allow it. The residual df for the path models is not printed, so the p-value checks use a normal reference, which the paper's two-tailed test and N of 9,569 justify. Table 5 bootstrap intervals and Harman's test cannot be reproduced from the printed values.

The verdict is FINDING_CONFIRMED. Four discrepancies are sealed: one subgroup mean, one significance star, one p-value statement and one direct-effect value. None of them changes a sign, and none changes a significance decision at the paper's alpha of 0.05. The discrepancies bear on the reported precision of the mediation estimates and on the size of the direct effect share. The direct effect stays negative with an interval that excludes zero under either value, so the headline is not affected. The mediation product, the difference between indirect effects, Cohen's d and the Table 2 t values are reported above but not sealed, because no kernel mode tests them.
