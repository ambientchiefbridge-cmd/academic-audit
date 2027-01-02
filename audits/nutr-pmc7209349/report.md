# Audit Report: Physical activity and risk of cardiovascular disease by weight status among U.S adults.

- Work ID: `nutr-pmc7209349`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0232893`
- PMCID: `PMC7209349`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7209349` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7209349&retmode=xml` (SHA-256: `c011c48a775d3d6e6bd3054284b05be05d49d2aabc247189a45ff4b62f879613`)

The target is a 2020 cross-sectional analysis of NHANES 2007 to 2016 adults aged 30 to 64 years with no history of cardiovascular disease. It relates self-reported physical activity (sedentary, inactive, active) to a high 10-year Framingham risk category (20% or more), separately for normal weight, overweight and obese adults. The Abstract and Table 1 give 22,476 analysed participants, and the Results give 24,913 adults before the risk-information exclusion. The source audited is the JATS XML retrieved from PubMed Central. The publisher PDF was not retrieved. The cached source contains no supplement files. Four tables are present and all four were read in full. No figures are present in the cached source.

## Audited Claims & Verbatim Quotes

The claims checked are the Abstract's odds ratios for overweight and obese adults, the Abstract's normal-weight odds ratio, the Table 3 odds ratios in all three models, the Results sentences that describe those odds ratios, and the Table 4 joint-effect odds ratios. Representative quotes from the cached source:

- Abstract: "Among normal weight adults, individuals who were physically active had lower odds of high 10-year CVD risk (OR = 0.59, 95% CI: 0.28–0.87)."
- Table 3, Model 2 and Model 3 rows: "Inactive 0.68 0.50, 0.82 0.013" and "Inactive 0.74 0.48, 1.13 0.16 0.53 0.45, 0.86 0.01"
- Results: "adults who were inactive were 60% lower odds of high 10-year CVD risk (OR = 0.40, 95% CI: 0.29-0.56)"
- Table 4: "Sedentary Normal weight 0.60 0.47, 0.77 <0.001 Inactive Obese 0.66 0.49, 0.89 <0.001"

## Deterministic Forensic Verification

The bundle holds 11 checks. Five fail and are sealed as FINDING_CONFIRMED. Six pass and are sealed as REPRODUCED_CLEAN. Every odds-ratio interval was run through the log-scale midpoint test, with the printed p value supplied where one is printed, so the kernel also compared each p value with the decision implied by its interval.

Rows run and counted after the final seal:

- Table 3 odds ratios run through the midpoint test: 18 (three models, two contrasts, three weight strata). Flagged: 2. Passed: 16.
- Table 4 joint-effect odds ratios run through the midpoint test: 24. Flagged: 0. Passed: 24.
- Abstract odds ratios run through the midpoint test: 5. Flagged: 2 (0.59, and 0.53, which repeats the flagged Table 3 row). Passed: 3.
- Results sentence odds ratios compared with table cells: 0.40 (normal weight, inactive, Model 3), 0.74, 0.66, 0.50, 0.60, 0.47, 0.22, 0.42 and 0.62. Run through the kernel when sealed; the others were compared by reading the table cell.

Failed checks, with the printed value and the recomputed geometric midpoint of the printed limits:

- `chk_t3_nw_inact_m2`: Table 3, Model 2, normal weight, inactive: 0.68 (0.50 to 0.82). The geometric midpoint is 0.640 and the arithmetic midpoint is 0.660. The log-scale asymmetry statistic is 0.48, and the kernel flags values from 0.35 when the intervals do not overlap.
- `chk_t3_ow_inact_m3`: Table 3, Model 3, overweight, inactive: 0.53 (0.45 to 0.86). The geometric midpoint is 0.622 and the arithmetic midpoint is 0.655. The asymmetry statistic is 0.97. The same row is the Abstract's overweight inactive value.
- `chk_abs_nw_active_or`: Abstract, normal weight, active: 0.59 (0.28 to 0.87). The geometric midpoint is 0.494 and the arithmetic midpoint is 0.575. No table row prints 0.59, and the Table 3 normal-weight active rows are 0.32 (Model 1), 0.46 (Model 2) and 0.40 (Model 3).
- `chk_abs_nw_active_vs_t3`: the same Abstract value, 0.59 (0.28 to 0.87), against the Table 3 Model 3 cell for active normal-weight adults, 0.40 (0.29 to 0.56). The Abstract's other four odds ratios all equal Model 3 cells.
- `chk_results_nw_inactive_label`: the Results sentence attributes OR 0.40 (95% CI 0.29 to 0.56) to inactive normal-weight adults under Model 3. Table 3 prints 0.40 (0.29, 0.56) for the active row and 0.74 (0.48, 1.13) for the inactive row. The two values differ by 0.34, far outside the combined half-unit tolerance of 0.01.

Passed checks: the Table 3 Model 3 active odds ratios for normal weight (0.40), overweight (0.48) and obese (0.50) adults; the Table 3 Model 3 obese inactive odds ratio (0.66, 0.49 to 0.89); the Table 4 Model 3 joint effects for sedentary normal-weight adults (0.60) and sedentary overweight adults (0.99, 0.81 to 1.21). Each passed the midpoint test and its printed p value is consistent with its interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Three failing values are described by the midpoint of their printed limits, and two checks compare a printed value with a table cell. A geometric midpoint is the centre expected for a ratio whose limits are computed on the log scale. The kernel's tolerance is the half-unit of the printed decimal, 0.005 for two decimals, so an interval centre that differs from the printed ratio by 0.04 cannot come from rounding. The differences are 0.040 for Table 3 Model 2 normal-weight inactive and 0.092 for Table 3 Model 3 overweight inactive, and the Abstract value differs from its geometric midpoint by 0.096.

Effect of the defects on the reported inference: the three off-centre values keep the direction and the significance decision printed in each case. The normal-weight inactive interval (0.50 to 0.82) excludes 1.0 under both the printed and the geometric centre. The overweight inactive interval (0.45 to 0.86) also excludes 1.0 under both centres. The Abstract's normal-weight active interval (0.28 to 0.87) excludes 1.0 under both centres, so its printed significance is unchanged. The Results mislabel changes what the sentence says about inactive normal-weight adults, whose Table 3 Model 3 estimate (0.74, 0.48 to 1.13, p = 0.16) is not significant. The Abstract's overweight-and-obese conclusion rests on the active estimates and the obese inactive estimate, which pass, and on the overweight inactive estimate, whose interval also excludes 1.0 under both centres.

Counts implied by the printed values: for the odds ratios, no count is implied. Each failing value is a printed estimate with printed limits, so the recomputation reported above is the sensitivity result.

## Falsification Checks & Alternative Explanations

The log-scale explanation was tested first. The Methods state that the odds ratios and 95% confidence intervals were estimated from separate models, and name Stata 15.1, but do not state that the limits were computed on the log scale or by an exact, profile or bootstrap method. The kernel test uses only the printed limits, so it does not depend on the critical value. A log-scale Wald interval is symmetric on the log scale whatever the degrees of freedom, so the asymmetry is not explained by the design-based degrees of freedom.

A second possibility is a denominator or model difference. Table 3 is stated to come from separate stratified models and Table 4 from a joint model. The Table 3 obese active limit is 0.68 and the Table 4 obese active limit is 0.69. That gap is 0.01, equal to the combined half-unit tolerance, so it is not a finding and is not sealed. The same reasoning applies to the obese active odds ratio 0.50, which Table 3 and Table 4 both print.

The printed p values were also compared with the values implied by the printed intervals. For several Table 3 rows the printed p is larger than the two-sided normal Wald p implied by the interval. For example, normal-weight inactive Model 2 prints p = 0.013, while the interval gives about 0.002. The Methods describe survey-weighted analyses, and the design degrees of freedom are not printed, so a larger p is consistent with a t reference on unstated degrees of freedom. The p values are therefore listed as untested rather than sealed. The kernel checked each p only against the decision its interval implies, and no decision changed.

The text-to-table comparison for the Abstract found one label unit mismatch. The Abstract gives the mean 10-year CVD risk as "9.5 vs. 10.1 vs. 6.3%". Table 2 prints 9.53, 10.13 and 6.30 in points, not percent. The values reproduce the table cells exactly, so the numbers agree and only the unit label differs. The claim-consistency matched mode requires identical units and cannot compare points with percent, so this is reported here and not sealed.

Weighted percentages were not recomputed. Table 1 and Table 2 percentages are population-weighted, while the printed n are unweighted (the footnote says so). A weighted percentage cannot be recomputed from printed counts, so the contingency test does not apply. The category percentages in both tables were added up. All blocks reach 100 within rounding except one: poor diet among normal-weight adults prints No 30.5% and Yes 70.5%, which sum to 101.0%. That pair is unsealed because these are weighted shares without counts and no kernel check tests a sum of percentages. The Table 1 group sizes 6,683, 7,477 and 8,316 sum to the printed 22,476. The survey-weighted means in Table 1 and Table 2 (for example the 8.75 points total) were not treated as substantive because the weights are not printed.

One p value goes the other way. Table 4 Model 3 prints P < 0.001 for inactive obese adults (0.66, 0.49 to 0.89), while that interval gives about 0.006, and Table 3 prints 0.01 for the same figures. It is unsealed because no test statistic is printed and the kernel compares p only with the decision the interval implies.

The interaction P values (P < 0.10, P < 0.001) are not testable from the printed values. The Results percentages for participants with insufficient information (for example 18.3% vs. 10.6%) are weighted, so they are not testable either.

## Limitations & Scope of Verdict

The verdict covers the printed tables, text and Abstract in the cached JATS source. It does not cover the publisher PDF, which was not retrieved, and no figures or supplement files are present in the cache. No NHANES microdata were used. The audit does not refit the survey-weighted logistic models, so the odds ratios are tested only for internal consistency, meaning the symmetry and decision agreement of their printed limits and the agreement between text and table. A failing check is a non-reproduction of a printed value, and it does not establish which value the authors intended or that the underlying data are wrong.

The verdict does not address the causal reading of the association, which the paper itself describes as cross-sectional. Its effect on the conclusion is limited to the values listed above, none of which alters the overweight or obese significance decision printed in the Abstract. The Abstract's normal-weight figure (0.59) is the only value that appears in no table, and it is reported as unmatched rather than as evidence about the underlying data.
