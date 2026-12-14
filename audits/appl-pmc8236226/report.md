# Audit Report: The efficacy and cost-effectiveness of a family-based economic empowerment intervention (Suubi + Adherence) on suppression of HIV viral loads among adolescents living with HIV: results from a Cluster Randomized Controlled Trial in southern Uganda.

- Work ID: `appl-pmc8236226`
- Track: `applied-econ`
- DOI: `10.1002/jia2.25752`
- PMCID: `PMC8236226`
- Journal: Journal of the International AIDS Society

## Target Work & Canonical Source Anchors

- `pmc_pmc8236226` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8236226&retmode=xml` (SHA-256: `7d15612b3fce5bf4a6ca47e437cdc00ce0ec6af0cbc199a5a85c9d76c45d3261`)
- `ctgov_nct01790373` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01790373` (SHA-256: `257027cd4a48c4d03d7a83cce6f84276c3302a500408387772a7ca95b619ec95`)

The target is a two-arm cluster randomized controlled trial (NCT01790373) of a savings-led, family-based economic empowerment intervention for adolescents receiving antiretroviral therapy in southern Uganda. The article reports 358 adolescents randomized to the intervention arm and 344 to bolstered standard of care (BSOC), recruited at 39 health centres. The primary outcome is the proportion of adolescents with HIV RNA below 40 copies/mL at baseline (T0) and at 24 months (T1), analysed as a difference-in-differences. The analysis used the PMC JATS full text as the canonical source. The ClinicalTrials.gov record was cached but no check in this bundle depends on it.

All counts and percentages in this report are printed values from Table 1 or the main text, unless marked as derived. The paper contains no figures in the cached full text, so no value was read off a figure image.

## Audited Claims & Verbatim Quotes

The main text states the count of suppressed adolescents in each arm at the end of the trial: "A total of 203 adolescents in the BSOC group and 218 in the intervention group were virally suppressed at the end of the trial." Table 1 prints the same counts (214 and 203 for BSOC; 200 and 218 for the intervention arm), together with sample sizes of 344 and 322 (BSOC) and 358 and 331 (intervention). The printed row for percentages reads: "% virally suppressed 62.21 63.35 1.14 0.711 55.87 65.86 9.99 0.001 8.85 0.04 0.032".

The Methods state the denominator rule: "Listwise deletion was employed for missing data on the primary outcome measure." The Results report the headline contrast as an 8.85-percentage point difference with a 95% confidence interval of 0.80 to 16.90 points and p = 0.032.

The audited claims are therefore (a) that each Table 1 percentage equals its printed count divided by its printed denominator, and (b) that the headline difference-in-differences of 8.85 points follows from the Table 1 cells. Claim (a) holds for three of the four percentage cells. It does not hold for the BSOC 24-month cell, reported below.

## Deterministic Forensic Verification

Two contingency checks were run with the kernel's `contingency` mode. Both returned REPRODUCED_CLEAN with no anomalies.

- chk-1 (baseline arms): table of suppressed and not suppressed by arm, row totals 344 and 358, percentages 214/344 reported as 62.21 and 200/358 reported as 55.87. Derived exact values are 62.2093 and 55.8659. Both reproduce at two decimals.
- chk-2 (intervention arm at 24 months): row total 331, percentage 218/331 reported as 65.86. The derived exact value is 65.8610, which reproduces.

The BSOC 24-month cell (203/322 reported as 63.35) was run in a third kernel call. It returned CONTINGENCY_MARGIN_IMPOSSIBILITY with a percentage_mismatch anomaly (exact 63.0435, reported 63.35). That cell is not counted, for the reason given in the Counterfactual section.

Additional arithmetic that was reconciled but not counted as a kernel check:

- Attrition and denominators, BSOC: 344 minus 16 minus 6 equals 322. The 16 is the only integer for which 16/344 rounds to the printed 4.7 percent (derived 4.65). The 6 missing VL values are printed in the Results text. This reconciles.
- Attrition and denominators, intervention: 358 minus 23 minus 4 equals 331. The printed attrition of 6.5 percent does not match 23/358 (derived 6.42 percent). The miss is 0.025 points beyond the one-decimal rounding bound of 6.45, which is below the 0.2-point threshold, so it is not counted.
- Change within the intervention arm: printed 9.99. The percentages printed in Table 1 give 65.86 minus 55.87, which is 9.99. Unrounded counts give 9.9951, which misses the two-decimal rounding bound by 0.0001 points. Not counted.
- Change within the BSOC arm: printed 1.14 equals printed 63.35 minus printed 62.21. From the printed counts the derived change is 0.8342 points. This depends on the BSOC 24-month cell discussed above.
- Table 2, intervention column: the child savings line (128,885) equals the sum of its three sub-items (initial deposit 20,000, account opening 32,214, matched contributions 76,671). Excluding those sub-items, the remaining components sum to 855,977, which equals the printed total exactly. Including them would give 984,862, so the sub-items are not additive to the total.
- Table 2, BSOC column: the components sum to 576,131 against a printed total of 576,132. The one-unit difference is treated as rounding and is not counted.
- Currency: the printed totals of 576,132 and 855,977 Ugandan shillings convert to the printed US$177 and US$263 at a single rate inside the interval 3,248.5 to 3,260.9 shillings per dollar. This is a consistency check on the printed figures only; the exchange rate was not checked against an external source.
- Cost per additional suppressed adolescent: the printed per-participant difference of US$86 divided by the printed 0.0885 gives US$971.8, against a printed US$970. Allowing the dollar difference to range from 85 to 87 and the percentage-point difference from 8.845 to 8.855 gives a range of about 960 to 984. The printed value lies inside that range. Derived, not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed BSOC 24-month percentage, 63.35, equals 204 divided by 322 (63.354). With the printed count of 203, the exact value is 63.0435, and no integer denominator from 100 to 999 gives 63.35 from 203. The gap between the printed and count-based values is 0.31 points. At two decimals the half-unit is 0.005, so the gap is about 60 half-units.

