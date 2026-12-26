# Audit Report: Does Cannabinoid Use Reduce Opioid Utilization Among Patients with Gastrointestinal Cancer? Evidence from Epic COSMOS.

- Work ID: `nutr-pmc13072402`
- Track: `nutrition-epi`
- DOI: `10.3390/cancers18071110`
- PMCID: `PMC13072402`
- Journal: Cancers (2026)

## Target Work & Canonical Source Anchors

The audited article reports a retrospective cohort of 144,981 adults with gastrointestinal cancer who began chemotherapy between 2016 and 2025, drawn from the Epic COSMOS electronic health record database. The canonical source is the PubMed Central JATS full-text XML for PMC13072402, cached for this audit. The text contains three tables. Table 1 gives baseline characteristics overall and by cannabinoid prescription status. Table 2 gives Model 1 adjusted odds ratios (region excluded). Table 3 gives Model 2 adjusted odds ratios (region included).

Two figures and supplementary material are referenced. The supplementary files, including Supplementary Tables S2 and S3, were not retrieved, and the figure images were not analysed. The article names its software (SAS 9.4) and its significance level (two-sided alpha of 0.05) but does not name the statistical test behind any of the Table 1 p-values, and it does not state the interval method used for the odds ratios.

## Audited Claims & Verbatim Quotes

The audit covered three groups of printed values.

1. Table 1: 38 rows and 114 printed percentage cells, plus the row sums and column totals of each block.
2. Tables 2 and 3: 45 adjusted odds ratios with 95% intervals (21 rows in Table 2, 24 rows in Table 3). The abstract and Results repeat several of these values.
3. The Results sentence on the South region, which states the estimate and refers the reader to the interval in Table 3: "the South also had modestly elevated odds (aOR, 1.22; p < 0.001; 95%CI provided in Table 3)."

The Table 3 South row prints the estimate 1.22 and the interval 1.95 to 2.57. The printed row reads: South 1.22 1.95 to 2.57, with p < 0.001. The estimate in the Results sentence and the estimate in the table agree, so the interval is the printed element that conflicts with the other two.

The abstract's values were compared with the tables. The Black race value (aOR 1.45, 95% CI 1.30 to 1.61) matches Table 2. The female sex value (aOR 1.11, 95% CI 1.03 to 1.19) matches both models. The pancreatic cancer value in the abstract (aOR 3.26, 95% CI 2.97 to 3.58) is the Model 2 value in Table 3, while the Results give 3.23 (2.96 to 3.57), which is the Model 1 value in Table 2. These come from different adjustment sets, so they are not treated as a discrepancy.

## Deterministic Forensic Verification

Containment: all 45 adjusted odds ratios were tested for whether the printed estimate lies inside its printed 95% interval. Forty-four rows pass. One row fails: Table 3, South (estimate 1.22; interval 1.95 to 2.57). This row is sealed as a finding.

Interval midpoint: for each of the 45 rows, the geometric midpoint of the printed interval was compared with the printed estimate, allowing for half a unit of the last printed decimal in each number. Nine rows fail this test. South is one of the nine. The other eight are listed in the counterfactual section and are not sealed, because the test depends on the interval method, which the article does not state.

Table 1 counts: eight blocks form complete partitions (Race, Region, Area, Married, SVI, Cancer site, Any opioid, Index year). In each block the rows sum exactly to the printed column totals of 144,981 (total), 141,591 (no prescription) and 3,390 (prescription). Two blocks cannot be summed because the table prints only one row. Sex prints only the Male row, and CCI prints only the ">2" row.

Table 1 percentages: all 114 printed percentage cells reproduce at their printed number of decimals. For the Total, no-prescription and prescription columns, the denominators are the printed column totals. For Race, Region, Area, Married and SVI, the printed percentages for non-missing categories use a denominator equal to the sum of the non-missing categories. That denominator is not printed. It is derived by summation: Race uses 127,437 (total), 124,594 (no prescription) and 2,843 (prescription); Region uses 142,902, 139,548 and 3,354; Area uses 142,709, 139,359 and 3,350; Married uses 142,487, 139,146 and 3,341; SVI uses 142,329, 138,987 and 3,342. Missing rows use the full column totals.

P-values: the Table 1 p-values name no test, so none was recomputed. The Table 2 and Table 3 footnotes state that p-values are adjusted for multiple comparisons without naming the adjustment, so the unadjusted p-value test does not apply to them.

