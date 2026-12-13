# Audit Report: Effectiveness of the Moments that Matter parenting programme on caregiving practices, family violence, mental health and early child development in Kenya: a cluster-randomised controlled trial.

- Work ID: `appl-pmc13448621`
- Track: `applied-econ`
- DOI: `10.1136/bmjgh-2025-023335`
- PMCID: `PMC13448621`
- Journal: BMJ global health

## Target Work & Canonical Source Anchors

- `pmc_pmc13448621` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13448621&retmode=xml` (SHA-256: `0f1abc0d784cd616ae43b887c0635e29a452e80ffc040f31b59f8cf7fd5939f5`)
- `ctgov_nct05796934` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05796934` (SHA-256: `6cc59c325ab9de5eebe612638fa29ecfa8f3eb3b8324206d732a16cc20f5ce72`)

The target work is a two-arm cluster-randomised trial of the Moments that Matter (MTM) parenting programme in western Kenya, with baseline and endline assessments. The full text reports that 595 caregiver-child dyads were enrolled, 310 from 24 intervention villages and 285 from 22 control villages. Endline data were obtained for 525 dyads, which the text describes as 88% follow-up. The ClinicalTrials.gov record NCT05796934 lists an actual enrollment of 595 and a primary outcome of early child development measured with the CREDI long form. The analysis uses intent-to-treat difference-in-differences mixed-effects models.

The audit used the cached JATS full text (Tables 1 to 3 and the Methods and Results sections) and the cached registry record. The online supplemental tables and figures were not present in the cache, so the audit relies on the printed tables and the prose only.

## Audited Claims & Verbatim Quotes

Three printed values were selected for recomputation because they can be reproduced from printed counts or printed intervals without the underlying microdata.

The first is the baseline balance p-value for child sex in Table 1. The verbatim table row reads: "Child sex, n (%) Male 271 (45.6%) 145 (46.8%) 126 (44.2%) 0.530". The second is the baseline balance p-value for partnered status: "Currently in partnered relationship, n (%) 461 (77.5%) 239 (77.1%) 222 (77.9%) 0.82". The third is the odds ratio for any violent discipline by the primary caregiver, which appears in Table 2 as "Primary caregiver any violent discipline 57.54% 60.00% 88.10% 55.17% OR 0.091 0.038 0.220" and in the Results prose as "any violent punishment (OR 0.091, 95% CI 0.038 to 0.220)".

The Methods state: "We first examined descriptive statistics for all sociodemographic characteristics in the sample at baseline and assessed balance across study arms." They also state: "Binary outcomes were analysed using mixed-effects logistic regression, and estimates were reported as ORs." The Methods do not name the test used for the Table 1 p-values.

## Deterministic Forensic Verification

Check chk-1 (`contingency`) uses the printed counts, with intervention and control as rows and male and female as columns: intervention 145 and 165, control 126 and 159, with row totals 310 and 285. The recomputed Pearson chi-square without continuity correction is 0.393 with one degree of freedom, giving p = 0.5305. This is derived from the printed counts. The printed value is 0.530. The rounding interval implied by the printed value is [0.5295, 0.5305), and the recomputed value lies inside it. The row totals match the printed arm sizes, and the column totals (271 male, 324 female) match the printed overall row.

Check chk-2 (`contingency`) uses intervention 239 yes and 71 no, control 222 yes and 63 no, with row totals 310 and 285. The recomputed Pearson chi-square is 0.054, giving p = 0.8159, derived from the printed counts. The printed value is 0.82, and the rounding interval [0.815, 0.825) contains the recomputed value.

