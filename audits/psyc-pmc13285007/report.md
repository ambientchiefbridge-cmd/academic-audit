# Audit Report: Profiles of parental response, intersectional microaggressions, and mental health problems among sexual and gender minority youth of color.

- Work ID: `psyc-pmc13285007`
- Track: `psych-behavior`
- DOI: `10.1111/jora.70219`
- PMCID: `PMC13285007`
- Journal: Journal of research on adolescence : the official journal of the Society for Research on Adolescence

## Target Work & Canonical Source Anchors

The audited article is a person-centred study of sexual and gender minority youth of color (n = 3187) from the 2022 LGBTQ National Teen Survey. It reports a three-profile latent profile analysis of parental responses to sexual orientation and gender identity, multinomial logistic regressions of profile membership on demographic variables (Table 3), and a moderated linear regression of mental health problems on intersectional microaggressions with profile interactions (Table 4). The analysis software is named as Mplus 8.3.

Source anchors: the JATS full-text XML for PMC13285007 (`pmc_pmc13285007`), pinned in `source_snapshot.json`. The supporting information (Table S1) was not retrieved and no number in this report comes from it. No figure image was used for any number. Registry alignment was not examined because the article reports no registered trial.

Every number below is printed in the article (Table 1 to Table 4 or the text), or derived by arithmetic from printed numbers. Derived values are labelled where they appear.

## Audited Claims & Verbatim Quotes

The checks sealed here use the following printed text. Table 1 (sexual orientation block): "Demographic characteristics of sexual and gender minority youth of color ( n = 3187)" and the orientation rows "Lesbian/Gay 987 (30.97%)" through "Other sexual orientations b 150 (4.71%)". Table 4 (moderation block): "0.56 0.32 0.08" for the Profile 3 difference and "-0.10 0.05 0.04" and "-0.06 0.04 0.14" for the interaction terms. The methods statements used as falsification context are "Table 4 shows results from the moderated linear regression model" and "all analyses in Mplus version 8.3".

Text statements compared with the tables but not sealed: the Results sentence "A majority of participants identified as plurisexual (53.59%), transgender and nonbinary (55.60%)"; the RQ4 sentence "b = 0.22, SE = 0.02, p < .01" (pooled association) against Table 4 "0.22 0.03" for the reference-profile slope; and the RQ4 sentence "b = 0.15, SE = 0.03, p < .01" for the Profile 3 slope.

## Deterministic Forensic Verification

Rows run and sealed. Five checks were run and sealed. Four reproduce and one (chk-5) is a finding:

- chk-1 (contingency): Table 1 sexual orientation block. Eight counts sum to the printed n = 3187, and all eight printed percentages reproduce at two decimals with that denominator. Sealed and passing.
- chk-2 (regression_consistency): Table 4, Profile 3 difference, beta 0.56, SE 0.32, p 0.08. Within rounding bounds of beta and SE, the normal two-sided p ranges from 0.073 to 0.088, which contains 0.08. Sealed and passing.
- chk-3 (regression_consistency): Table 4, IM x Profile 1 interaction, beta -0.10, SE 0.05, p 0.04. The p range over rounding is 0.020 to 0.084, which contains 0.04. Sealed and passing.
- chk-4 (regression_consistency): Table 4, IM x Profile 3 interaction, beta -0.06, SE 0.04, p 0.14. The p range over rounding is 0.063 to 0.222, which contains 0.14. Sealed and passing.
- chk-5 (grim): Table 1, Other gender identities, printed 283 (8.88%). The footnote says valid percentages were used for gender identity, and the six printed gender counts add to 3178. No whole count out of 3178 prints as 8.88%: 282 gives 8.87% and 283 gives 8.90%. Sealed and failing.

Checks chk-2 to chk-4 are weak tests, because the rounding of beta and SE allows a wide range of p-values.

Rows that were run but not sealed:

1. Table 1, sex assigned at birth (3 categories, valid n 3156), race/ethnicity (7 categories, valid n 3173). All printed percentages reproduce on these block sums. Not sealed: each denominator is a sum of three or more printed counts and cannot be bound with the two-operand sum allowed by the kernel. The footnote states that valid percentages were used for these characteristics, so no shortfall was sealed.
2. Table 1, gender identity (6 categories). Cisgender girl (489), cisgender boy (634), transgender girl (188) and transgender boy (615) reproduce on the block sum 3178 (15.39, 19.95, 5.92 and 19.35). Nonbinary (969) reproduces only on 3187 (969/3187 = 30.40%; 969/3178 = 30.49%). Other gender identities (283) reproduces only on 3187 (283/3187 = 8.88%; 283/3178 = 8.90%). The two rows therefore follow the total N, while the footnote says valid percentages were used for gender identity. A screening pass flagged the four rows that do reproduce on the block sum, and that flag is not confirmed. The Other gender identities row is sealed as chk-5. The Nonbinary row fails by count but is not sealed: the six-term sum 3178 is not a printed number and cannot be bound with the count, and a count-free test passes because 966 of 3178 would also print as 30.40%.
3. Table 3, odds ratios with SE and p (22 predictors by 2 profile contrasts, 44 estimates). Thirty-five printed p-values are numeric and nine are printed as "<0.01". All 35 numeric p-values match the Wald test (OR - 1)/SE within rounding bounds. Twenty of the 35 do not match the Wald test on the log-odds scale; for example, Asian, profile 1 (OR 1.35, SE 0.26) gives p 0.12 on the log-odds scale (range 0.107 to 0.133), against the printed 0.18 (range on the linear scale 0.164 to 0.193). Three of the nine "<0.01" entries also contradict the log-odds test (cisgender girl, profile 3; questioning, profiles 1 and 3). Not sealed: the paper names Mplus 8.3 and does not state the odds-ratio test, and the kernel cannot bind OR - 1 or ln(OR) to printed numbers.
4. Table 4, entries printed as "<0.01" (intercept, Profile 1 difference, IM slope in Profile 2). Hand check: z = 25.4, 5.63 and 7.33, all above 2.58, so the printed "<0.01" is consistent. The kernel cannot take a bound inequality, so no check was run.
5. Table 2, information criteria. Recomputed by hand from the printed log likelihoods, with a parameter count of 12 for one profile plus 7 for each added profile, and N = 3187. AIC, BIC and SABIC reproduce within 0.01 for all six models, which is the rounding limit of the log likelihoods. The entropy range printed in the Results (0.91 to 0.95) matches the table. No kernel mode applies to information criteria.
6. Results RQ3 means and effect sizes. The printed differences are exact differences of printed means (7.95 - 6.37 = 1.58; 7.95 - 6.57 = 1.38; 6.37 - 6.57 = -0.20). Cohen's d recomputed from the printed SDs (pooled SD 3.27, 3.25 and 3.31) gives 0.48, 0.42 and -0.06, which match the printed values. No kernel mode applies to means; recorded as a hand check.

