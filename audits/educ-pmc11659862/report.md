# Audit Report: "Scientists are People too": Biology Students Relate More to Scientists When They are Humanized in Course Materials

- Work ID: `educ-pmc11659862`
- Track: `education-policy`
- DOI: `10.1187/cbe.24-02-0045`
- PMCID: `PMC11659862`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record `pmc_pmc11659862` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11659862&retmode=xml` with SHA-256 `d3b0249ee1b191e397ca408402e6101a434e98dcfd2b7fc10479b8c196be13d8`. The paper reports a randomized, block-design classroom study. Instructors used three DataVersify activities in biology courses. Each activity was assigned one of three treatments: no personal information about the featured scientist (Control), photographs of the scientist (Visual), or photographs plus humanizing details (Humanizing). Students answered the open-ended prompt "Describe how you related to the featured scientist, if at all." The results text reports 5094 responses from 2952 students. Responses were coded into three categories (personal information, research interests, did not relate) and analysed with mixed-effects logistic regression. The paper has one table (Table 1) with nine coefficient rows, and four figures. The article was published on 2024-12-01 in CBE life sciences education. The paper states no conflicts of interest.

## Audited Claims & Verbatim Quotes

The audit covers the nine coefficient rows of Table 1, the treatment-level counts reported in the Results, and the abstract statement that "Students were twice as likely to relate to featured scientists, and related in a greater variety of ways, when course materials included personal, humanizing information." The Results give the overall count as "Overall, there were 5094 responses from 2952 students to the question." The Methods state that models were fit with lme4 using a binomial distribution and that "We calculated odds ratios for each logistic regression." Table 1 is captioned as reporting "Regression coefficient estimates (estimate), standard errors (SE), odds ratios, and significance values." Each verbatim locator used in the sealed checks was produced by `desk.py quote` against the cached JATS text.

## Deterministic Forensic Verification

Five Table 1 rows carry exact printed p values (0.0016, 0.785, 0.00081, 0.00094, 0.020). Each was prepared for the `regression_consistency` kernel with the printed estimate as beta, the printed SE, the printed p, and a normal reference. The kernel tests the Wald statistic against the printed p. Two rows were sealed as REPRODUCED_CLEAN: Visual vs Control for relating to information (p = 0.0016) and Visual vs Control for research interests (p = 0.785). The other three exact-p rows were not sealed. In the source these estimates are printed with a space between the minus sign and the digits, and the kernel's binding check cannot parse that token, so the sign of beta could not be bound as printed. Their values are given below as derived results. Derived values: the Wald z values are 3.147, -0.277, -3.342, -3.298 and -2.330. Over the half-unit rounding box of beta and SE, the two-sided normal p ranges are 0.001553 to 0.001755 (printed 0.0016), 0.776731 to 0.786440 (printed 0.785), 0.000774 to 0.000891 (printed 0.00081), 0.000904 to 0.001047 (printed 0.00094), and 0.019012 to 0.020583 (printed 0.020). Each printed p lies inside its range.

Four Table 1 rows print p as "<0.0001". The regression check does not test inequality operators, so these four rows were not sealed. The derived Wald statistics for these four rows have absolute values between 5.31 and 11.98, which gives two-sided p values far below 0.0001, so the printed inequality is consistent with the derived values. This was not counted as a check.

Odds ratios were recomputed as exp(estimate) for all nine rows, and each printed odds ratio lies within the rounding interval of exp(estimate). For example, exp(0.365) = 1.4405 against printed 1.441, and exp(-0.861) = 0.4227 against printed 0.423. These are derived values and were not sealed.

The treatment-level counts in the Results were checked by sealed count-sum reconciliations. For personal information, the Control, Visual and Humanizing counts (271, 376, 583) sum to the printed total of 1230. For research interests, the counts (611, 698, 456) sum to the printed total of 1765. For the did-not-relate category, the counts (903, 1047, 697) sum to the printed total of 2647. All three were sealed as REPRODUCED_CLEAN with claim_consistency in flow mode. Each category total is a count of responses across the three treatments, and each response belongs to one treatment.

The printed percentages in the Results reproduce with treatment denominators that are uniquely determined by the printed counts. The Control denominator is 1620, the Visual denominator is 1924, and the Humanizing denominator is 1550. These values are derived, not printed. They sum to 5094, the printed total number of responses. Under these denominators all twelve printed percentages match to two decimal places: 16.73, 19.54, 37.61, 55.74, 54.42, 44.97, 37.72, 36.28, 29.42, 24.15, 34.65 and 51.96.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested by the count-sum checks is that each response is assigned to exactly one treatment, so the per-treatment counts for a category should add to the category total. The diagram shows this partition. For each of the three categories the printed counts add exactly to the printed total, so the sensitivity of the sums to rounding is zero, because the counts are integers. The Wald checks have a rounding sensitivity that was computed from half a unit of the last printed decimal for beta and SE. Among the five exact-p rows, the widest range relative to the printed value is for the research-interests Humanizing vs Visual row, where the range 0.000904 to 0.001047 around the printed 0.00094 spans about 15% of that value. The Visual vs Control research-interests row has the narrowest range, about 1% of its printed value. No counterfactual value was required because no check failed.

## Falsification Checks & Alternative Explanations

Several statements in the paper were compared with the printed numbers and are reported here without being counted, because each depends on an interpretation or a denominator the paper does not state.

First, the abstract says students "were twice as likely to relate to featured scientists." The printed numbers support a ratio of about 2.25 for relating to personal information (Humanizing 37.61% against Control 16.73%, with derived denominators). The ratio for any relating, computed as one minus the did-not-relate rate, is about 1.24 (Humanizing 55.03% against Control 44.26%). The abstract statement is therefore supported for one category and not for relating in general. This is recorded and not counted.

Second, the Results state that "only 59.5% of students related to the featured scientist" in the most effective treatment. The printed Humanizing counts give 697 did-not-relate responses out of 1550 derived responses, or 853 related responses, which is 55.03%. The 59.5% figure cannot be reproduced from the printed numbers. The text switches between students and responses, and the denominator for 59.5% is not stated. The discrepancy is recorded and not counted.

Third, the Results describe the odds of not relating in the Humanizing treatment as "halved" compared with the other treatments. The printed odds ratios are 0.423 against Control and 0.549 against Visual, so the reduction is about 58% and 45% respectively. The wording is an approximation and was not counted.

Fourth, the four "<0.0001" p values were not sealed because the regression check does not test inequalities. The derived values are consistent with the printed inequality. The paper does not state whether the p values come from Wald tests or likelihood-ratio tests. The two exact p values that were sealed are consistent with the Wald normal reference used in those checks, and that is the basis on which they were counted.

Fifth, the paper reports random effects for student ID nested within course and for the DataVersify activity. Those random-effect variance estimates are not printed, so the analysis cannot be re-fitted. The verification uses only the printed estimates, SEs and p values.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the arithmetic of Table 1 and the Results counts. Five substantive checks were sealed: two Wald p-value checks on exact printed p values and three count-sum reconciliations. The verdict does not cover the mixed-effects model itself, because the random-effect estimates and the raw response data are not available. It does not cover the qualitative coding, which was not reproduced. The four "<0.0001" rows, the three unsealed exact-p rows and the odds ratios were verified only as derived values, not as sealed checks. The figures were not read, and no number in this report comes from a figure. The supplement referenced for the institution list (Supplemental Table S5) is not present in the source record. The discrepancies about the abstract "twice as likely" wording and the 59.5% figure are recorded above and are not counted against the verdict. Every number in this report is either printed in the source, derived from printed values by the calculations described above, or read from the sealed kernel outputs.
