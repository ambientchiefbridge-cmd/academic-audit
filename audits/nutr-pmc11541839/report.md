# Audit Report: Derived cannabinoid product availability among online vape shops

- Work ID: `nutr-pmc11541839`
- Track: nutrition / public health (work record)
- DOI: `10.1016/j.pmedr.2024.102910`
- PMCID: `PMC11541839`
- Journal: Preventive Medicine Reports (2024)

## Target Work & Canonical Source Anchors

- `pmc_pmc11541839` (`jats_xml`): the cached full-text JATS article, PMC11541839 (`.desk` cache). The JATS file is the source for every quotation and number in this bundle. The title in the JATS matches the work record.

The study is a cross-sectional content analysis of 109 online vape shops that sold mail-order products in San Diego County, California, between March and August 2023. The sample came from map-based and browser-based searches, and the study reports product availability for 10 derived cannabinoids, overall and by retailer type. It also reports monthly website traffic from a six-month Semrush report, analysed with a hierarchical Poisson model whose output is a set of estimated marginal means (EMMs) with 95% confidence intervals. Two tables are printed: Table 1 (cannabinoid availability, any products and flavored and inhalable products, n = 109) and Table 2 (EMM website traffic by availability category, overall and by retailer type). The supplement (Supplemental Table 2 and the sensitivity analyses) was not retrieved.

## Audited Claims & Verbatim Quotes

The Results state that "vape shops that sold inhalable and flavored derived cannabinoid products received 2.5 times more average monthly website visits (Mean: 57,950; 95 % CI: 57,913-57,986) than vape shops that did not offer any cannabinoid products for sale (Mean: 23,619; 95 % CI: 3,605-23,634)." Table 2 prints "None 23,619 (23,605-23,634)." The lower confidence bound for the no-product group is therefore printed as 3,605 in the text and 23,605 in the table. This is sealed as chk-01 (CLAIM_CONSISTENCY_MISMATCH, matched comparison on confidence bounds).

The abstract highlights state that "Nearly 36% of vape shops in San Diego, California sold derived cannabinoid products" and that "About 27% of vape shops sold flavored and inhalable derived cannabinoid products." These agree with Table 1 (35.8% and 26.6%). The Results state that "Nearly three-fourths (74.4 %) of online vape shops that offered derived cannabinoid products offered them in flavored and inhalable form," which agrees with 29 of 39 shops. The text's cannabinoid-by-cannabinoid rates agree with Table 1 in every case checked.

## Deterministic Forensic Verification

Sealed check. chk-01 compares the text's lower bound (3,605) with Table 2's lower bound (23,605) for the overall no-product mean. Both are integers with zero decimals, so the tolerance is one half unit on each side, a total of 1. The gap is 20,000 visits, which far exceeds the tolerance. The text's other bound (23,634) and the estimate (23,619) match Table 2 exactly. The abstract also prints 23,605.

Table 1 percentages. All 42 printed percentages (21 rows: one overall row and 20 cannabinoids; two columns; n = 109) were tested against whole counts out of 109 at one decimal. Every value corresponds to an integer count: for example 35.8% = 39/109, 26.6% = 29/109, 21.1% = 23/109 and 7.3% = 8/109. This whole-count test (GRIM at n = 109) is consistent with the printed values but is not a substantive check under the repository rules, so it is not sealed as a clean check.

Ratios and subset counts. The two visit ratios in the text are 57,950 / 23,619 = 2.454 (printed 2.5) and 130,694 / 23,619 = 5.533 (printed 5.5). Both round as printed. The sample counts give 580 - 471 = 109 and 26 + 83 = 109, which are consistent.

Impossible subset count, not sealed. For THC-O, Table 1 prints 10.1% for any product (11 of 109) and 11.0% for flavored and inhalable products (12 of 109). A flavored and inhalable product is a subset of the products in the any-product column, so 12 cannot exceed 11. Both cells pass the whole-count test on their own, and the other 20 rows satisfy the subset relation. No repository kernel tests whether a subset count can exceed its superset, so this inconsistency is reported here and not sealed. The text repeats the flavored value (11.0% containing THC-O), so the inconsistency is in the paper's own figures.

