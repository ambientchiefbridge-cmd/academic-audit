# Audit Report: Role of Diet and Nutritional Supplements in Parkinson's Disease Progression.

- Work ID: `psyc-pmc5610862`
- Track: `psych-behavior`
- DOI: `10.1155/2017/6405278`
- PMCID: `PMC5610862`
- Journal: Oxidative medicine and cellular longevity

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5610862 (source identifier `pmc_pmc5610862`). The paper reports a cross-sectional analysis of 1053 baseline participants with self-reported idiopathic Parkinson's disease from an observational study of complementary and alternative medicine. The outcome is the PRO-PD severity score. Table 1 gives demographics. Table 2 gives multiple linear regression estimates for 40 food items, each in two models: model 1 adjusts for years since diagnosis, age and gender, and model 2 also adjusts for income. Table 3 gives estimates for 30 supplements in the same two-model layout, and Table 4 gives estimates for eight dietary behaviours. The XML contains the abstract, the four tables and the body text. No supplementary file is listed for this paper, and no figure image was examined. All table values were read from the XML table markup.

## Audited Claims & Verbatim Quotes

The audited claims are the printed table values, the Table 1 percentages, and the abstract statements about significance. The quoted table rows used by the sealed checks are:

- Table 1 header: "N = 1053".
- Table 2, fresh vegetables: "-53.2 (7.9) <0.000 (-68.7 to -37.6) -48.9 (8.3) <0.000 (-64.7 to -33.1)".
- Table 2, chicken: "3.3 (9.7) 0.34 (-15.6 to 22.3) 13.4 (9.8) 0.171 (-5.8 to 32.5)".
- Table 2, liquor: "-2.8 (7.7) 0.717 (-17.8 to 12.3) 3.6 (7.7) 0.47 (-11.5 to 18.7)".
- Table 4, "I routinely prepare meals for others.": "-112.8 (29.7) <0.000 (-171.2 to -4.4)" in model 2.
- Table 4, "I cook most of my meals.": "-135.4 (30.3) <0.000 (-194.9 to -5.8)" in model 2.

The Results section states that "Of the 1307 participants with parkinsonism, 1053 were identified as having a diagnosis of idiopathic PD". The abstract states that "All analyses were adjusted for age, gender, and years since diagnosis", and that "Foods associated with more rapid PD progression include canned fruits and vegetables, diet and nondiet soda, fried foods, beef, ice cream, yogurt, and cheese ( P < 0.05)." The Results section also states that 93.5% of participants were in Hoehn and Yahr stages 1 to 3.

## Deterministic Forensic Verification

Nine checks were sealed. Four are substantive contingency checks on the Table 1 blocks, and all four pass. Five are regression checks, and all five fail.

Table 1 percentages were recomputed as count divided by N = 1053 and rounded to the printed decimals. All 21 printed cells reproduce: sex (44% and 53%), ethnicity (six cells, for example 978/1053 = 92.88%, printed 92.9%), income (seven cells, including 137/1053 = 13.01%, printed 13%) and Hoehn and Yahr (six cells). The Results statement of 93.5% equals (522 + 171 + 292) / 1053 = 93.54%, so it is consistent with Table 1.

The five failing checks use a normal reference for the 95% interval and the p-value. With N = 1053 residual degrees of freedom the t critical value is 1.962, within 0.002 of 1.96, so the choice changes no sealed result. The derived values are:

- Fresh vegetables, model 2 (chk-t2-fresh-veg-model2): the printed interval half-width is 15.8. An SE of 8.3 requires a half-width of at least 1.96 x 8.3 = 16.3 at any residual degrees of freedom, because the t critical value is never below 1.96. The half-width implies an SE of about 8.06. This check fails for every df.
- Table 4, "I routinely prepare meals for others.", model 2 (chk-t4-routine-model2): the printed midpoint of (-171.2, -4.4) is -87.8, but the estimate is -112.8. The estimate with SE 29.7 gives an expected interval of about (-171.0, -54.6). The lower limit agrees and the upper limit does not. This check fails for every df, because a symmetric interval must be centred on its estimate.
- Table 4, "I cook most of my meals.", model 2 (chk-t4-cook-model2): the printed midpoint of (-194.9, -5.8) is -100.4, but the estimate is -135.4. The expected interval is about (-195.8, -75.0).
- Chicken, model 1 (chk-t2-chicken-model1-p): the estimate 3.3 with SE 9.7 gives z = 0.340 and a two-sided p of about 0.73. The printed p is 0.34. Any residual df gives a p of at least 0.73, so the mismatch holds at every df.
- Liquor, model 2 (chk-t2-liquor-model2-p): the estimate 3.6 with SE 7.7 gives z = 0.468 and a two-sided p of about 0.64. The printed p is 0.47. Any residual df gives a p above 0.6.

