# Academic audit: Housing First supports and racial heterogeneity among older adults (PMC12223365)

## Target Work & Canonical Source Anchors

The target is "Assessing Racial Heterogeneity in 'Housing First' Supports' Effectiveness Among Older Adults Experiencing Homelessness: Evidence From Los Angeles County" by Schachner, Schmidt and Painter, published in The Gerontologist in 2025 (DOI 10.1093/geront/gnaf050; PMCID PMC12223365). The canonical source is the PMC JATS full text. The Methodological Appendix and the Supplementary Tables and Figures (S1 to S4) were not retrieved, and the Los Angeles County HMIS extract is restricted access, so the microdata were not available. Every check in this bundle uses only numbers printed in the main text, Table 1 and Table 2.

The scope of this audit is the arithmetic of the descriptive tables and the text figures that restate them. The regression tables (Tables 3 to 5) print coefficients and standard errors only, with stars, so they are described below but not tested.

![Mechanism of the aggregate return-rate check](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The main audited quantities are the return rates for additional CoC service, Table 1 row "Returned for additional CoC service", and the pooled rates in Table 2A, which are printed for NH White adults (0.40, n = 59,615 service spells) and NH Black adults (0.47, n = 107,443). Both pooled rates were tested as raw, unweighted means over the four age groups printed in Table 1. The Table 2B "Overall" row repeats the Table 1 row exactly, so it is not a separate test.

The printed Table 1 row reads: "Returned for additional CoC service 0.41 (0.49) 0.37 (0.48) 0.43 (0.49) 0.44 (0.50) 0.51 (0.50) 0.42 (0.49) 0.50 (0.50) 0.34 (0.47) 0.43 (0.50)". The printed Service N row reads: "Service N 254,061 26,767 48,760 19,233 33,618 10,785 20,934 2,830 4,131". The analytic-sample statement reads: "Our final analytic sample includes 254,061 CoC service spells nested within 155,558 unique adults."

Text claims were also recomputed from the tables. The text says the Black-White gap is 6 to 9 percentage points within each age group. The computed gaps are 6 (25-44), 7 (45-54), 8 (55-64) and 9 (65+), which matches. The text says that PSH lowers return risk relative to emergency shelter by 17 points for Black adults and 13 points for White adults, which matches Table 2A (0.56 minus 0.39 and 0.48 minus 0.35). By age, the text's 24 and 16 points (55-64) and 29 and 12 points (65+) match Table 2B, and the relative drops of 39%, 33%, 55% and 29% also match.

## Deterministic Forensic Verification

Substantive checks run: 2. Both are subgroup weighted-mean conservation checks with the kernel's table_ratio_and_subgroup mode. The first covers NH White adults, with four age-group subgroups (26,767, 19,233, 10,785 and 2,830 service spells) and a printed overall of 0.40 on 59,615 spells. The second covers NH Black adults, with four subgroups (48,760, 33,618, 20,934 and 4,131) and a printed overall of 0.47 on 107,443 spells. Each is the sibling of the other on the same printed rows, and both were run.

The NH White check gives a weighted mean of 0.4002 (derived), against the printed 0.40. Rounding each printed subgroup mean by 0.005 gives a feasible range of 0.3952 to 0.4052 (derived), which contains 0.40. The NH Black check gives 0.4687 (derived), against the printed 0.47, with a feasible range of 0.4637 to 0.4737 (derived), which contains 0.47. Both checks passed and both are sealed as REPRODUCED_CLEAN checks.

Count-sum reconciliations were computed but are not counted as substantive. The NH White and NH Black age-group Service N and Person N cells sum to the Table 2A totals exactly: 59,615 and 107,443 for Service N, and 37,153 and 60,519 for Person N. The 4 cells for each race sum exactly. Over the printed analytic flow, 363,484 minus the printed exclusions of 54,788, 24,432, 1,915 and 28,288 gives 254,061 (derived), which matches the final Service N.

Partition sums of the categorical rows in Table 1 were computed. Each row should sum to 1 within the rounding bound of half a unit per printed value. Gender sums to 1.01 for all ages (bound 0.02). Veteran status sums to 0.99 for middle-aged NH White adults (bound 0.015). Times homeless sums to 1.02 for all ages and for middle-aged NH White adults (bound 0.03). Focal CoC service type sums to 0.99 for middle-aged NH White adults and 1.01 for retirement-age NH Black adults (bound 0.025). All are inside the rounding bound. No kernel check covers these partitions, so they were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

The printed pooled rates are consistent with the age-group rates and counts. The sensitivity of the White check to rounding is the range 0.3952 to 0.4052 (derived). The sensitivity of the Black check is 0.4637 to 0.4737 (derived). The printed values lie within those ranges, so a different rounding convention would not change the result.

A service-type decomposition of the Table 2B rows was considered and not sealed. Table 2B prints only rates for each focal service type, not counts. The counts can only be approximated from the rounded Table 1 shares. For example, the PSH share of 0.01 among young White adults is a derived count between 134 and 401 spells (from 26,767 times 0.005 to 0.015). That range is too wide to test a weighted mean with confidence, so the check is listed as unsealed.

## Falsification Checks & Alternative Explanations

Both sealed checks pass with margins well inside the rounding tolerance of 0.01: the White gap is 0.0002 (derived) and the Black gap is 0.0013 (derived). The denominators used are the printed Service N values, not the Person N values, because the paper's Table 2A pools spells. Using Person N would need person-level rates that are not printed, so that alternative was not testable.

The following items were not sealed. Each is listed with its computed value and the reason.

1. The text says that "Within these two groups, ~45% of service spells were followed by a subsequent CoC service" for middle-aged and older adults. From the NH White and NH Black cells of Table 1, the combined rate is 48.0% (derived, 84,570 spells). The paper's figure refers to the full sample, which also contains other race groups (87,003 spells, whose counts and rates are not printed). It cannot be tested.
2. The text gives 38% for younger adults and 37% for retirement-age adults in the full sample. The NH White and NH Black cells give 40.8% and 39.3% (derived). The full-sample values include the other groups, so they cannot be tested.
3. The text says PSH and RRH each predict an unadjusted reduction of about 20 percentage points relative to emergency shelter in the full sample. Table 2A gives 16 points for PSH (0.36 against 0.52) and 24 points for RRH (0.28 against 0.52). The word "about" is an approximation, so it is listed as unsealed.
4. The text says the Black-White gap "nearly doubles" among retirement-age adults. The computed gap rises from 6 points (25-44) to 9 points (65+), which is 1.5 times. The ratio of rates rises from 1.16 to 1.27. The statement is not reproduced as worded, but it has no single printed quantity to test, so it is listed as unsealed.
5. Tables 3, 4 and 5 print coefficients, clustered standard errors and stars. They print no t values, confidence intervals or degrees of freedom, so a p value cannot be recomputed from the printed values. The check regression_consistency needs a printed t value or confidence interval, so no regression row was sealed. The stars were compared with the rounding ranges of the printed coefficients and standard errors, and the cases examined are consistent with them.
6. The Table 3 row label "OTH-N × 55–54" appears to be a typo for 55–64. It is not testable by a kernel check.
7. The robustness results (Supplementary Tables S1 to S4) and the Supplementary Figure S1 were not retrieved, so they are not tested.

No prior retraction, correction or public scrutiny was flagged in the precheck. The lead scan returned no count, percentage, estimate or confidence-interval leads.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the two pooled-rate checks above, along with the exact count sums and the partition sums that were computed. It does not validate the regression models, the causal reading of "Housing First" effects, or the program-sorting explanation the paper proposes. Those depend on the restricted microdata and on the Methodological Appendix, which were not retrieved. The text items listed as unsealed remain unverified. The verdict does not rule out errors in quantities the paper does not print.