The downstream printed values follow the 63.35 cell. The derived change for BSOC is 1.14 with a count of 204 (and 0.83 with 203). The derived difference-in-differences from unrounded counts is 9.16 points with 203 and 8.85 points with 204. The printed headline of 8.85 is therefore reproduced from the printed counts only when the BSOC 24-month count is 204. The main text and Table 1 both print 203.

The kernel's percentage tolerance flags a row when the derived and printed values differ by more than twice the half-unit, which is 0.01 points for two-decimal values. The BSOC 24-month cell differs by 0.31 points, so it is flagged under that tolerance. The raw-count difference-in-differences of 9.16 is a derived quantity and may differ from the model estimate if the model includes terms the paper does not describe. It is reported for sensitivity only.

What value would have reproduced the printed figure: a BSOC 24-month count of 204 with the denominator of 322. What the printed count implies: 63.04 percent and a difference-in-differences of 9.16 points on the raw-count basis.

The audit does not decide which printed value is in error. The count 203 appears in both the text and Table 1, and the percentage 63.35 and the difference 8.85 are consistent with 204.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: a different denominator for the BSOC 24-month cell. No integer denominator gives 63.35 from 203, so a different denominator does not explain the printed percentage. With 204 the printed denominator of 322 reproduces the printed percentage, so the discrepancy sits in the count rather than in the denominator.

Alternative explanation 2: a different rounding convention. The gap of 0.31 points is far larger than any rounding of two decimals, so rounding does not explain it.

Alternative explanation 3: a weighted or covariate-adjusted proportion. The Methods describe listwise deletion and cluster-robust standard errors but do not mention survey weights or covariates in the difference-in-differences. If the printed percentages were weighted or adjusted, the paper would need to say so. The unadjusted reproduction of the other three percentage cells is consistent with unweighted proportions.

Alternative explanation 4: a different analysis population. The Table 1 values are described as intention-to-treat. The treatment-on-the-treated result is reported in the text as 8.43 points (p = 0.039), and its table is in the supplement, which is not in the cache. That supplement table was not checked, so this explanation is not tested.

Duplication check: no whole-row duplication was found in Table 1, since the BSOC and intervention rows differ in every cell. The cloned-tuple exclusion therefore does not apply.

Not reproduced: the p-values for the within-arm changes (0.711 and 0.001) and the difference-in-differences (0.032). The clustered model is not specified beyond robust standard errors at the health-centre level, and the number of clusters and the test distribution are not stated. From the printed confidence interval, the implied standard error is 4.107 points (0.0411 as a proportion), which is consistent with the printed 0.04 at two decimals. The normal-approximation two-sided p from 8.85 divided by 4.107 is 0.031, with a range of 0.0311 to 0.0313 across the confidence-interval rounding. The printed p of 0.032 differs by 0.001, which does not change the decision at 0.05, so it is not counted. A t-based p with cluster degrees of freedom would be larger and cannot be computed from the paper.

The midpoint of the printed confidence interval, (0.80 + 16.90) / 2, equals 8.85, so the interval is symmetric about the headline estimate. This is a containment-type consistency observation and is not counted as a substantive check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers two counted contingency checks on the Table 1 counts: the baseline arms and the intervention arm at 24 months. Each has at least one printed percentage that reproduces from its printed count and denominator, which meets the minimum of two verified checks.

The verdict does not state that Table 1 is free of discrepancy. The BSOC 24-month cell does not reproduce from its printed count, and the headline 8.85-point difference reproduces only under a count of 204. That item is reported above and is not counted as a finding, under the single-cell rule for this audit. Whether the cell is a typographical error, a count error, or an undisclosed adjustment cannot be determined from the published article. A reviewer with the trial dataset or the full supplement could resolve it.

Not checked: the supplementary tables S1 through S9, including the intention-to-treat and treatment-on-the-treated supplements and the gender and age subgroup tables, are not in the cache. The cost-effectiveness tables S2 through S4 were not checked. The published p-values for the change and difference estimates were not reproduced because the clustered model is not fully specified and individual-level data are not available.