Every other row of Tables 2, 3 and 4 was run by hand under a rounding-bound test. That test asks whether some values within the printed rounding limits of the estimate, SE, interval limits and p-value satisfy the normal-theory relations. The 156 regression rows are 80 rows in Table 2, 60 rows in Table 3 and 16 rows in Table 4. All 156 intervals contain their printed estimate. Rows that fail only inside the rounding limits are treated as non-findings. Three rows fail the test only at the normal reference and are explained by a residual degrees-of-freedom value the paper does not state; they are listed under unsealed below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The five sealed discrepancies were tested for effects on significance. The fresh-vegetable interval excludes zero under the printed limits and under the limits implied by SE 8.06, so its significance decision is unchanged. The two Table 4 intervals exclude zero under the printed upper limit and under the implied upper limits (-54.6 and -75.0), so both decisions are unchanged. The chicken estimate is not significant under the printed p of 0.34 or the implied p of 0.73. The liquor estimate is not significant under the printed p of 0.47 or the implied p of 0.64. The headline direction of each association therefore does not change under either value, and each sealed check is marked does_not_affect_headline.

Figures in this paper are labelled as printed, derived or read from an image. Printed values are the table cells and abstract numbers. Derived values are z statistics, implied SEs, interval midpoints, normal-theory p-values and degrees-of-freedom ranges. No value was read from a figure image.

Three unsealed interval rows depend on a residual degrees-of-freedom value the paper does not state. Table 2 turkey (model 1, estimate -20.2, SE 18.7, interval -57.1 to 16.7) requires a t critical value between 1.965 and 1.981, which holds for residual df from about 113 to 443. Table 2 turkey (model 2, estimate -10.8, SE 19.2, interval -48.7 to 27.0) requires t between 1.964 and 1.979, which holds for df from about 126 to 647. Table 3 turmeric/curcumin (estimate -47.3, SE 35.6, interval -117.3 to 22.8, p printed 0.186) requires t between 1.964 and 1.972, which holds for df from about 201 to 665. Its printed p fits df from about 83 to 744, so the pair is consistent with one unstated df. The printed N for each model is not given, so these rows are recorded as unsealed.

## Falsification Checks & Alternative Explanations

Each sealed failure has a benign alternative that was tested. The first is a different residual df. This changes the result only for the three df-dependent rows above, where a df of roughly 100 to 650 reconciles the printed interval width. The five sealed failures do not depend on df: a symmetric interval must be centred on its estimate, an interval cannot be narrower than 1.96 SE, and the p-values differ at every df. The second alternative is a different interval method or a bootstrap interval. The paper names no interval method, so this cannot be tested, but it cannot explain a non-centred interval. The third alternative is a transcription or typesetting error. The paper prints no raw data, so the data cannot be used to decide which value is correct. The sealed failures are reported as printed discrepancies.

Table 1 blocks do not sum to N. The sex block sums to 1019, ethnicity to 1022, income to 973 and Hoehn and Yahr to 1030, against N = 1053. The percentages reproduce on 1053, so 1053 is the denominator the paper used. No missing-data count is printed, and the paper does not state that items were missing. These gaps (34, 31, 80 and 23) are therefore recorded as unsealed. The count-sum check was not sealed because the paper does not say whether the categories are exhaustive.

The abstract says that all analyses were adjusted for age, gender and years since diagnosis, and it states that ice cream, yogurt and cheese were associated with progression at P < 0.05. In Table 2 those three foods reach P < 0.05 only in model 2, which also adjusts for income: ice cream 0.015, yogurt 0.046 and cheese 0.026. In model 1 they are 0.064, 0.073 and 0.091. Because the abstract's adjustment statement does not match the model that produced its p-values, this is recorded as unsealed rather than sealed as a mismatch.

The precheck lead list reports 52 estimate-versus-interval leads, of which 30 are printed in the summary and 22 are not. In each lead, the cell read as the estimate is a P value followed by its interval, so the parser compared the P value with the interval. The estimate in each row lies inside its printed interval, and all 156 rows were checked by hand as stated above.

Three printing issues were noted and are not sealed. Many p-values are printed as "<0.000", which cannot be a probability below zero; the intended value is presumably below 0.001. The Table 3 Ginkgo biloba model 2 p-value is printed as "0452". With the decimal point restored it reads 0.452, which agrees with its estimate and SE. The paper states that no adjustment for multiple comparisons was made, so the number of nominally significant food items is not corrected for multiplicity. That choice is a stated method and is not tested here.

## Limitations & Scope of Verdict

The verdict covers only the five regression values listed above. It does not test whether any food or supplement causes a change in Parkinson's disease progression, because the paper is an observational analysis and the checks are arithmetic. The degrees of freedom and the per-model sample sizes are not printed, so rows that depend on them are unsealed rather than tested exactly. Figures 1 and 2 were not examined, and the melatonin and insomnia result given only in the text and Figure 2 is not checked. No supplementary material and no raw data were available. The nine sealed checks are four Table 1 contingency checks and five regression checks. The overall verdict is FINDING_CONFIRMED because five regression values fail, and each is marked as not affecting the headline claims.
