# Audit Report: Changes in actigraphy-assessed sleep from childhood to adolescence: The role of neighborhood socioeconomic disadvantage.

- Work ID: `appl-pmc12609179`
- Track: `applied-econ`
- DOI: `10.1016/j.sleh.2025.04.002`
- PMCID: `PMC12609179`
- Journal: Sleep health

## Target Work & Canonical Source Anchors

- `pmc_pmc12609179` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12609179&retmode=xml` (SHA-256: `f2955774b61d3e0490c2a26c89217a8c7a70c6ec865b9f7d233ff308f300aee4`)

The target is a longitudinal observational study of 339 youth from small towns and semirural areas in Alabama and neighboring regions. Childhood sleep was measured with wrist actigraphy at three waves (ages 10 to 12), and adolescent sleep at one follow-up 6 to 8 years later. Only 167 youth had valid adolescent actigraphy. Neighborhood disadvantage is a z-scored tract-level index. The paper reports three tables: Table 1 (descriptives and race t-tests), Table 2 (sleep efficiency models) and Table 3 (long wake episodes models). The sleep duration models are in an online appendix that is not in the cached full text. The precheck found three tables, two figures, one supplement reference, and no retraction, expression of concern or prior scrutiny notice. The quotes were taken from the cached copy of that record.

## Audited Claims & Verbatim Quotes

The primary claims are that childhood neighborhood disadvantage predicts smaller improvement in sleep efficiency and a smaller decline in long wake episodes from childhood to adolescence, that these effects remain after family income-to-needs and parent education are added, and that the long wake episode effect differs by race. Verbatim anchors used by the sealed checks include the Results sentence "In model 1, childhood neighborhood economic disadvantage was associated with smaller increases in sleep efficiency from childhood to adolescence ( p = .002)", the Table 2 row "Neigh. disadvantage -0.79 ** 0.25 -0.67 ** 0.23 -1.17 *** 0.27", the Table 3 row "Neigh. disadvantage 0.13 * 0.05 0.10 * 0.04 0.28 *** 0.07", and the sex-difference sentence "Compared with girls, boys experienced shorter sleep duration, t (316) = 3.02, p = .003". Each quote was extracted with the routine quote tool, and each sealed check binds its numbers to an exact token inside the quote.

Run count: 13 rows were recomputed, 12 were sealed, and 1 (the Model 1 race row) was withdrawn from the sealed set as described below. Each sealed row either recomputes a printed p from printed statistics or recomputes a p from a printed coefficient and its standard error. Rows that could not be sealed are listed in the examination inventory of the proof and described below.

## Deterministic Forensic Verification

Three sex-difference t statistics were recomputed with the nhst kernel. Each uses the printed t and the printed degrees of freedom, and the printed p is compared with a two-sided p from the t distribution. The paper does not name the test used for the sex comparisons, but the degrees of freedom are printed, so the p depends only on the printed values.

Ten regression rows were recomputed with the regression_consistency kernel (nine are sealed) from a printed coefficient, its standard error, and a printed p. The models were fit in Mplus with full-information maximum likelihood across 339 youth and 41 census tracts, and their residual degrees of freedom are not printed. A normal reference was therefore declared for these rows. The kernel was given the printed decimals of each value, so the rounding band reported below is the interval of p values compatible with every printed value at its printed precision.

| Check | Printed statistic | SE | Printed p | p from printed values | Band from rounding |
|---|---|---|---|---|---|
| chk-sex-sleep-duration-childhood-t316 | t(316) = 3.02 | n/a | 0.003 | 0.00273 | t statistic printed exactly |
| chk-sex-sleep-efficiency-childhood-t316 | t(316) = 2.19 | n/a | 0.029 | 0.02925 | t statistic printed exactly |
| chk-sex-sleep-duration-adolescence-t165 | t(165) = 2.86 | n/a | 0.005 | 0.00478 | t statistic printed exactly |
| chk-t2-eff-m1-neigh-p002 | B = -0.79 | SE = 0.25 | 0.002 | 0.0016 | 0.0012 to 0.0021 |
| chk-t2-eff-m2-inr-p03 | B = 0.7 | SE = 0.32 | 0.03 | 0.0287 | 0.0252 to 0.0325 |
| chk-t2-eff-m2-neigh-p004 | B = -0.67 | SE = 0.23 | 0.004 | 0.0036 | 0.0027 to 0.0047 |
| chk-t2-eff-m3-interaction-p059 | B = 1.12 | SE = 0.59 | 0.059 | 0.0577 | 0.0545 to 0.0609 |
| chk-text-eff-nosES-interaction | B = 1.435 | SE = 0.493 | 0.004 | 0.0036 | 0.0036 to 0.0037 |
| chk-t3-lwe-m1-neigh-p010 | B = 0.13 | SE = 0.05 | 0.01 | 0.0093 | 0.0027 to 0.0230 |
| chk-t3-lwe-m1-race-p001 | B = -0.52 | SE = 0.16 | 0.001 | 0.0012 | 0.0007 to 0.0018 |
| chk-t3-lwe-m2-neigh-p021 | B = 0.1 | SE = 0.04 | 0.021 | 0.0124 | 0.0027 to 0.0348 |
| chk-t3-lwe-m3-interaction-p001 | B = -0.36 | SE = 0.1 | 0.001 | 0.0003 | 0.0001 to 0.0007 |

All 12 of these rows reproduce. Two further checks, both findings, cover the gender shares in the Methods sentence "The final analytic sample included 339 youth who lived across 41 census tract neighborhoods in childhood (53.6% male, 46.4% female". Each share was tested as the mean of a 0/1 variable over 339 people at three decimals. Neither is possible: 181 and 182 males give 53.39 and 53.69 percent, and 157 and 158 females give 46.31 and 46.61 percent. Fourteen checks were sealed in total, 12 reproducing and two findings (severity tier 3).

The closest rows to a significance threshold are the Model 3 sleep efficiency interaction (p = .059, near .05), the Model 2 income-to-needs coefficient (p = .03), and the Model 2 long wake episode neighborhood effect (p = .021). For these rows the printed p lies inside the rounding band, but the band is wide: for the long wake episode Model 2 row it runs from .0027 to .0348, so the printed p does not pin down the statistic closely. For the Model 3 interaction, the printed p of .059 corresponds to a normal p of .0577 from the point estimate, and the band from rounding is .0545 to .0609. The narrowest bands are the sex comparisons, which use exact printed t statistics, and the interaction row without family SES.

The same rows were rerun with a t reference of 100 residual degrees of freedom, a benign alternative the paper does not rule out. Nine of the ten rows keep their printed p inside the rounding band under that reference. The Model 1 race row does not: its point p becomes .0081 and its band .0076 to .0086 excludes the printed .007. Because the residual df are not stated, that row was withdrawn from the sealed set rather than sealed or treated as a finding. The Model 3 interaction moves to .0605 under the t reference and stays inside its band of .0573 to .0639.

Table 1 race t-tests were recomputed from the printed means and standard deviations with the header group sizes of 122 Black and 216 White youth, using both Student and Welch forms. The income-to-needs row (printed p below .001) reproduces, with t = -7.35. For the sleep rows the recomputed values differ from the printed values. Childhood sleep duration gives p = .028 (Student) or .024 (Welch) against a printed .033. Childhood sleep efficiency gives .534 or .530 against .548. Childhood long wake episodes give .216 or .216 against .241. The adolescent rows give p values near .00005 or below against printed values of .005, .002 and .004. These rows were not sealed. The paper discloses missing data for each of these variables (6% for T1 sleep, 51% for T2 sleep), and the per-group n behind each printed p is not stated. Using the header group sizes is an assumption that the paper does not state, so the discrepancy is not deterministic and is not a finding under the uniform rule.

The Table 1 full-sample means were checked against the weighted averages of the Black and White means as a conservation test. The check requires the n behind each full-sample mean, and the paper discloses missing data for every childhood and adolescent variable without printing that n. The result is inconclusive and was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism at the center of the neighborhood claim is the coefficient on neighborhood disadvantage in each model. In Table 2 Model 1 the coefficient is -0.79 (SE 0.25) per standard deviation of disadvantage, and the sleep efficiency section converts that into a contrast of 0.90 minus 0.56 = 0.34 baseline SD between youth one standard deviation below and above the mean. Using the baseline SD of sleep efficiency printed in Table 1 (5.81 for the full sample) and the same convention that reproduces the race contrast (2.27 / 5.81 = 0.39, which matches the printed 1.11 minus 0.72), the printed coefficient gives 2 x 0.79 / 5.81 = 0.27 SD for the two-SD contrast. The 0.34 figure would require a coefficient of about 0.99 at the same baseline SD, against the printed -0.79 with a rounding band of plus or minus 0.005.

The difference may come from how the change scores are evaluated. The models include the T1 value of each outcome as a level-1 predictor, and the paper does not state the T1 level at which the high and low contrasts were evaluated. If the contrasts are evaluated at different T1 means for the two neighborhood groups, the change difference shifts by (0.42 minus 1) times that T1 difference, so the 0.34 figure cannot be reproduced from the printed coefficient alone. For that reason it is reported here and not sealed as a finding.

The long wake episode contrasts show the same kind of gap. The printed race coefficient of -0.52 divided by the baseline SD of 1.78 gives 0.29 SD, while the text reports 0.95 minus 0.77 = 0.18. Dividing by the adolescent SD of 1.38 gives 0.38, which also does not match. The Black Model 3 contrast (0.40 SD) reproduces with the adolescent SD of 1.38 but not with the baseline SD of 1.78 (0.31). The SD denominator is therefore not applied consistently across the text, and these contrasts were not sealed.

The stated Black simple slope in the sleep efficiency Model 3 (0.56 versus 1.06 SD) also differs from the printed Model 3 coefficients. The neighborhood coefficient of -1.17 across two standard deviations gives 0.40 SD for Black youth, not 0.50. The text figures may come from the model without family SES, which the paper does not print. The interaction from that model (B = 1.435, SE = 0.493, p = .004) is sealed on its own printed statistics.

## Falsification Checks & Alternative Explanations

Each sealed row was tested against the benign alternatives the paper does not rule out. For the sex comparisons, the printed degrees of freedom fix the reference distribution, and a one-tailed reading would give a p near .0014, which does not match the printed .003, so the two-tailed reading is the one consistent with the print. For the regression rows, the alternative reference distributions were compared. Under a t reference with 100 residual df, nine sealed rows keep their printed p inside the rounding band, and the Model 1 race row does not, so it was withdrawn. The rounding bands already include the stated precision of each coefficient.

Two alternative explanations for the Table 1 gaps were considered. The first is a different variance assumption: Student and Welch forms both fail to reproduce the printed childhood sleep duration p, so the choice of test does not account for the gap. The second is a different group size: the adolescent gaps close only if the per-group n is far below the header n, and the paper gives no per-group n for those analyses. Both alternatives depend on something the paper does not state, so neither is treated as settled.

The gender percentages in the Methods (53.6% male, 46.4% female) reproduce on a denominator of 338, not the 339 stated in the same sentence. A female count of 157 gives 46.4% on 338 (46.45%) and 46.3% on 339 (46.31%). No integer count over 339 produces 46.4%. The Table 1 footnote explains one missing race value, which accounts for the race percentages on 338, but it does not mention gender. Both gender shares are therefore sealed as findings against the stated 339. The likely explanation is that the participant with missing race is also missing gender, but the paper does not say so.

The paper also gives two counts of follow-up participation: 167 of 339 youth "also participated in the adolescent assessment", and 199 of 339 participated "with 167 of 199 having valid actigraphy data". The 199 figure is consistent with 167 valid records plus 32 without valid data, so the two statements can both be true, but the first sentence labels the valid count as participation. The reported attrition figure of 51% missing adolescent sleep data follows from 167 valid records out of 339. This is recorded as an unclear definition and not sealed.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on the two gender shares only, a 0.1-point difference in the sample description that does not enter any model result. The other 12 sealed rows reproduce: three sex-difference t statistics and nine regression rows that pair a printed coefficient and standard error with a printed p in Tables 2 and 3 or in the Results text. The audit does not cover the whole paper. The sleep duration models in Table A9 and the other online appendix tables (A1 to A8) are not in the cached full text, so no appendix row was checked, and the Table A9 duration results are unavailable to this audit.

The Table 1 race t-tests, the Table 1 weighted-mean conservation checks and the neighborhood race p values were not sealed because the per-group sample sizes are not printed. The SD-unit effect sizes in the text were not sealed because they depend on an SD denominator and a T1 covariate convention that the paper does not state. The follow-up count wording was not sealed because the paper does not define the two groups. These items are listed in the examination inventory with their reasons. They are recorded as open items and do not change the sealed rows.

All quantities in this report are either printed in the paper or derived from printed values with the formulas stated above. Rounding bands were computed from the printed decimals, and no band is asserted without its computation. The findings concern the printed numbers only. They do not address the causal claims of the paper, which the design cannot test.
