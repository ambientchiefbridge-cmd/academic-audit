# Audit Report: Advancing urban management: Integrating GIS, LLMs, and media narratives into environmental and socio-economic analyses for enhanced urban crime analysis.

- Work ID: `appl-pmc12654902`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0331788`
- PMCID: `PMC12654902`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12654902` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12654902&retmode=xml` (SHA-256: `b5f09ac58c4e975b116e311e841379582e189340c42f03a0d09089351fcf166f`)

The target is a PLOS ONE article on GIS, GPT-3.5-Turbo classification of news articles, and crime in Chicago. The JATS XML states a published date of 2025-11-26 and an acceptance date of 2025-08-20. The crime dataset contains 234,918 incidents from 2017 to 2023. The news corpus contains 3,507 articles. The regression tables use a sample of 3,992 observations, printed as the sample size in the Table 2 footnote. The article prints four tables: Table 1 (Moran's I), Table 2 (normality tests), Table 3 (Spearman correlations), and Table 4 (OLS coefficients for theft, criminal damage and battery). The precheck found no retraction, expression of concern, prior public scrutiny, trial registration, or linked code repository. The article lists three supplement files; the audit did not open them.

## Audited Claims & Verbatim Quotes

The audited claims are the printed numbers in Table 4. The methods sentence that introduces the regression reads: "Utilizing OLS regression, the study meticulously evaluates the influence of urban infrastructure". The four sealed rows are these printed cells, quoted from the JATS table: theft intercept "-14.319 84.650 0.866"; theft walkability "Walkability 5.826 4.293 0.175"; theft total water "Total Water 0.520 0.273 0.057"; and criminal damage walkability "Walkability ... -0.732 1.534 0.633".

A narrative claim conflicts with the table. The theft paragraph says that "Housing Units, and Households demonstrate a significant positive association with theft rates". Table 4 prints the Households row as "Households -2.003 0.221 ***" for theft, "-1.609 0.079 ***" for criminal damage, and "-3.804 0.160 ***" for battery. The printed signs are negative in all three columns. The sign conflict is recorded in the inventory and is not sealed, because the text gives no numeric value that a kernel mode could bind.

The battery paragraph states that significance applies "except for walkability". Table 4 prints "-8.981 3.111 **" for battery walkability. The same paragraph lists "Parks" among significant battery variables, but Table 4 has no Parks term.

## Deterministic Forensic Verification

The audit ran four `nhst` checks in the t form (chk-1 to chk-4). Each derived t is the printed coefficient divided by the printed standard error, bound with a ratio operation to the printed tokens. The derived t values are -0.1692, 1.3571, 1.9048 and -0.4772. Recomputed two-sided p-values at df 3,992 are 0.8657, 0.1748, 0.0569 and 0.6333. Each rounds to the printed p at three decimals (0.866, 0.175, 0.057, 0.633). The sealed checks bind df1 to the printed sample size of 3,992 from the Table 2 footnote, because the paper does not state a regression sample size or residual degrees of freedom. The residual df for nine predictors and an intercept would be 3,982. At either value the recomputed p-values agree to five decimals (0.86568, 0.17483, 0.05688 and 0.63326). Across df 490 to 3,982 the recomputed values move by at most 0.0006 and each still rounds to the printed value.

The adjusted R-squared values were recomputed by hand from the printed R-squared values with n 3,992 and 9 predictors: 0.55199, 0.34552 and 0.32648. These match the printed 0.552, 0.346 and 0.326 within half a unit. No kernel mode accepts R-squared without a printed t or confidence interval, so they are not a sealed check.

Rows run: four kernel checks, all sealed. Inventory: 19 entries. Four are sealed. Six are explained by hand-computed checks or statements that match the body text (theft population, adjusted R-squared, the Spearman thresholds, Moran's I, the abstract, and Table 3). Three are text-to-table conflicts or variable-list issues (battery walkability, Households sign, Parks), five are untested (star-only cells, the K-S row, the supplement, and the Table 1 and Table 2 moments), and one is unavailable (GWR). The theft population row is near its threshold. Its derived t is 1.5172 and p is 0.1293 at df 3,982, against a printed p of 0.127. The printed coefficient and S.E. each carry plus or minus 0.0005 rounding, which gives t in [1.4746, 1.5614] and p in [0.1185, 0.1404]. The printed value lies inside those bounds, so the difference is attributed to input rounding. The Spearman entries 0.031 and -0.033 with one star each sit near the p=0.05 threshold. At n 3,992 the two-sided critical |rho| is 0.03102, and the printed 0.031 lies inside its rounding interval. Table 2 reports a K-S p of 0.039 for Estimated GHG at D 0.015. The exact one-sample K-S p at that D and n is 0.327. A Lilliefors-type critical value, approximated as 0.886 divided by the square root of n, is 0.0140 at alpha 0.05, which lies below D 0.015 and is consistent with a printed p below 0.05. The test variant is not stated, so this row is untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from a printed coefficient and standard error to a derived t and a recomputed p, compared with the printed p. Rounding bounds were computed, not asserted. Each printed coefficient and S.E. carries plus or minus 0.0005. For the sealed rows, the resulting p intervals are 0.8657 to 0.8657 for the theft intercept, 0.1747 to 0.1749 for theft walkability, 0.0562 to 0.0576 for theft total water, and 0.6329 to 0.6336 for criminal damage walkability. All four printed values lie inside these intervals. For the theft population row, the printed p of 0.127 corresponds to a t of 1.5264 at df 3,982, which lies inside the derived t interval [1.4746, 1.5614]. No counterfactual value is asserted for any row that was not sealed.

## Falsification Checks & Alternative Explanations

The main alternative is an unstated regression sample size. If the regression used fewer observations than the 3,992 in the Table 2 footnote, the df would change. The recomputed p-values at df 990 are 0.1751 for theft walkability and 0.0571 for theft total water, and at df 490 they are 0.1754 and 0.0574. Both still round to the printed values. A second alternative is a different standard error convention, such as HC-robust errors. The paper does not state its variance estimator, so the check assumes the printed S.E. are the ones behind the printed p-values. A third alternative is that the text describes a different specification. The Households sign conflict cannot be resolved from the printed material, and the paper does not state a second specification. The audit therefore records the conflict and does not seal it.

The audit does not test the GWR results, the LLM classification agreement, the news counts, or the descriptive statistics in Table 2. These depend on data not printed in the article.

## Limitations & Scope of Verdict

The verdict covers four printed p-values in Table 4 for the theft and criminal damage columns. It rests on derived t values, not printed t statistics, and the degrees of freedom are derived. It does not cover the battery column, which prints star-only significance, nor the GWR results, the media-coding figures, or the supplement files, which the audit did not open. The text-to-table conflicts for the Households sign and the battery walkability significance are reported above and are not resolved by this verdict. The verdict does not address the causal or policy claims in the discussion.