Group label in the abstract, not sealed. The abstract says shops "offering any derived cannabinoid products received 5.5 times more monthly website visits" with a mean of 130,694. Table 2 prints 130,694 for shops in the category "Not Inhalable or Flavored," and the Results text describes the same category. Shops with inhalable and flavored products also offer a derived product, and their mean is 57,950, so "any" is not the group in Table 2. The numbers are the same in both places and only the group label differs, so no numeric check can test it.

Table 2. The EMM intervals are symmetric about their estimates within rounding (for example, 57,950 with interval 57,913 to 57,986: deviations of 37 and 36). The model is a hierarchical Poisson regression, so the EMMs cannot be reconstructed from printed data, and no kernel mode applies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the sealed comparison. If the text's lower bound were correct, the no-product interval would run from 3,605 to 23,634, a width of 20,029 visits around an estimate of 23,619, an asymmetry of about 20,014 visits below the estimate against 15 above. The other intervals in Table 2 have half-widths of about 4 to 135 visits, so a 20,000-visit lower half-width is inconsistent with the model's other outputs. These values are computed from the printed numbers.

For the unsealed THC-O row, the counterfactual is a change in one printed count. If the flavored count were 11 (10.1% rather than 11.0%), the row would satisfy the subset relation. The rounding bounds for 11.0% at n = 109 span 10.95 to 11.05, and 11 of 109 gives 10.09%, so the printed 11.0% cannot come from 11 shops. The count that the printed percentage implies is 12 of 109, and that count exceeds the 11 of 109 implied for any products. Either the any-product count is 12 (which would print 11.0%, not 10.1%) or the flavored count is 11 (which would print 10.1%). The paper's figures do not settle which.

## Falsification Checks & Alternative Explanations

For chk-01, the alternatives were: (a) a different interval method for the text, (b) an intentional different population, and (c) a transcription error. A different method is excluded because the text's upper bound matches Table 2 exactly, so only the lower bound differs. The text and table describe the same overall mean (23,619) and the same model, so the population is the same. A transcription error in the text or in the table is the remaining explanation, and the paper does not say which. The printed values show the error is in the lower bound, not in the estimate.

For the THC-O row, the alternatives were: (a) the flavored column is not a subset of the any-product column, (b) the two columns use different denominators, and (c) a transcription error. The table's column headings and the text both describe the same 109 shops. The paper does not define the any-product column as a superset of the flavored column in so many words, but the definition of "Any products" implies it. The denominators are both 109, so alternative (b) is excluded by the printed headings. The report does not assert which printed value is wrong.

## Limitations & Scope of Verdict

The audit is limited to the printed tables, the abstract and Results and Methods text in the cached JATS XML. The supplement was not retrieved, so the adjusted model in Supplemental Table 2 and the sensitivity analyses were not checked. The Semrush report was not retrieved, and the six-month total of 28,193,827 visits was not reconciled. The figures were not read from images.

The verdict is FINDING_CONFIRMED on one sealed claim_consistency mismatch (the lower confidence bound for shops offering no cannabinoid products). Severity tier 2 (table arithmetic) is assigned because the printed bound disagrees with the estimate and the other bounds by about 20,000 visits. The headline impact is recorded as does_not_affect_headline: the visit estimates and ratios that carry the headline comparison (57,950, 130,694 and 23,619) agree across the text and table, and the sealed discrepancy is in one lower bound. The unsealed THC-O subset inconsistency and the abstract group label are reported above with their reasons. The label matters to a reader of the abstract, because the 5.5-fold figure describes a narrower group than the abstract names. The report makes no statement about the legal status of any product or about the interpretation of website traffic as consumer interest.
