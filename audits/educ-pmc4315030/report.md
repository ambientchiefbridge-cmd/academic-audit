# Audit Report: Adolescents' academic achievement and life satisfaction: the role of parents' education

- Work ID: `educ-pmc4315030`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2015.00052`
- PMCID: `PMC4315030`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc4315030` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4315030&retmode=xml` (SHA-256: `bac8f1f0ff505cbe09e054c1cea0fbaa48d5f54a1d41847ee49801e30b3d40b5`)

The target study by Crede, Wirthwein, McElvany, and Steinmayr (Frontiers in Psychology, 2015, published 2015-02-03, handling editor Hanna Christiansen) examines whether parents' educational attainment moderates the cross-sectional correlation between grade point average (GPA) and life satisfaction (LS) among German 11th-grade students attending Gymnasium (N = 411, 49.1% female, M = 16.42 years, SD = 0.54). Life satisfaction was measured with the seven-item General Life Satisfaction Scale (Dalbert, 2003; alpha = 0.89), GPA was taken from school report cards across five subject domains with no missing GPA values, and parental education was dichotomized into lower track versus same-or-higher track relative to the student's Gymnasium track. Moderated OLS regression models with centered predictors were estimated separately for mothers' education (Model 1) and fathers' education (Model 2) using the Interaction software (Soper, 2013). No supplementary datasets or external code repositories are linked in the canonical JATS XML record.

## Audited Claims & Verbatim Quotes

All claims below are anchored verbatim to `pmc_pmc4315030` via `python tools/desk.py quote educ-pmc4315030`.

Sample size and parental education subgroup counts (Materials and Methods, `.//sec[@id='s1']`):

> "A total of 411 (49.1% female) 11th grade students ( M = 16.42 years, SD = 0.54) participated in the present study."

> "The information about fathers’ educational level was distributed as follows: (0: n = 1; 1: n = 75; 2: n = 106; 3: n = 69; 4: n = 151). Mothers’ education was distributed as follows: (0: n = 0; 1: n = 73; 2: n = 46; 3: n = 166; 4: n = 118). Eight students did not report their mother’s school leaving certificate and ten students did not report their father’s school leaving certificate."

Regression specification (Materials and Methods, `.//sec[@id='s1']`):

> "Before conducting interaction analyses, all predictors in the entire sample were centered ( Aiken and West, 1991 ). The two predictors (academic achievement and mothers’ or fathers’ education) and the interaction term were included in the regression analyses for each model."

Table 1 parental educational attainment percentages (`.//table-wrap[@id='T1']`):

> "Low No school leaving certificate 0% 0.2% Low School leaving certificate from lowest school track 17.8% 18.2% Low School leaving certificate from middle school track 11.2% 25.8% High School leaving certificate from the highest school track. Allows study at universities of applied sciences 40.4% 16.8% High School leaving certificate from the highest school track. Allows study at any universities* 28.7% 36.7%"

Table 2 descriptives and bivariate correlation (`.//table-wrap[@id='T2']`):

> "(1) GPA 2.87 0.58 0.14** (2) Life satisfaction 5.10 1.07 0.89 **Correlation is significant at the 0.01 level (two-tailed)."

Table 3 moderated regression results (`.//table-wrap[@id='T3']`):

> "Model 1 Academic achievement 0.40 3.70 <0.01 Mothers’ education 0.13 -1.16 <0.05 Academic achievement × mothers’ education 0.47 -2.42 <0.05 0.04"

> "Model 2 Academic achievement 0.29 2.38 <0.05 Fathers’ education -0.03 -0.32 <0.05 Academic achievement × fathers’ education -0.05 -0.29 >0.05 0.02"

Simple slope follow-up tests (Results, `.//body`):

> "Simple slope analyses showed that academic achievement and LS were significantly positively correlated for students who attended the same school track as their parents (β = 0.23, t = 3.70, p < 0.01), but not for students who attended a higher school track than their parents (β = -0.04, t = 0.44, p = 0.66)."

## Deterministic Forensic Verification

Eight deterministic checks were executed against the canonical JATS XML in `proof.json`. Two NHST checks in Table 3 trigger `DECISION_P_MISMATCH`, while six control checks across Table 1, Table 2, Table 3, and the simple slope text return `REPRODUCED_CLEAN`.

