# Audit Report: The effect mechanism of perceived entrepreneurial environment on Chinese college students' entrepreneurial intention: chain mediation model test

- Work ID: `educ-pmc11234347`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1374533`
- PMCID: `PMC11234347`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record `pmc_pmc11234347`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11234347&retmode=xml` (SHA-256 `4e848eaf2ba2a4124679d57b7bcc533df8ced0745ac542c4f87e7a6086c3c7aa`). The paper reports a cross-sectional questionnaire survey. The Methods state that 469 students from five universities were selected by convenience sampling, that 445 questionnaires were valid, and that the effective rate was 94.9% (printed). The recomputed ratio 445/469 is 94.88% (derived). The analysis combines Pearson correlations, hierarchical regression in three models, and a bootstrapped chain mediation model.

The cached XML contains three table bodies. Table 1 gives means, standard deviations, and correlations for seven variables. Table 2 gives standardized coefficients, t values, R, R-squared, and F for three regression models. Table 3 gives indirect effects with bootstrap intervals. Figure 1 is the hypothesized model, and no numeric values were read from it. The cache holds no supplementary files, so the audit relies only on the printed tables and text.

## Audited Claims & Verbatim Quotes

The audit tested the following printed claims. Each quotation was extracted from the cached source with the desk quote tool.

1. Sample composition by gender: "The sample included 147 (33.0%) male and 298 (67.0%) female".
2. Sample composition by grade: "162 (36.4%) freshmen, 136 (30.6%) sophomores, 77 (17.3%) juniors and 70 (15.7%) seniors".
3. Sample composition by family economic status: "339 (76.2%) students from middle-level families".
4. Table 1 descriptive rows: "1.Gender 0.33 0.47", "2.Grade 2.12 1.07", and "3.Family economic status 2.99 0.55".
5. Table 2 model statistics: "R 0.47 0.70 0.61 R 2 0.22 0.49 0.37 F 31.53 *** 83.35 *** 43.26 ***".
6. Method statement: "the mediation effect was calculated using SPSS 24.0".

## Deterministic Forensic Verification

Five checks are recorded in `proof.json`.

- chk-1, grimmer, gender row. The printed mean is 0.33 and the printed SD is 0.47, with n = 445 on a 0/1 dummy. Derived from the printed count of 147 males, the mean is 0.3303 and the sample SD is 0.4709. Consistent.
- chk-2, grimmer, grade row. The printed mean is 2.12 and the printed SD is 1.07 on a 1 to 4 coding. Derived from the printed counts 162, 136, 77, and 70, the mean is 2.1236 and the sample SD is 1.0741. Consistent.
- chk-3, grimmer, family economic status row. The printed mean is 2.99 and the printed SD is 0.55 on a 1 to 5 coding. Derived from the printed counts 8, 44, 339, 52, and 2, the mean is 2.9910 and the sample SD is 0.5534. Consistent.
- chk-4, regression_consistency, Table 2 model 1. The printed F is 31.53 with printed R-squared 0.22, four predictors, and n = 445 (df 4 and 440). The F recomputed from R-squared 0.22 is 31.03 (derived). Across the printed rounding range of R-squared (0.215 to 0.225), F spans 30.13 to 31.94 (derived), and the printed F lies inside that range. Consistent.
- chk-5, contingency, gender percentage. 147 of 445 is 33.03% (derived), which rounds to the printed 33.0%. Consistent.

Derived arithmetic that was not registered as checks is also consistent. The discipline counts (200, 61, 22, 49, 37, 6, and 70) sum to 445. The grade counts and the family-status counts each sum to 445. The three printed indirect pathways sum to 0.16. The direct effect of 0.38 plus that total indirect effect of 0.16 equals the printed total effect of 0.54 (derived).

Discrepancies seen but not counted under the desk rules:

