# Audit Report: Sex-Specific Mediation of Pre-Quit Smoking Reduction: Secondary Analysis of a Randomized Controlled Trial Extending Varenicline Preloading.

- Work ID: `psyc-pmc12539921`
- Track: `psych-behavior`
- DOI: `10.1093/ntr/ntaf100`
- PMCID: `PMC12539921`
- Journal: Nicotine & tobacco research : official journal of the Society for Research on Nicotine and Tobacco

## Target Work & Canonical Source Anchors

The target is a 2025 secondary analysis of ecological momentary assessment (EMA) data from a 3-week medication manipulation period in a double-blind trial of extended versus standard varenicline preloading (parent trial NCT03262662). The paper reports multi-level moderated mediation models and time-varying mediation models of pre-quit cigarettes per day (CPD), split by sex. The printed sample is N = 320. Table 1 gives the cell sizes as females n = 89 (standard) and n = 90 (extended) and males n = 68 (standard) and n = 73 (extended), so 179 females and 141 males.

The canonical source is the PMC JATS XML pinned in `source_snapshot.json`: `pmc_pmc12539921` (`jats_xml`), SHA-256 `fc07cf0fbf719603ef61dbc92c4cae5e24a19893f351c14770a8746564eced12`. The registry record `ctgov_nct03262662` (`clinicaltrials_json`, SHA-256 `9ade0df72da4357e68817626cce7882f041687930cf5c3f106db9f3321dadfcb`) is pinned but was not used for any check in this bundle. The cached record contains two tables (Table 1 demographics and baseline characteristics; Table 2 multi-level moderated mediation coefficients) and four time-varying effect figures. The supplementary material cited in the text (Sections 1 to 6 and Supplementary Figures S1 to S5) is not in the cached record.

Every number used in a sealed check is either printed in the paper or derived from printed numbers by the audit author, as stated in the Deterministic Forensic Verification section. No value was read off a figure image. The time-varying figures were not digitized and contribute no numbers to this bundle.

## Audited Claims & Verbatim Quotes

Three in-text t statistics were audited. For females, the treatment effect on CPD is printed as a t statistic with 2763 degrees of freedom equal to -8.40 with p < .001. For males, the treatment effect on CPD is printed as a t statistic with 2137 degrees of freedom equal to -5.16 with p < .001. The treatment-by-sex interaction on CPD is printed as a t statistic with 176 degrees of freedom equal to 0.90 with p = .37. The verbatim source locators for these three statements are stored in `proof.json` (checks chk-1 to chk-3), each located with `desk.py quote`.

The table-footnote sentences giving the missing-data counts for education (10 of 320), full-time employment (12 of 320) and income (29 of 320) are stored as the source locators for checks chk-4 to chk-6. The methods sentence that supplies the two-tailed alpha of 0.05 and the R version is stored as the methods quote for the three t-test checks. The methods sentence "Lags for missing data-points were not included." is stored as the methods quote for the denominator checks.

Table 2 printed values were not used as kernel inputs for a sealed check. They are discussed below in the falsification section, because no kernel check type in this repository tests the relationships among them.

## Deterministic Forensic Verification

Rows run: six rows were run through kernel checks and sealed. Three rows are the in-text t tests (`nhst`, test type t, two-tailed, alpha 0.05). Three rows are the Table 1 denominator reconciliations (`supplement_conservation`, mode `denominator_conservation`), one per missing-data footnote.

Row 1, females CPD treatment effect: t = -8.40, df = 2763, printed p < .001. The recomputed two-tailed p is 7.0e-17, which is below the printed bound. Verdict REPRODUCED_CLEAN.

Row 2, males CPD treatment effect: t = -5.16, df = 2137, printed p < .001. The recomputed two-tailed p is 2.7e-07, which is below the printed bound. Verdict REPRODUCED_CLEAN.

Row 3, interaction on CPD: t = 0.90, df = 176, printed p = .37. The recomputed two-tailed p is 0.369, which rounds to .37 at the printed precision. Verdict REPRODUCED_CLEAN.