1. `chk-1` (`nhst`, `DECISION_P_MISMATCH`): Table 3 Model 1 reports `Mothers' education` with `Beta = 0.13`, `T = -1.16`, and `P < 0.05`. Because `0 + 73 + 46 + 166 + 118 = 403` students reported maternal education and the model estimates 4 parameters (intercept, GPA, mothers' education, interaction), `df = 403 - 4 = 399`. Under the Student-t distribution, `t = -1.16` with `df = 399` yields exact two-tailed `p = 0.246742` (`abs_p_delta = 0.196742` against the `0.05` boundary), flipping the significance claim across `alpha = 0.05`. In addition, `Beta = +0.13` and `T = -1.16` carry opposite signs.
2. `chk-2` (`nhst`, `DECISION_P_MISMATCH`): Table 3 Model 2 reports `Fathers' education` with `Beta = -0.03`, `T = -0.32`, and `P < 0.05`. Summing the reported paternal category counts (`1 + 75 + 106 + 69 + 151 = 402`) gives `df = 402 - 4 = 398`. Under the Student-t distribution, `t = -0.32` with `df = 398` yields exact two-tailed `p = 0.749136` (`abs_p_delta = 0.699136`), again crossing `alpha = 0.05` opposite to the published claim.
3. `chk-3` through `chk-6` (`nhst`, `REPRODUCED_CLEAN`): The focal interaction in Model 1 (`t = -2.42`, `df = 399`, exact two-tailed `p = 0.015966 < 0.05`), the Model 1 GPA main effect (`t = 3.70`, `df = 399`, `p = 0.000246 < 0.01`), the simple slope for students attending a higher track than their mothers (`t = 0.44`, `df = 399`, `p = 0.660175`, matching `p = 0.66`), and the Table 2 bivariate correlation (`r = 0.14`, `N = 411`, `df = 409`, `t = 2.8595`, `p = 0.004461 < 0.01`) all reproduce cleanly. Note that Table 3 Model 1 also lists opposite signs for `Beta = 0.47` and `T = -2.42` on the interaction term, and the text reports `β = -0.04` alongside `t = 0.44` for the low-maternal-education simple slope.
4. `chk-7` (`grimmer`, `REPRODUCED_CLEAN`): Table 2 life satisfaction (`M = 5.10`, `SD = 1.07`, `N = 411`, 7-item scale on `[1, 7]`) satisfies GRIM, GRIMMER, and bounded SPRITE feasibility (`sum_y = 14659`, `sum_y2 = 545625`, exact `SD = 1.065018`).
5. `chk-8` (`contingency`, `REPRODUCED_CLEAN`): All ten Table 1 parental-education percentages match the Measures category counts divided by `N = 411` within 0.1 percentage-point rounding. In the prose, paternal counts sum to `402` while missingness is stated as `10` (`402 + 10 = 412`), a 1-observation discrepancy against `N = 411` that does not affect the Table 1 percentages.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

At `df = 399` and `df = 398`, the two-tailed `alpha = 0.05` critical value is `|t_crit| = 1.9659`. The Model 1 maternal-education statistic (`|t| = 1.16`) falls `0.8059` units short of significance and would require a 69.5% larger magnitude to reach `p < 0.05`. The Model 2 paternal-education statistic (`|t| = 0.32`) falls `1.6459` units short and would need to be more than six times larger (`6.14x`) to cross `alpha = 0.05`. Conversely, if the reported `t`-statistics are accurate, the exact two-tailed `p`-values are `0.2467` and `0.7491`, and both Table 3 rows would carry `>0.05` rather than `<0.05`. Because Model 2's interaction row in the very next line prints `>0.05` for `t = -0.29`, the `<0.05` entries for `t = -1.16` and `t = -0.32` are mathematically consistent with an inequality-direction typo (`<` printed in place of `>`) during table preparation, accompanied by dropped minus signs on the Model 1 `Beta` column (`0.13` vs `T = -1.16` and `0.47` vs `T = -2.42`).

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested against the canonical XML and ruled out:

1. Model adjustment or non-standard error terms (`model_adjustment_checked`): Materials and Methods specifies standard OLS moderated regression with centered predictors and an interaction term in Soper's Interaction tool, with no covariate adjustments, clustering corrections, or multiplicity adjustments applied to Table 3. In OLS regression, the reported `t`-statistic and residual degrees of freedom determine the exact `p`-value analytically.
2. One-tailed hypothesis testing (`tailedness_verified`): Table 2 explicitly labels significance tests as two-tailed, and the simple slope text reports two-tailed `p = 0.66` for `t = 0.44` (`2 * P(T > 0.44) = 0.6602`). Even under a hypothetical one-tailed test, `t = -1.16` (`p = 0.1234` at `df = 399`) and `t = -0.32` (`p = 0.3746` at `df = 398`) remain well above `0.05`.
3. Degrees-of-freedom sensitivity to missing data: Whether `df` equals `397` (`411 - 10 - 4`), `398` (`402 - 4`), `399` (`403 - 4`), `407` (`411 - 4` under FIML), or `infinity`, the two-tailed `p`-value for `t = -1.16` remains between `0.2460` and `0.2467`, and for `t = -0.32` remains between `0.7490` and `0.7491`. No integer `df >= 1` yields `p < 0.05` for either statistic.

## Limitations & Scope of Verdict

This audit covers only the published canonical JATS XML (`pmc_pmc4315030`), its three tables, and in-text statistical claims. Raw participant microdata, Soper Interaction output logs, and high-resolution regression code were not deposited with the article and could not be re-executed. Because the two `DECISION_P_MISMATCH` findings affect the secondary main-effect rows for parental education (`Mothers' education` and `Fathers' education`) rather than the focal maternal-education interaction (`t = -2.42`, `p = 0.0160`), the primary moderation claim (`Academic achievement × mothers' education`) remains statistically consistent with its reported `t`-statistic, though its `Beta` sign (`0.47` vs `T = -2.42`) also requires clarification. This report documents the deterministic numerical discrepancies observed in the published record without inferring how they arose.
