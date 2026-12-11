# Audit Report: The impact of the Oakland sugar-sweetened beverage tax on price promotions of sugar-sweetened and alternative beverages.

- Work ID: `appl-pmc10256178`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0285956`
- PMCID: `PMC10256178`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc10256178` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10256178&retmode=xml` (SHA-256: `0312f7cd5d55056484c825e39c3164b56edb351b44603cbcae60f81f45475380`)

The target is a difference-in-differences study of the 2017 Oakland sugar-sweetened beverage (SSB) tax, with Sacramento as the comparison city. It uses two data sources. The first is Nielsen retail scanner data, which is proprietary and is summarized in Table 1 (cell means) and Table 4 (regression estimates). The second is store audit data, summarized in Table 2 and Table 5, whose analytic dataset is listed as supporting information (S1 Dataset) and was not part of the cached canonical record. The Methods state that the Nielsen balanced sample contains 1,605 UPCs (887 SSB, 228 NSB, and 490 unsweetened) and that the store audit sample contains 33,214 balanced observations. The canonical record for this audit is the PMC JATS XML above, and it was the only source used for the checks below.

## Audited Claims & Verbatim Quotes

The audit examined the following printed statements and values. Each quote was extracted with the deterministic quote tool and matched against the canonical JATS record.

- Sample size (Methods): "Balancing left a remaining 1,605 UPCs (887 SSBs, 228 NSBs, and 490 unsweetened beverages) which represent 83.5 percent of the total volume sold."
- Method for average prices (Methods): "possible to calculate the average final price, nonpromotional price, and promotional price by dividing the dollar sales by the ounces sold for all products, for nonpromoted products, and for promoted products."
- Table 1, Noncalorically Sweetened Beverages (n = 228), Oakland post-tax promotional price: "4.66 (4.56, 4.77)".
- Table 1, Individual sized (n = 99), Oakland post-tax promotional price: "9.21 (9.01, 9.42)".
- Table 1, Family sized (n = 129), Oakland post-tax promotional price: "7.25 (7.11, 7.39)".
- Table 4, Sugar-sweetened Beverages (n = 887), nonpromotional price: "0.75 *** (0.72, 0.77)".

## Deterministic Forensic Verification

Check one applies the subgroup weighted-mean conservation mode of the table-ratio kernel to the Table 1 NSB promotional-price cell for Oakland after the tax. The printed total (4.66, n = 228) is compared with the two printed subgroup values (9.21 with n = 99, and 7.25 with n = 129). The kernel uses unit counts as weights and returns an implied weighted mean of 8.101, a discrepancy of 3.441 against the printed total, and a tolerance of 0.01 from two-decimal rounding. The verdict is therefore an arithmetic impossibility under that weighting. The same conclusion holds under any nonnegative weighting, because a pooled mean of two subgroups cannot fall below the smaller subgroup mean. The subgroup sizes sum to the printed total (99 + 129 = 228), and no missing data are disclosed for that row.

Check two applies the cross-table sample conservation mode to the balanced Nielsen UPC total. The Methods total of 1,605 matches the sum of the SSB, NSB, and unsweetened counts (887 + 228 + 490 = 1,605), so the relative difference is 0. The SSB count of 887 also matches between Table 1 and Table 4.

Check three applies the regression consistency kernel to the Table 4 SSB nonpromotional-price coefficient (0.75, interval 0.72 to 0.77, n = 887). The point estimate lies inside its printed interval. The Table 1 cell means reproduce the same value: the Oakland change in the all-product nonpromotional price (4.73 to 5.53, a change of 0.80) minus the Sacramento change (4.47 to 4.52, a change of 0.05) gives 0.75.

Outside the kernel, the audit recomputed the difference-in-differences from the Table 1 cell means for all nine beverage-size rows and all three outcomes, giving 27 values. Twenty-four of these lie within 0.02 of the corresponding Table 4 coefficient. The three exceptions are the two cells discussed in this report, which differ from Table 4 by 4.23 and 4.30 points, and the all-product NSB promotional-price coefficient (0.09 from the means against 0.13 printed). Table 1 cell means cannot reproduce regression weights or fixed effects exactly, so the small differences are treated as expected and are not counted.

A second hand check examined the identity stated in the Methods, in which the discount equals the nonpromotional price minus the promotional price. Within each Table 1 cell this identity holds to within 0.12 for every cell except the two named here, with the largest remaining gap (0.12) in the Oakland individual-sized NSB row. For the Oakland post-tax family-sized NSB cell, the nonpromotional price 4.01 minus the discount 0.98 gives 3.03, not the printed promotional price 7.25. For the Oakland post-tax individual-sized unsweetened cell, the nonpromotional price 8.94 minus the discount 1.58 gives 7.36, not the printed promotional price 3.00. The two printed values are close to each other's identity-implied values (3.03 and 7.36), which is consistent with a transposition between the two rows. The document alone cannot establish the cause, and this report does not assert one.

The SSB nonpromotional-price cells in Table 1 show a stable implied individual-sized share of 0.287 to 0.288 across all four periods, which is consistent with a single volume-type weighting in the totals. The totals are not equal to unit-count weighted means, so the audit does not assume unit-count weights for the paper's own totals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the bound that drives check one. The printed Oakland post-tax NSB total of 4.66 lies below the printed family-sized value of 7.25, and a pooled average of the individual-sized (9.21) and family-sized (7.25) values cannot fall below 7.25. The gap is 2.59 cents per ounce. Rounding to two decimals contributes at most 0.005 per printed value, and the kernel's tolerance for the total against the subgroup mean is 0.01, so the gap exceeds that tolerance by 2.58.

To locate the value implied by the rest of the table, the audit used the Oakland pre-tax NSB row, which is internally consistent (4.44 total, 8.77 individual, 2.84 family). Solving 4.44 = w x 8.77 + (1 - w) x 2.84 gives an individual-sized share w of 0.270. Applying the same share to the post-tax row yields a family-sized mean of 2.98, given the printed total of 4.66 and individual value of 9.21. Reproducing the printed 7.25 instead would require a negative individual-sized weight of -1.32, which is not a valid weight. Under the identity-implied value of 3.03, the Table 4 coefficient is reproduced to within 0.01 (Oakland change 0.19 minus Sacramento change 0.11 gives 0.08, against a printed 0.07). Under the printed 7.25, the same calculation gives 4.30.

For the unsweetened individual-sized cell, the identity-implied value of 7.36 gives a difference-in-differences of 0.24 (Oakland change 0.41 minus Sacramento change 0.17), against a printed Table 4 coefficient of 0.18. The printed value of 3.00 gives -4.12. Each comparison combines four printed means, each rounded to two decimals, so rounding can move it by at most 0.02. That does not account for either gap.

## Falsification Checks & Alternative Explanations

Alternative explanation one is a different weighting scheme. This does not explain the NSB finding. Any nonnegative weights place a pooled mean between the subgroup means, so a total of 4.66 is incompatible with subgroup means of 7.25 and 9.21 under every weighting.

Alternative explanation two is a different product set for the total. The subgroup counts (99 and 129) sum to the total count (228), and the paper discloses no missing-data exclusion for this row. The falsification fields recorded for check one reflect this.

Alternative explanation three is rounding or a typesetting issue in the table. Rounding is bounded at 0.01 and cannot close a gap of 2.59. A typesetting or transcription error is consistent with the data but cannot be excluded from the published document, and the audit makes no claim about the origin of the value.

Alternative explanation four is that the printed Table 4 coefficients are wrong and the Table 1 cells are right. This is not supported by the NSB total and individual-sized values, which are internally consistent with each other and with the identity for the other cells, and it would not resolve the bound violation in the total.

The two clean checks (balanced-sample conservation and SSB interval containment) were run to test whether the table pipeline is internally coherent elsewhere. Both returned clean results.

A text observation is recorded but not counted. In the store audit results, the conditional discount for low-income areas (0.61, marked as significant at P<0.05 in Table 5) is described in the Results and Discussion as significant at P<0.05. The same Results paragraph states that it was not significant after the Holm-Bonferroni correction, and the Table 5 note states that only estimates with p<0.01 remained significant after that correction. The paper does not reconcile these statements.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of one deterministic check. It is provisional and should be read as a statement about the arithmetic of the printed tables, not about how the underlying data were produced or why the values appear as they do. The Nielsen scanner data are proprietary and were not available, so the audit relies only on printed aggregates. The store audit analytic dataset (S1 Dataset) is listed as supporting information but was not part of the cached record, so the store audit regressions in Tables 2 and 5 could not be recomputed. Raw store-audit means from Table 2 give an Oakland-minus-Sacramento difference-in-differences of 0.54 for SSB nonpromotional price, compared with 0.76 in Table 5 (95% interval 0.65 to 0.86). These are unweighted, unadjusted means that omit store and product fixed effects and the volume weights, so the gap is recorded as an uncounted observation rather than a discrepancy.

The table weights used for the paper's totals are not stated. The audit did not assume unit-count weights for those totals, and the NSB finding holds under any nonnegative weighting. The UNS individual-sized cell described above is not counted as a kernel finding, because no kernel mode covers cell-level identity or difference-in-differences arithmetic. The low-income text observation is also uncounted. The verdict does not address the policy conclusions of the paper, the choice of comparison city, or the parallel-trend assumption, which the paper evaluates through supplementary figures that were not analyzed.