Counts: one kernel check is sealed (chk_t3_south_ci_containment, regression_consistency, verdict REGRESSION_CI_STAT_IMPOSSIBILITY). The 114 Table 1 cells were recomputed but are not sealed as contingency checks, because five of the blocks use derived denominators that a kernel binding cannot supply from two printed operands. The eight midpoint rows are listed as unsealed.

![Table 3 South row: printed estimate outside printed interval](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the sealed row, the printed estimate of 1.22 is 0.73 below the printed lower limit of 1.95. This is a subtraction of printed values, so the gap is printed-derived. Allowing for rounding, the largest estimate the printed 1.22 could represent is 1.225 and the smallest lower limit that 1.95 could represent is 1.945. The gap is still 0.72 at those bounds, so rounding does not close it. The geometric midpoint of the printed limits is the square root of 1.95 times 2.57, which is 2.24 (computed). That midpoint is 1.02 above the printed estimate.

Sensitivity to the South row: the abstract does not name South, and the headline statements concern Black race, female sex, pancreatic cancer and the lack of an opioid-sparing association. Removing the South row leaves 44 of 44 remaining intervals containing their estimates.

The eight unsealed midpoint rows, with the geometric midpoint of the printed interval (computed) and the printed estimate, are: Table 2, Age (1.12 printed; 1.0945 midpoint); Table 2, SVI Medium (1.06; 1.0799); Table 2, Pancreas (3.23; 3.2507); Table 2, 2023 (1.02; 0.9972); Table 3, SVI High (1.07; 1.3540); Table 3, Northeast (1.61; 1.6506); Table 3, Biliary (1.83; 1.8073); Table 3, 2020 (0.95; 0.9981). The largest gap is SVI High in Table 3, where the printed upper limit of 1.89 is far from what the other printed values would imply. These gaps were not sealed, but they are reported so a reader can check them against the published article.

## Falsification Checks & Alternative Explanations

For the sealed row, four alternatives were checked. First, the estimate could be printed on a different scale. On the reciprocal scale the estimate is 0.820 (1/1.22), and the reciprocal of the printed limits gives 0.389 to 0.513. Neither places 0.820 inside its interval. Second, the containment test does not depend on the confidence level, so changing the level from 0.95 to 0.90 or 0.99 does not change the result. Third, containment uses no denominator or degrees of freedom, and a multiplicity adjustment applied to p-values does not move a printed interval off its estimate. Fourth, the interval method is not stated, but any standard method for a 95% interval around a ratio returns an interval that contains the point estimate, so the method cannot explain this row.

The article prints the estimate 1.22 twice, in the table and in the Results sentence, and the Results call it modestly elevated. That is consistent with the estimate, and it points at the interval as the printed value that does not fit. The paper does not say how the South interval was produced, so the source of the discrepancy cannot be resolved from the published text.

Other items were checked and not sealed:

- Abstract pancreatic value (3.26) against Results (3.23): different adjustment sets, so not the same quantity.
- Liver adjusted p printed as 0.020 in Table 2, with text "p < 0.02": the printed value is rounded to three decimals, so the true value lies between 0.0195 and 0.0205. The wording is inside rounding.
- Abstract "p < 0.01" against Results "p < 0.001" for the opioid comparison: both statements are true of the printed value.
- Methods list Model 1 covariates as age, sex, race/ethnicity, CCI, cancer type and index year. Table 2 also lists SVI and area. The Methods also list marital status, which neither table reports. This is a descriptive mismatch, and no number in it can be tested.
- Table 1 prints the CCI ">2" row as 97.4% of patients, while Table 2 uses "CCI > 2" against a "CCI ≤ 2" reference. The article does not explain the labels, so it cannot be determined which label is correct.
- The eight midpoint rows listed above, not sealed because the article does not state its interval method. Asymmetric intervals of this kind can come from methods other than the symmetric Wald form, and the article does not say which was used.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one sealed check: a printed 95% interval for one regional odds ratio does not contain the printed estimate. The finding is provisional. It shows that the published table is internally inconsistent. It does not establish which printed number is wrong, what the correct interval is, or whether the error lies in the analysis or the typesetting.

The headline finding does not depend on this row, so the headline impact is recorded as not affected. The audit covers the printed article text and tables only. The figure images, the supplementary tables and the underlying COSMOS data were not analysed, and no cohort was reproduced. The Table 1 p-values and the adjusted Table 2 and Table 3 p-values were not tested, for the reasons given above. The verdict makes no statement about whether the study's conclusions are correct.