(a) Table 1, grade with perceived entrepreneurial environment, r = -0.12, carries no star. At N = 445 the two-tailed p is 0.011 (derived), which the table legend would mark with one star. The text does not discuss this cell. This is the only item that changes a printed significance label. It is listed for reviewer judgment and was not counted as a finding.
(b) Table 1, family economic status with self-efficacy, r = 0.16, is marked **. The derived p is 0.0007, which the legend would mark ***. The significance decision does not change.
(c) Table 2, gender predicting intention, beta = 0.27 with t = 3.37, is marked **. The derived two-tailed p with 439 residual df is 0.0008, which the legend would mark ***. The significance decision does not change.
(d) Table 2, achievement motivation predicting self-efficacy, beta = 0.42 with t = 10.95, is marked **. The Results text gives p < 0.001 for the same path, and the derived p is about 8 x 10^-25. The table and the text disagree, and the item was not counted.
(e) The Table 3 row labelled "Total effect" (0.16, interval 0.09 to 0.23, proportion 28.48%) equals the sum of the three indirect pathways. The label appears to refer to the total indirect effect. This is a labelling matter only.
(f) The Results text attributes the 0.39 self-efficacy path to "burnout", while the corresponding table column is perceived entrepreneurial environment. This is a wording matter only.
(g) The rural and urban counts (313 and 131) sum to 444, one fewer than the 445 valid questionnaires. The Methods state that missing values were under 5%, so one missing residence response is a plausible explanation. Not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three indirect routes from perceived entrepreneurial environment to entrepreneurial intention, using the printed standardized coefficients. Printed values are the coefficients and table statistics. Derived values come from the algebra described above. No values were read from a figure image.

The total effect of 0.54 is the printed coefficient reported in the text. The direct effect in the full model is 0.38, and the printed indirect effects are 0.06, 0.03, and 0.07, which sum to 0.16. The printed proportions 10.50%, 5.71%, and 12.27% sum to 28.48%. Combined with the printed total indirect effect of 0.16 (rounding range 0.155 to 0.165), this proportion implies a total effect between 0.5442 and 0.5450 (derived). The printed total effect of 0.54 (rounding range 0.535 to 0.545) is consistent with that window only in its upper part. The audit did not recompute the bootstrap intervals. The midpoints of the printed intervals (0.060, 0.035, and 0.070) are within rounding of the printed effects.

For the F statistics, the printed F of 31.53 is reproduced when R-squared lies between 0.22275 and 0.22281 with four predictors and n = 445 (derived). That interval sits inside the printed rounding range of 0.215 to 0.225. The same algebra gives an implied R-squared of 0.4870 for model 2 (printed 0.49) and 0.3721 for model 3 (printed 0.37). Each printed F is therefore consistent with its printed R-squared under the stated predictor counts.

Counterfactual summary: under four predictors and n = 445, the printed F for model 1 corresponds to an R-squared of 0.2228 (derived). The alternatives tested in the next section do not reproduce the printed F.

## Falsification Checks & Alternative Explanations

Alternative 1 is an F computed with two predictors instead of four. At the printed R-squared of 0.22, that model gives F = 62.33 (derived), so the alternative is excluded.

Alternative 2 is an F computed on the pre-exclusion sample of 469. At n = 469 and R-squared between 0.215 and 0.225, F ranges from 31.77 to 33.68 (derived). That range excludes 31.53.

Alternative 3 is an F computed on a reduced sample because of missing data. The Methods state that no data were deleted. At n = 440 and the same R-squared, F would be 31.18 (derived), which does not match the printed value at two decimal places. The printed value is reproduced at n = 445 without any adjustment.

Alternative 4 is the choice between population and sample standard deviation. The grade SD is 1.0729 (population) or 1.0741 (sample), and both round to 1.07. The family-status SD is 0.5528 (population) or 0.5534 (sample), and both round to 0.55 (derived).

Alternative 5 concerns the gender coding. The table note states that females equal 0 and males equal 1, so the printed mean equals the male proportion. The printed mean of 0.33 matches 147 of 445 under that coding.

Items (a) through (d) in the verification section could arise from rounding of the star labels or from pairwise deletion that lowers N. For item (a), a smaller N would not remove the mismatch. At N = 400 the derived p is 0.016, and at N = 380 it is 0.019 (derived), so both remain below 0.05. Items (b) and (c) change the star level without changing the significance decision. Item (d) is a disagreement between the table and the text. Under the desk rules, only item (a) could alter a printed significance label, and it was held out of the count for reviewer judgment.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on five deterministic checks: three feasibility checks on descriptive statistics derived from printed counts, one F-statistic consistency check, and one percentage check. The audit does not verify the mediation inference, the bootstrap intervals, the standardized coefficients beyond the algebra above, or the causal reading of the model. The raw survey data and the scoring rules for the psychological scales are not in the cached source, so the scale means and SDs for the achievement motivation, self-efficacy, and intention variables could not be checked. The cache contains no supplementary files. The verdict covers only the printed values named above. It does not assess measurement validity, the convenience sampling design, or the generalizability of the findings. A reviewer who judges item (a) a printed significance error would need to route it under the finding rules separately from this verdict.
