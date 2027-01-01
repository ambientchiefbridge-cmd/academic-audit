# Audit Report: Consumption of Meals Prepared at Home and Risk of Type 2 Diabetes: An Analysis of Two Prospective Cohort Studies.

- Work ID: `appl-pmc4933392`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002052`
- PMCID: `PMC4933392`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc4933392` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4933392&retmode=xml` (SHA-256: `93bd6fa42b6a24b3ecb588507cadb2081e79f3971dbe4fb53759352aeffec05f`)

The audited article is a prospective cohort analysis in PLoS Medicine (2016) of meals prepared at home (MPAH) and incident type 2 diabetes (T2D) in the Nurses' Health Study (NHS) and the Health Professionals Follow-up Study (HPFS). The audit used the JATS XML full text only. Supplementary tables (S1 to S7) and the supplementary flow figure were not retrieved, so no check relies on them. The article reports 58,051 women and 41,676 men analysed, 9,356 T2D cases, and about 2.1 million person-years of follow-up. The source contains four tables, and no figure images were parsed.

## Audited Claims & Verbatim Quotes

The abstract and the results state the case total as 9,356. The verbatim sentence is: "During 2.1 million person-years of follow-up (mean follow-up duration was 21 y), 9,356 cases of incident diabetes were documented." The case cells in Table 2 sum to 9,365 in each of its three blocks (overall, midday and evening), so the printed total and the cell sums differ by 9.

The pooled hazard ratios cited in the abstract are checked against Table 2 (overall Model 3: 0.86 (0.81-0.91) for 11-14 versus 0-6 meals per week; midday Model 4: 0.91 (0.87-0.96); evening Model 4: 0.85 (0.78-0.94)), Table 3 (obesity, 11-14 versus 0-6: 0.86 (0.82-0.91)) and Table 4 (BMI-adjusted, 11-14 versus 0-6: 0.95 (0.89-1.01)). The mean age is stated as 52.5 y overall, 52.0 y in women and 53.0 y in men. The Table 1 age row gives group means and group counts for each cohort.

## Deterministic Forensic Verification

Case-count conservation (supplement_conservation, denominator_conservation). Three blocks of Table 2 were run against the printed total of 9,356: the eight overall-block cells (NHS and HPFS, four MPAH groups each) sum to 9,365; the six midday cells sum to 9,365; and the six evening cells sum to 9,365. Each block fails by 9 (checks chk-1, chk-2, chk-3). The same sum is obtained in all three blocks, so the discrepancy does not depend on which block is used.

Log-ratio CI midpoint (table_ratio_and_subgroup, log_ratio_ci_midpoint). All 173 printed hazard ratios with 95% CIs in Tables 2 to 4 were run at two decimals: 68 from Table 2, 21 from Table 3 and 84 from Table 4. Of these 173 rows, 173 passed (none flagged) and 5 were sealed. The Table 2 P-heterogeneity value of 0.05 for 7-8 versus 0-6 MPAH (overall, Model 2) lies at the lower edge of its derived range of 0.03 to 0.10, so it is consistent but close to the edge. Five of them were sealed as passing checks (chk-4 to chk-8), the pooled estimates that the abstract quotes.

Weighted-mean conservation (table_ratio_and_subgroup, subgroup_weighted_mean_conservation). The Table 1 age means, weighted by the printed group counts, give 52.08 for women (printed 52.0), 53.02 for men (printed 53.0) and 52.47 for all 99,727 participants (printed 52.5). All three pass (chk-9, chk-10, chk-11). The women's check sits near its tolerance: the gap of 0.076 is compared with a limit of 0.10 (twice the half-unit of 0.05). No overall value is printed for any other Table 1 row, so the conservation test has no target for those rows.

Count reconciliation (supplement_conservation). The Table 1 group counts sum to 58,051 (NHS) and 41,676 (HPFS), matching the abstract (chk-12). The exclusion counts in the Methods also reconcile: 75,521 minus 10,828, 5,889 and 753 gives 58,051 for NHS, and 51,529 minus 6,933, 1,507, 262 and 1,151 gives 41,676 for HPFS. This reconciliation is count-only and is recorded here as a consistency check, not as substantive evidence.

Recomputed by hand, not sealed. Fixed-effects pooled hazard ratios were recomputed from the printed NHS and HPFS values and CIs for eight Table 2 groups and three Table 3 groups. No kernel check type implements this pooling. Each printed pooled estimate and CI lies within the rounding bounds of the recomputation, and each printed P-heterogeneity value lies within the derived range of the Cochran Q test.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: the case total 9,356 (abstract and results), the Table 2 case cells, the person-years per cell, all hazard ratios and CIs, and the Table 1 counts and means. Derived values: the cell sums (9,365 for each block; NHS 5,954 and HPFS 3,411 in every block), the weighted age means, and the fixed-effects pooled estimates. No value was read from a figure image, because the source contains no figure images.

The value that would reproduce the printed total is 9,365, which is the sum of the cells. The printed 9,356 differs from 9,365 by a transposition of the digits 5 and 6. Sensitivity: the conservation check was rerun with declared_missing_or_excluded equal to 0, because the article states no exclusion of cases. Any excluded cases would lower the cell sum rather than raise it, so no exclusion rule in this kind of analysis can close a gap in which the cells exceed the total. The check therefore gives the same result for every benign alternative that reduces the denominator.

Rounding bounds: a weighted age mean printed to one decimal has a half-unit of 0.05 on each input mean, so the women's bound is 52.03 to 52.13 and the printed 52.0 is inside it. For the hazard-ratio recomputation, each printed value was varied within its half-unit (0.005). The pooled values and P-heterogeneity ranges remain consistent under all draws.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the abstract and results report a different population from Table 2. Both the abstract and the results describe the same 9,356 cases of incident diabetes, and the Table 2 blocks are described as the same follow-up (1986-2010 for HPFS and 1986-2012 for NHS). The paper does not state a different case population, so this explanation is not supported by the text.

Alternative explanation 2: the cell counts include cases excluded from the total. The paper does not state such an exclusion. If cases had been excluded from the total, the total would be smaller than the cell sum, which is what is observed; this explanation therefore fits the direction of the gap, but the paper gives no rule or count that would account for exactly nine cases, and the three separate blocks all give 9,365.

Alternative explanation 3: a typographical transposition. The printed 9,356 and the cell sum 9,365 differ by a transposition of two digits. This is the simplest explanation of the printed values and is listed here as the most likely reading; it is not established by the paper.

Falsification of the three sealed findings: each block was rerun under the declared denominator of zero, and the block sums were checked against the printed total and against each other. The methods statement for the count is quoted in each check. The supplementary files, which might contain an alternative case total, were not retrieved.

Person-years (not sealed). Person-years in the overall and midday blocks sum to 1,281,862 (NHS) and 849,453 (HPFS); the evening blocks sum to 1,281,863 and 849,454. The paper prints no block total, so no kernel check has a target. The one-unit residual is consistent with rounding of integer cells. Mean follow-up from the printed totals (2,131,315 person-years over 99,727 participants) is 21.4 years, which agrees with the printed 21 y when rounded to whole years.

Weight-change intervals (not sealed). For women, the difference 3.36 minus 3.02 is 0.34 kg. The printed standard errors of 0.06 and 0.05 give a 95% half-width of about 0.15, while the text prints 0.15 to 0.53 (half-width 0.19). For men, the difference 3.85 minus 2.62 is 1.23 kg; the printed SEs of 0.09 and 0.10 give a half-width of about 0.26, while the text prints 0.92 to 1.54 (half-width 0.31). Least-squares means from a shared covariate model have covariance that is not printed, so the interval cannot be recomputed from the two SEs. The text also lists the women's bounds as "-0.15 to -0.53", in reverse order of magnitude; this does not change the interval.

Mediation percentages (not testable). The explained proportions in the results (57%, 24%, 62%, 33%, 47%, and the carbonated-beverage and fried-food ranges) depend on a mediation model that is not printed. They were not recomputed.

## Limitations & Scope of Verdict

The verdict rests on the three sealed case-count conservation findings. Each is a single printed total against cell sums that are printed in the same table, so the discrepancy is confined to the count and does not reach any hazard ratio, CI or P value in the paper. The headline impact of each finding is recorded as not affecting the headline estimates.

The hazard-ratio checks test the log-scale symmetry of each printed CI, not the underlying Cox models. The pooled estimates were recomputed from rounded inputs, so the rounding bounds are wide. The supplementary tables, which hold the full model output and several sensitivity analyses, were not retrieved, so the verdict does not cover them. The P-trend values are not testable without printed test statistics. The analysis is limited to the text and tables of the JATS XML, and it does not assess the study design or its confounding.