Check chk-3 (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`) uses the printed OR 0.091 with interval 0.038 to 0.220. The log-scale midpoint is the geometric mean of the interval limits, sqrt(0.038 x 0.220) = 0.09143, derived from the printed limits. Across the rounding ranges of the three printed three-decimal values, the midpoint can lie between 0.09073 and 0.09214. The printed OR of 0.091 has a rounding interval of [0.0905, 0.0915), which overlaps that range. The interval is therefore consistent with the printed estimate at the printed precision.

No value in this audit was read from a figure image. Printed values are the table cells and prose figures. Derived values are the chi-square statistics, p-values, geometric means and rounding ranges described above.

Discrepancies that were observed but not counted as checks follow the rules in the runbook.

First, the caregiver-relation row for mother in Table 1 has printed counts of 273 (intervention) and 266 (control), while the printed percentages are 85.8% and 95.8%. Those percentages equal 266 of 310 and 273 of 285. The row-total of 539 is unaffected, but the two count cells appear transposed relative to the percentages and to the text, which reports 86% versus 96%. Using the printed counts, the chi-square p is 0.028. Using the counts implied by the percentages, p is about 3 times 10 to the minus 5. The printed p is given as below 0.01. This is treated as a two-cell transposition contradicted by the other cells and the text, and it is not counted.

Second, the control-arm cell for "Some primary school (incomplete)" in the education row is printed as 22 (11.6%). The control arm total of 285 and the printed percentage imply 33, since 33 of 285 is 11.58%. The printed control counts sum to 274, not 285. This single-cell typo is not counted.

Third, several percentages differ from the recomputed value by about 0.05 percentage points. The grandfather row for the intervention arm gives 2 of 310, which is 0.645%, printed as 0.7%. The overall male share is 271 of 595, which is 45.55%, printed as 45.6%. The control "Other" cell is 1 of 285, which is 0.351%, printed as 0.3%. All are below the 0.2-point threshold and are not counted.

Fourth, the Results prose lists "observed ratings of socioemotional development" among the significant Nyamira effects. In Table 3 the Nyamira estimate for that outcome is 0.171 with a printed interval of -0.077 to 0.419, which includes zero. The table note marks significance only for between-county differences, and no within-county p-value is printed. A Wald p-value derived from the printed interval is about 0.18. This is not counted as a finding because no kernel check takes an interval without a reported p-value and the within-county claim has no printed test statistic. It is flagged for review.

Fifth, the Table 2 baseline control value for "Birth registration" is 30.74%. No whole-number count over 285 or over 310 produces that percentage, so the denominator for that item must differ from the arm size. Item-level missingness is not reported, so this is not counted.

Sixth, the Table 2 and Table 3 effect sizes come from adjusted mixed-effects difference-in-differences models. The endline unadjusted odds ratio for any violent discipline computed from the printed endline percentages is about 0.17. That difference is expected from adjustment and is not treated as a discrepancy. The county-difference p-values in Table 3 were not recomputed because they depend on the pooled interaction model. An approximate Wald comparison from the printed intervals gives a value near 0.035 for CREDI cognition, against a printed 0.032, and this approximation is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the design flow and the three recomputed checks. It is a schematic and carries no numerical content beyond the printed sample sizes.

For the sex balance p-value the counterfactual is the printed counts themselves. The recomputed p of 0.5305 sits near the upper edge of the rounding interval for 0.530. For the partnered-status p-value the recomputed 0.8159 is inside the rounding interval for 0.82. For the odds ratio the geometric mean of the printed limits is 0.09143, and the printed 0.091 is consistent with it under rounding.

The counterfactual for the transposed mother-row counts is stated in the discrepancy list above. Under the counts implied by the percentages, the chi-square p is about 3 times 10 to the minus 5, while under the printed counts it is 0.028. These are the only values in the audit that differ between the two readings, and both are derived from printed numbers.

No counterfactual values were read from a figure image. Every number in this section is either a printed table cell or a value derived from one by the arithmetic stated above.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the Table 1 p-values is that a different test, such as Fisher's exact test, a continuity-corrected chi-square, or a test on the cluster-level data, produced the printed values. For the sex and partnered rows the audit's Pearson statistic reproduces the printed p-values at printed precision. The Methods do not name the test, so this match is evidence for the Pearson test but not proof of it.

A second alternative is that the Table 1 p-values were computed on cluster-adjusted or weighted data. The Methods describe balance assessment without naming weights, and the audit cannot test that alternative from the printed counts. The reproduction therefore applies only to the unweighted two-by-two comparison.

A third alternative for the odds ratio is that the printed interval was constructed asymmetrically on the log scale, for example through profile likelihood. The midpoint check tests exactly that. The printed limits are symmetric on the log scale to within the rounding range, so the Wald-type symmetry the kernel tests holds for this row.

For the transposed mother-row counts, the alternative explanation is that the printed counts are correct and the percentages were computed on a different denominator. That alternative is rejected because the percentages match the arm totals of 310 and 285 exactly at one decimal place for both arms, and the text quotes the percentages.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the three recomputed items only. It does not extend to the adjusted difference-in-differences estimates in Table 2, the county-level estimates in Table 3, the mediation analyses, or the online supplemental tables, none of which were available in the cache. The adjusted models require the underlying microdata, which the paper does not publish.

The registry comparison against NCT05796934 was not run as a formal check. The registry lists 595 as the actual enrollment, which matches the paper's enrollment count, and the primary outcome is described in similar terms. The registry does not report an analysed sample for the endline, so that comparison is limited to enrollment.

The verdict does not address the discrepancies listed above. The transposed mother-row cells and the control education cell are not counted, and the text-to-table significance wording for Nyamira observed socioemotional development is flagged for review rather than assessed as a finding. Those items are listed so that a reader can check them against the source tables.