Rows 4 to 6, Table 1 denominators. The printed percentages in Table 1 were converted to subgroup denominators by testing each integer count against the printed percentage at one decimal. The derived denominators are an audit-author step, not printed values. For post-secondary education the printed values 72.3, 67.1, 77.0 and 77.3 reproduce only with denominators 65, 70, 87 and 88 (counts 47, 49, 67 and 68). These four denominators sum to 310, which equals 320 minus the printed 10 missing (chk-4, REPRODUCED_CLEAN). For full-time employment the printed values 52.3, 48.5, 42.5 and 43.2 reproduce with denominators 65, 68, 87 and 88 and sum to 308 = 320 minus the printed 12 (chk-5, REPRODUCED_CLEAN). For income above $50k the printed values 63.9, 60.6, 51.8 and 49.4 reproduce with denominators 61, 66, 83 and 81, which sum to 291 = 320 minus the printed 29 (chk-6, REPRODUCED_CLEAN). For this row a second denominator set, 61, 66, 85 and 79, also reproduces the printed values and also sums to 291, so the check outcome does not depend on the choice.

Sibling rows in Table 1 that were run on the same reconciliation logic: the race categories (Black, White, and Native American, Alaska Native, mixed-ethnicity or other) each reproduce exact integer counts in all four cells, and the counts sum to the cell size in each cell (68, 73, 89 and 90). Hispanic percentages reproduce integer counts in all four cells. No sibling reconciliation failed. Baseline means and standard deviations (CPD, FTCD, age) were not run as GRIM or GRIMMER checks, because at one decimal with n of 68 or more those checks are excluded from the substantive count under the bundle rules.

Sealed checks: 6 of 6 rows run. Substantive verified checks: 6. Overall verdict REPRODUCED_CLEAN. Any value in this section that is not a printed number is derived by the author from printed numbers, and the derivation is stated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each t check is the printed p value. For rows 1 to 3 the printed p values were the bounds used by the kernel, with the printed t statistic and printed degrees of freedom as inputs. Rounding bounds for the printed t values are plus or minus 0.005 on the statistic, which does not move any of the three p values across its printed threshold. For row 3, the printed p = .37 sits at the recomputed value 0.369, so the upper rounding limit on p is 0.375 and the lower limit is 0.365. The recomputed value falls inside that interval.

For the denominator rows, the sensitivity test is whether a different denominator set could reproduce the printed percentages with a different total. For each Table 1 cell the set of feasible denominators was enumerated. For post-secondary education and full-time employment the feasible denominators, once the total missing count is imposed, were unique: the only combination whose cell-level missing counts sum to 10 (education) or 12 (employment) is the one listed above. For income the feasible combinations that sum to the printed 29 missing were two; both are reported above. No alternative denominator set that reproduces the printed percentages sums to a total other than 320 minus the printed missing count.

What value would have reproduced a failing figure is not applicable here, because no row failed.

## Falsification Checks & Alternative Explanations

Table 2 relationships were recomputed from the printed coefficients, to test whether the printed values are internally consistent. Five relationships were run for each of the five mediators. No kernel check type in this repository tests within-model identities, and the claim_consistency interaction mode requires independent group estimates, which the female and male simple slopes from one model are not. For that reason these relationships are reported here and were not counted or sealed.

Relationship A, interaction equals difference in simple slopes. The footnote says the output reflects one multi-level model with slopes shown at each level of the moderator. Under that description the Sex by A-path coefficient should equal the female A-path minus the male A-path. Printed values give craving -0.35 against 0.17; negative affect -0.19 against 0.09; satisfaction -0.18 against 0.18 (sign reversed); reward -0.38 against 0.19; aversion 0.13 against -0.12. The same comparison fails under the reversed sex coding. Alternative explanations the paper does not rule out include a different parameterization, a centered moderator, or a typesetting error in the table. These cannot be distinguished from the printed table alone. The supplementary Section 1 and 2 model output would resolve this, and it was not available.

