# Audit Report: The Influence of Chinese College Students' Physical Exercise on Life Satisfaction: The Chain Mediation Effect of Core Self-evaluation and Positive Emotion

- Work ID: `educ-pmc8649950`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2021.763046`
- PMCID: `PMC8649950`
- Journal: Frontiers in psychology (2021)

## Target Work & Canonical Source Anchors

- `pmc_pmc8649950` (`jats_xml`): cached as `PMC8649950_fullText.xml` in `.desk/cache/educ-pmc8649950/`. The cached XML is the canonical source for every quote in this bundle.

The paper is a cross-sectional questionnaire study of 794 undergraduates from two universities in western China (429 from a key university and 365 from a regular university; 324 men and 470 women). It tests a chain mediation model in which physical exercise (a) affects core self-evaluation (b), which affects positive emotion (c), which affects life satisfaction (d). Three tables carry all the statistics: Table 1 (means, SDs and a correlation matrix), Table 2 (three regression equations) and Table 3 (indirect effects). The Methods use PROCESS model 6 with 5,000 bootstrap samples. No registration number appears, and the raw data are stated as available on request only.

## Audited Claims & Verbatim Quotes

Table 1 correlation matrix (verbatim from the cached XML): "Descriptive statistics and interrelations among all observed variables. Variables M SD 1 2 3 4 1 Physical exercise 49.78 11.66 - 2 Core self-evaluation 33.49 6.20 0.25 *** - 3 Positive emotion 33.04 6.60 0.54 *** 0.41 *** - 4 Life satisfaction 22.27 5.47 0.35 *** 0.39 *** 0.54 ***".

Table 2 (verbatim): "a 0.23 0.02 7.03 *** [0.09, 0.17] 0.26 0.02 15.68 *** [0.23, 0.30] 0.14 0.02 2.75 ** [0.01, 0.08] b 0.31 0.03 10.18 *** [0.25, 0.38] 0.17 0.03 6.07 *** [0.12, 0.23] c 0.34" and "R2 0.16 0.37 0.33 F 36.18 *** 118.01 *** 78.46 ***".

Table 3 (verbatim): "a-b-c-d 0.024 0.003 0.01, 0.02 8.42%".

Methods (verbatim): "For the significance test of the regression coefficient, the bootstrapping method with 5,000 repeated samples was selected to obtain a robust standard error and a 95% deviation-corrected confidence interval (CI)." Sample (verbatim): "A total of 860 questionnaires were collected, and 794 valid questionnaires were left".

## Deterministic Forensic Verification

Four kernel checks are sealed: two pass and two are findings.

The passing checks are the Table 1 correlation matrix, which is positive semi-definite within rounding (chk-1), and the positive emotion equation (chk-2). With exercise and core self-evaluation as predictors, the Table 1 correlations and SDs give unstandardized coefficients of 0.264 and 0.312 (printed 0.26 and 0.31) and an R-squared of 0.372 (printed 0.37). The coefficients in that column are therefore unstandardized, although the header reads β.

The two findings are as follows.

- chk-3, exercise to core self-evaluation (Table 2, path a, column b). The printed coefficient 0.23 lies outside its printed CI [0.09, 0.17]. It also does not match its own SE and t: 0.23 over 0.02 is at least 9.0 after allowing for rounding, not 7.03.
- chk-4, exercise to life satisfaction, direct path (Table 2, path a, column d). The printed coefficient 0.14 lies outside its printed CI [0.01, 0.08]. The printed t of 2.75 would need an SE of about 0.051, not 0.02.

Both gaps are larger than rounding allows. The first coefficient is at least 0.225 and its upper limit at most 0.175. The second is at least 0.135 and its upper limit at most 0.085.

Items examined and left unsealed:

- Chain indirect effect a-b-c-d. Table 3 prints 0.024 with an interval of 0.01 to 0.02. The interval has two decimals, so its upper limit can be as high as 0.025. The estimate is inside that range, and this is a rounding difference only.
- Life satisfaction equation rebuilt from Table 1. With the three listed predictors the exercise coefficient is 0.035, not 0.14, while the other two coefficients (0.177 and 0.346) and the R-squared (0.330) match the printed 0.17, 0.34 and 0.33. This supports chk-4 but depends on the list of predictors being complete.
- R-squared and F values. With only the listed predictors, the printed R-squared values imply F of about 151, 232 and 130, against the printed 36.18, 118.01 and 78.46. Table 1 gives an R-squared of 0.0625 for core self-evaluation, against the printed 0.16. Unlisted covariates could account for differences like these, and the paper does not state the full model.
- Relative shares. The four shares in Table 3 all divide by a total effect of 0.285, which is close to the printed direct effect of 0.14 plus the total indirect effect of 0.147. No kernel mode tests mediation totals.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the core self-evaluation path, three printed or derived values agree with each other and not with 0.23: the CI midpoint of 0.13, the product of the printed SE and t (0.14), and the slope rebuilt from Table 1 (0.133). A coefficient of 0.13 would fit the interval.

For the direct path, the CI midpoint is 0.045, the product of the printed SE and t is 0.055, and the value rebuilt from Table 1 is 0.035. A coefficient between 0.03 and 0.06 would fit the interval.

The size of the two coefficients matters for the mediation result. The printed share of 51.58% for the total indirect effect uses a total effect of 0.285, and the direct coefficient of 0.14 makes up almost half of that. A smaller direct effect would raise the indirect share. The three indirect effects that pass through exercise also start from the exercise coefficients. The audit does not calculate a corrected share, because the scale of the Table 3 values is not clear: the table is titled "Standardized indirect effects", but its values are close to products of the Table 2 coefficients.

All printed intervals exclude zero, so the printed evidence for the direction and significance of each path does not change. For this reason the headline impact is recorded as unclear, not as affecting the headline.

## Falsification Checks & Alternative Explanations

The main alternative is a mix of scales, with a standardized coefficient printed beside an unstandardized SE and interval. For the core self-evaluation path, a standardized coefficient near 0.23 is plausible because the Table 1 correlation is 0.25. For the direct path, multiplying the interval by the ratio of SDs (11.66 over 5.47, or 2.13) gives roughly 0.02 to 0.17, which would contain 0.14. The paper does not state this mix. In the same row, the positive emotion coefficient of 0.26 sits inside its interval on the unstandardized scale; its standardized value would be about 0.47. A reader cannot tell from the table that the scale changes between columns, so the two cells stay sealed as printed inconsistencies.

The second alternative is unlisted covariates. Covariates would change the coefficients rebuilt from Table 1, the R-squared and the F values. They would not place a coefficient outside its own confidence interval, so chk-3 and chk-4 do not depend on the model. The F and R-squared comparisons do, and they are not part of either check.

The third alternative is the bootstrap. The Methods describe a bias-corrected bootstrap interval from 5,000 samples. Such an interval need not be symmetric around the estimate, but the estimates here lie 0.05 or more above the upper limits, which is at least two and a half printed SEs, and the printed t values disagree with the coefficients as well.

## Limitations & Scope of Verdict

The verdict covers the printed values in Tables 1 to 3 and the Methods text. The raw data are available only from the authors, so no coefficient can be recomputed from source and the audit cannot say whether the coefficient or the interval is wrong in either cell. The F values, R-squared values and mediation shares are described but not sealed, because the full model is not stated. The Harman single-factor result was not tested. The checks do not assess the study design or the wider literature on exercise and life satisfaction. Corrected values would need the raw data or the authors' analysis output.