Text-to-table comparisons. Two cases are not sealed. First, RQ4 gives the pooled association as b = 0.22, SE = 0.02, while Table 4 prints SE = 0.03 for the reference-profile slope. The two are from different models (the pooled association is estimated before the profile interactions are added, and its covariates are not stated), so they are not the same quantity. Second, the RQ4 Profile 3 slope of 0.15 is the printed slope 0.22 plus the printed interaction -0.06, which is 0.16 at the printed values. The rounding bounds of the two inputs run from 0.150 to 0.170, so 0.15 is inside the bounds and is not a discrepancy.

Count-only sums, not substantive: the participant flow 17,578 - 11,459 - 47 - 911 - 1,974 = 3,187 closes exactly. The reported sample sizes of the covariate models are 2879 (Table 3) and 2857 (Table 4), which are 308 and 330 below 3187. The text does not state why, so no check was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed counts sum to exactly 3187, the printed total, so the percentages are determined by that denominator. Lesbian/Gay (987) reproduces its printed 30.97% only at a denominator of 3187; at 3186 or 3188 that row fails, so no alternative total is consistent with all eight rows. For the Table 4 checks, the kernel's rounding bounds are the printed half-units of beta and SE (0.005 for two decimals). Under those bounds the normal two-sided p for chk-2 spans 0.073 to 0.088, for chk-3 spans 0.020 to 0.084, and for chk-4 spans 0.063 to 0.222. Each printed p lies inside its range, so a rounding-based explanation is not needed.

For the unsealed Table 3 p-values, the two candidate tests give different answers in the same table. Under the linear odds-ratio test the printed p-values agree in all 35 numeric rows. Under the log-odds test they agree in 15 of 35. A correction for multiple comparisons can only raise p. It therefore cannot explain printed values that are lower than the log-odds test gives, such as other racial/ethnic minority youth in profile 3 (OR 0.50, SE 0.21): printed p 0.02, against about 0.10 on the log-odds scale. The paper does not state its odds-ratio test, so the choice is not determined by the text.

For the Table 1 gender rows, the two candidate denominators are 3178 (the valid-n sum, stated by the footnote) and 3187 (the total). The four rows that fit 3178 and the two rows that fit 3187 cannot both follow one denominator. The difference is a 0.09-point shift in Nonbinary (30.40 vs 30.49) and 0.02 in Other gender (8.88 vs 8.90).

## Falsification Checks & Alternative Explanations

For chk-1, the required falsification context is the Table 1 footnote, which lists sex assigned at birth, gender identity and race/ethnicity as the characteristics with missing values and used valid percentages. Sexual orientation is not in that list, and its counts sum to the printed total, so the total is the stated denominator for that block.

For chk-2 through chk-4, the methods statement that Table 4 is a moderated linear regression, and the statement that all analyses were run in Mplus 8.3, support a linear model with a normal (Wald) test. Table 4 prints no degrees of freedom, and the regression is estimated on 2857 cases, so the normal reference is used. Recomputed with a t reference on 2853 degrees of freedom, each of the three p-values changes by less than 0.0002.

For chk-5, the full sample of 3187 was tested as the alternative denominator. It gives the printed 8.88%, but it contradicts the footnote, and at 3187 four other rows of the block fail (489 gives 15.34%, printed 15.39%). No single denominator fits the block.

Alternative explanations for the other rows were checked as described above: for the gender rows, the total-N alternative fits the two rows only; for the Table 3 p-values, the log-odds alternative fits 15 of 35 rows and the linear alternative fits 35 of 35. The odds-ratio test is not stated in the text, so no odds-ratio row was sealed.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the JATS full text. It does not cover the supporting information (Table S1), the figures, the raw survey data, or any model not printed in the article. The sealed checks cover the orientation block, three p-values and one gender-identity percentage. They do not test the LPA class solution itself, the BCH mean comparisons (RQ3 beyond the arithmetic above), or the moderation slopes in the text that are not printed in Table 4. The verdict FINDING_CONFIRMED rests on chk-5 alone, a 0.02-point miss in a descriptive table; it does not touch the profile, regression or mental health results. The unsealed items above are listed for transparency and are not counted as passing.
