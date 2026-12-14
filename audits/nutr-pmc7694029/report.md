# Audit Report: Elevated Fat Intake Increases Body Weight and the Risk of Overweight and Obesity among Chinese Adults: 1991-2015 Trends

- Work ID: `nutr-pmc7694029`
- Track: `nutrition-epi`
- DOI: `10.3390/nu12113272`
- PMCID: `PMC7694029`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc7694029` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7694029&retmode=xml` (SHA-256: `1d1c539f783d677f7d06c057897c3b7234d923b17cc2b9aba04d149ba47304e7`)

The target is a cohort analysis by Wang, Wang, Zhang, Popkin and Du (Nutrients, 2020) of the China Health and Nutrition Survey (CHNS). The paper uses ten survey waves from 1991 to 2015. Its descriptive Table 1 and Table 2 print four waves (1991, 2000, 2011 and 2015). The multivariable outcome analysis uses 14,562 adults aged 20 to 60 years with 55,732 observations, both figures as printed in the Methods. Table 3 prints random-effects regression coefficients for total fat intake and percentage of energy from fat, and one set of relative risks for a high-fat diet (energy intake from fat above 30 percent). The audit used only the JATS full text in the local cache. The precheck reports one supplement file, which was not reviewed, and the cache holds no supplementary tables S1 to S15 that the text cites. Figure 1, cited in the Methods, was not used as a source of values.

## Audited Claims & Verbatim Quotes

The audit tested four printed quantities, each extracted with `desk.py quote` and verified against the source:

1. Table 3, overweight and obesity, overall RR: `Average 1.13 1.04-1.23 0.003`. The Results text repeats the estimate as "RR = 1.13, 95% CI: 1.04-1.23".
2. Table 3, Model 1, body weight, average coefficient: `Average 0.030 0.018-0.041 <0.0001`.
3. Table 1, sex composition: `Men 3139 (46.8) 3448 (47.5) 4011 (46.1) 4210 (45.1)` with `Total 6712 7258 8692 9338` and women counts `3573 (53.2)`, `3810 (52.5)`, `4681 (53.9)`, `5128 (54.9)`.
4. Table 1, age: `Average 37.6 (10.9) 40.5 (10.4) 44.2 (10.5) 44.4 (10.1)`, with men 2011 `44.4 (10.5)` and women 2011 `44.0 (10.6)`.

The Methods sentence used for the RR check is "estimated the relative risks (RRs) and 95% confidence intervals (CIs) from regression coefficients". The Methods sentence used for the regression check is "We used longitudinal random-effects (random intercept) linear regression models (xtreg, Stata command)". The Methods sentence used for the sample-wave checks is "We used 10 waves of CHNS data in all our analyses but presented only four waves of data in the descriptive Table 1 and Table 2 for brevity."

## Deterministic Forensic Verification

Four checks were run. Each uses printed values from the source, and each derived value is labelled as derived in the counterfactual summary of its check. No value was read off a figure image.

- `chk-table3-overall-rr-ci-midpoint` (`table_ratio_and_subgroup`, log-ratio midpoint): printed RR 1.13 with CI 1.04 to 1.23. Derived log-scale midpoint 1.1310, linear midpoint 1.1350, log-scale SE 0.0428, log asymmetry z of -0.021. Verdict REPRODUCED_CLEAN.
- `chk-table3-model1-weight-coef-ci` (`regression_consistency`): printed coefficient 0.030 with CI 0.018 to 0.041. Derived midpoint 0.0295, SE 0.00587, z of 5.11, two-sided p of about 3.2e-7. The printed table gives p below 0.0001, which the derived value satisfies. Verdict REPRODUCED_CLEAN.
- `chk-table1-sex-share-percentages` (`contingency`): the four wave totals equal the sums of the men and women counts. All eight printed percentages match count over total at one decimal. Verdict REPRODUCED_CLEAN.
- `chk-table1-2011-age-subgroup-mean` (`table_ratio_and_subgroup`, subgroup mean conservation): derived sample-weighted mean 44.185 against printed total 44.2. Verdict REPRODUCED_CLEAN.

Four text statements were also recomputed by hand from the printed tables, and each matches within the printed precision: men body weight rose from 59.2 to 69.3 kg (10.1 kg, text 10.1); women from 52.8 to 59.1 kg (6.3, text 6.3); men's overweight plus obesity rose from 9.7 to 41.9 percent (text: more than quadrupled; derived ratio 4.32); women's from 14.7 to 33.5 percent (text: more than doubled; derived ratio 2.28). These statements are not separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check produced a discrepancy that counts toward a finding, so no counterfactual value is reported. The sensitivity analysis concerns rounding bands. For the overall RR, the printed p of 0.003 is compatible with the interval once each printed bound carries plus or minus 0.005 rounding: the derived p band is about 0.0018 to 0.0090 (derived). The text's statement that this p is below 0.001 lies outside that band. For the table's Model 1 coefficient, both the midpoint band and the coefficient band are 0.001 wide and overlap. The per-year conversions in the text (12.20, 8.500, 33.50 and 35.60 kg per year) each fall inside the rounding band of the printed daily coefficient multiplied by 365; the text values differ from the product of the printed coefficient and 365 (12.05, 8.40, 33.58 and 35.77), which suggests the conversions use unrounded coefficients. The diagram shows the four recomputations and the source tables they draw on.

## Falsification Checks & Alternative Explanations

The following discrepancies were seen but not counted, under the rules for rounding, text-only, and same-decision p mismatches:

1. Text p values. The Results give p below 0.001 for the overall RR (1.13), the men RR (1.14) and the women RR (1.13). Table 3 prints 0.003, 0.032 and 0.031. Derived p values from the printed intervals are about 0.0043 (overall, band 0.0018 to 0.0090), 0.0358 (men, band 0.024 to 0.050) and 0.0303 (women, band 0.019 to 0.045). All three are below 0.05, so the significance decision is unchanged.
2. Model 2 p labels. Table 3 prints "<0.0001" for women's body weight (derived p about 0.00025, band 0.0002 to 0.0003) and women's BMI (derived p about 0.00019, band 0.0001 to 0.0003). The decision is unchanged.
3. Smoker percentages. Table 1 prints 35.5 (1991) and 26.3 (2015) for average smoking. Sex-weighted values from the printed sex-specific shares and counts are 35.44 and 26.24. Each gap is 0.06 points, below the 0.2-point threshold, and a different smoking-status denominator would explain it.
4. Wording. The Results say the high-fat diet share "more than tripled" from 22.4 to 67.2 percent. The printed ratio is 3.00 with a band of about 2.99 to 3.01, so the wording cannot be settled from rounded values.

Alternative explanations for items 1 and 2 include a different test (for example, a model-based or panel-adjusted p) than the Wald-type interval recomputation; the paper does not state which test the text p values refer to. None of these alternatives changes a significance decision.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the four checks listed above and only the printed values in the JATS full text. The raw CHNS data, the supplementary tables and the figures were not available for recomputation. The p values recomputed from intervals use a normal approximation; the paper's models are random-effects panel regressions, so an exact model-based p would require the underlying data. The audit does not evaluate the causal interpretation, confounding control, measurement of fat intake, or the choice of covariates. Neutral reporting is used throughout: the checks describe printed numbers, their recomputation and the rounding bounds, and make no claim about the paper's intent.
