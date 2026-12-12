# Audit Report: Policy stringency and mental health during the COVID-19 pandemic: a longitudinal analysis of data from 15 countries.

- Work ID: `psyc-pmc9023007`
- Track: `psych-behavior`
- DOI: `10.1016/s2468-2667(22)00060-3`
- PMCID: `PMC9023007`
- Journal: The Lancet. Public health

## Target Work & Canonical Source Anchors

- `pmc_pmc9023007` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9023007&retmode=xml` (SHA-256: `80c01fe43173d2aba47d084eba267750379f30a8f84fe68b16db7f40ab03ae99`)

The target is a 2022 article by Aknin and colleagues that estimates linear regression associations between a policy stringency index and psychological distress across fortnightly survey waves in 15 countries. The printed sample size in the main table is 432,642. The methods state that the models include country fixed effects and that standard errors were clustered at the country level. The precheck found one table, four figures, one supplement entry (an OSF data deposit link), and 21 reference DOIs. The reference check returned HTTP 429 and was not completed, so no citation integrity result is reported here. The figures and the appendix were not read.

## Audited Claims & Verbatim Quotes

The main table reports, for the stringency index in Model 2, a coefficient of 0·088 with a 95% CI of 0·024 to 0·151 and a p value of 0·0107. For Model 5 it reports a coefficient of −0·136 with a 95% CI of −0·214 to −0·058 and a p value of 0·0022. The table locator used for both checks is the table-wrap element `.//table-wrap[@id='tbl1']`, which contains the row text for these coefficients. The methods locator is `.//sec[@id='cesec20']`, which states: "we clustered SEs at the country level." The source locators were produced with `desk.py quote`; the display of the table locator is truncated after the Model 5 lower bound.

A third printed value, the daily COVID-19 deaths coefficient in Model 2 (0·047, 95% CI 0·022 to 0·071, p 0·0014), was also extracted. It is discussed below but is not one of the counted checks.

## Deterministic Forensic Verification

Two checks were counted, both of type `nhst`. The printed coefficient and CI are treated as printed values. The standard error is derived as (upper bound minus lower bound) divided by two times the 0.975 quantile of the t distribution with 14 degrees of freedom, which is 2.1448. The t statistic is the printed coefficient divided by that standard error. The two-sided p value is taken from the t distribution with 14 degrees of freedom. The 14 degrees of freedom are an assumption: 15 countries with country-level clustering, using G minus 1. The paper does not state the degrees of freedom.

Model 2, stringency index (`chk-1`): the derived standard error is 0.02961, the derived t statistic is 2.9723, and the recomputed p value is 0.01009. Allowing each printed value to vary by half of its last printed decimal gives a range of 0.00931 to 0.01092, which contains the printed 0·0107. The kernel verdict is REPRODUCED_CLEAN. The point recomputation differs from the printed value by about 0.0006, which is inside the rounding range.

Model 5, stringency index (`chk-2`): the derived standard error is 0.03637, the absolute derived t statistic is 3.7396, and the recomputed p value is 0.0022. The rounding range is 0.00204 to 0.00237, which contains the printed 0·0022. The kernel verdict is REPRODUCED_CLEAN.

The statistics used in these two checks (standard error, t statistic) are derived, not printed. The coefficients, CIs, and p values are printed. No value was read from a figure image.

Not counted: the Model 2 deaths coefficient (printed 0·047, CI 0·022 to 0·071, p 0·0014). Under the same method the derived p value is 0.00105, with a rounding range of 0.00082 to 0.00134. The printed 0·0014 lies outside that range. This is recorded as a discrepancy only. Possible explanations include a different degrees-of-freedom convention, the multiple-imputation procedure the paper describes, or a transcription difference, and none of these was tested. The Model 1 stringency p value printed as 0·0001 is compatible with a convention that floors small p values, since the derived value is about 0.00003; this was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the derivation chain used in the two checks. The sensitivity to the reference distribution is computed as follows. With 13 degrees of freedom, the Model 2 p value is 0.01036 and the Model 5 p value is 0.00235. With 14 degrees of freedom, the values are 0.01009 and 0.0022. Both remain within the printed rounding ranges. With a normal reference distribution, which corresponds to clustering that is not applied to the t reference, the values would be 0.0066 for Model 2 and 0.00063 for Model 5. Those values do not match the printed p values (0·0107 and 0·0022). The agreement with the printed values therefore depends on using a t reference distribution with a small number of clusters. This is the value that reproduced the printed figures: the clustered t reference, not the normal approximation.

No counterfactual was computed for the deaths row, because it was not counted.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the printed p values use a normal reference distribution. This was tested: the normal reference gives Model 2 p equal to 0.0066 and Model 5 p equal to 0.00063, which do not match the printed values. The alternative is rejected for these two rows.

The second alternative is that the printed CIs and p values come from different variance estimators, for example because the paper uses multiple imputation for missing variables. The methods describe multiple imputation, but the pooled variance formula is not printed, so this alternative cannot be tested from the table. It is consistent with the discrepancy in the deaths row, which was not counted.

The third alternative is rounding. The rounding bounds of plus or minus half of the last printed decimal were applied to each coefficient and CI bound, and both counted rows fall inside those bounds.

The methods locator was checked against the cached JATS text. The verbatim quote matches the paper text.

## Limitations & Scope of Verdict

The verdict covers two coefficients from the main regression table, the Model 2 and Model 5 stringency index rows, and their printed p values. It does not cover the other four stringency coefficients, the pandemic intensity coefficients, the R-squared values, the appendix tables (cited as pages 20 and 35), the figures, or the supplementary data deposit, which was not accessed. The degrees-of-freedom value of 14 is the auditor's assumption, not a value printed by the paper. The deaths coefficient discrepancy was not resolved. The reference check was not completed because of an HTTP 429 response. The verdict is limited to internal numerical consistency between printed CIs and printed p values under the stated assumption. It does not assess the causal interpretation, the sample construction, the survey weights, or the choice of controls.