Relationship B, the same identity for the B-path. The female minus male B-path differences are craving 0.23 against -0.11; negative affect 0.27 against -0.13; satisfaction 0.19 against -0.19 (sign reversed); reward -0.31 against 0.16; aversion 0.48 against 0.36. The same alternatives apply.

Relationship C, indirect effect equals a times b. For females the printed A and B paths were combined by product. Craving gives -0.078 (printed -0.08), satisfaction -0.173 (printed -0.17), reward -0.187 (printed -0.19), aversion 0.055 (printed 0.05). Negative affect gives -0.0008 with rounding bounds from -0.0013 to -0.0004, which does not reproduce the printed 0.01 (confidence interval -0.02 to 0.02). This is a single cell whose printed sign and magnitude do not match its own paths and its neighbors. It is not counted, because the brief excludes single-cell discrepancies that the table itself contradicts, and it is listed here so a reviewer can check the source. For males the product gives craving 0.081 (printed 0.08), satisfaction 0.018 (printed 0.02), reward 0.124 (printed 0.12), negative affect -0.034 (printed -0.03), aversion 0 (printed 0).

Relationship D, index of moderated mediation for craving. The footnote defines the index as the difference between the indirect effects at the two moderator levels. Male minus female printed indirect effects give 0.08 minus -0.08 = 0.16. The product-based value from printed paths is 0.159. The printed index is 0.15 with confidence interval -0.08 to 0.47. Given the rounding of the printed indirect effects, the reproduced range is 0.15 to 0.17, so 0.15 is at the lower edge and is listed as near the threshold, not counted. For negative affect the printed index of -0.01 does not match the male minus female printed indirect effects, which give -0.04 with a rounding range of -0.05 to -0.03. For reward the printed index 0.30 sits at the lower edge of its rounding range of 0.30 to 0.32. Satisfaction (0.19) and aversion (-0.05) match their printed indirect effects.

Relationship E, the direct effect. The printed direct effect of varenicline on CPD is -1.77 with standard error 0.79. The text reports p = .03 for this effect. The ratio gives z = -2.24 and two-tailed p = 0.025, which sits at the rounding boundary between .02 and .03. No printed t statistic or degrees of freedom is available, so this is not a kernel check and is not counted.

Alternative explanations for the Table 1 results. The denominator reconciliations depend on the assumption that the printed percentages were computed from the same subgroup denominators as the printed missing counts. A different convention, for example percentages computed over a denominator that also excludes the 3 participants in a separate category, would change the derived denominators, but the reconciliation holds only for the combinations listed above. The reconciliations do not test whether the missing participants were handled as the methods state, because the cached methods describe missingness only as "Lags for missing data-points were not included."

Alternative explanations for the t tests. The degrees of freedom of 2763 and 2137 are large and consistent with observation-level multi-level models. The reported p values are not sensitive to any plausible change in the denominator of the t statistic at these degrees of freedom. The interaction t of 0.90 is not sensitive either, because its p value changes only if the degrees of freedom fall to the low single digits.

## Limitations & Scope of Verdict

The verdict covers six checks: three in-text t tests and three Table 1 denominator reconciliations. It does not cover the multi-level moderated mediation coefficients in Table 2 as a whole, the time-varying mediation figures, the supplementary sections, the factor analysis of the mCEQ subscales, or the correlation matrix among candidate mediators, which the text reports only as a range. The supplementary material cited in the text was not in the cached record, so claims that depend on it were not checked.

The overall verdict REPRODUCED_CLEAN reflects those six checks only. Table 2 relationships A to E above show printed values that did not reproduce under the identities a reader would expect from a single model. They are reported for a reviewer and were not converted into findings, because no kernel check in this repository tests them and the brief excludes single-cell discrepancies. A reviewer with the supplementary model output could determine whether the discrepancies come from parameterization or from the printed table.

The CT.gov record was pinned but not compared. No registry_diff check was run. No pre-audit retraction, expression of concern or PubPeer notice was flagged by precheck for this paper.
