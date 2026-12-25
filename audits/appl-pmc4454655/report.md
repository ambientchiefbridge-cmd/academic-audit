# Audit Report: Perinatal outcomes and unconventional natural gas operations in Southwest Pennsylvania.

- Work ID: `appl-pmc4454655`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0126425`
- PMCID: `PMC4454655`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2015 PLoS ONE article on birth outcomes near unconventional natural gas well operations in Southwest Pennsylvania. The analysis covers singleton births that were geocoded to a residence. Exposure is defined by distance to the nearest well, with a split at 10 miles and an inverse-distance-weighted index. The primary anchor is the PMC JATS XML record, identified by the source snapshot below.

Source anchor:

- `pmc_pmc4454655` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4454655&retmode=xml` (SHA-256: `2b4b4e4f9e98b26dec3917ab2d2da99f370b840fc08a5bb8b73bcb2c9d178d1d`)

Tables 1, 2 and 3, the Abstract and Results odds-ratio passages, and the Discussion sentence that compares smoking between groups were extracted from that record and checked against the printed values. Figures and supplementary material were not used for any check. The Methods state that group means were compared with ANOVA, proportions with chi-square tests, birth weight with multivariate linear regression, and SGA with logistic regression, all in SPSS at alpha 0.05.

## Audited Claims & Verbatim Quotes

Table 1 reports quartile-level means and standard deviations for fifteen risk-factor rows. The quartile sizes are 3,604, 3,905, 3,791 and 4,151, which sum to the printed total of 15,451. Table 2 reports unstandardized coefficients, standard errors, standardized coefficients and t values for fifteen regression terms, including the constant. Each t value was checked against the printed B and SE.

Two odds ratios are audited. The highest-exposure SGA odds ratio is printed as 1.34 (95% CI 1.10 to 1.63, p = 0.004). The continuous exposure odds ratio is printed as 1.009 (95% CI 1.003 to 1.015, p < 0.01). One text claim is compared with Table 3: the Methods and the Discussion both say mothers more than 10 miles from a well smoked more during pregnancy ("25% versus 20%"), while Table 3 prints 25.7% for the same column. Table 3 also prints birth weight of 3345.8 g for the under-10-mile column, the same figure as the Table 1 total.

Each quoted phrase was retrieved from the record with exact-match extraction, and each printed number used in a check appears in its quoted locator.

## Deterministic Forensic Verification

Table 1 rows were tested with the subgroup weighted-mean conservation mode. The four quartile means, weighted by the printed quartile sizes, were compared with the printed total at the printed precision. Fourteen rows reproduce within their rounding bounds. For example, the mother's age rows give a weighted mean of 28.59 (derived) against a printed 28.6, and the prenatal-care row gives 99.45 (derived) against a printed 99.5.

The birth-weight row does not reproduce. The quartile-weighted mean is 3345.38 g (derived), against a printed 3345.8 g. The gap is 0.42 g, against a tolerance of 0.10 g at one decimal. Its standard-deviation check is within bound.

Table 2 was tested by recomputing B divided by SE over the printed rounding of both values and comparing the result with the printed t. All fifteen rows reproduce. The pre-pregnancy-weight row is the widest: the printed t is 23.37, and the recomputed range is about 21.1 to 23.7 at printed precision. The parity row gives 16.43 (derived) against a printed 16.41.

The two odds ratios reproduce on the log scale. The CI midpoints recompute to 1.34 and 1.009, and the implied Wald p values agree with the printed values. The smoking comparison is a matched claim check: the text's 25% against Table 3's 25.7%, at a tolerance of 0.55 percentage points for the coarser precision. The gap of 0.7 points exceeds that tolerance.

![Birth-weight quartile means against the printed total](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The birth-weight gap was tested for sensitivity to rounding. Each quartile mean and the total carry at most 0.05 g of rounding. The quartile sizes sum to 15,451 and their weights sum to 1, so rounding can shift the weighted mean by at most 0.05 g and the printed total by another 0.05 g, 0.10 g together. The printed total is 0.42 g above the weighted value, so rounding alone cannot explain the gap.

An unweighted average of the four quartile means gives 3345.70 g (derived), within 0.1 g of the printed total. This is not the mean over the 15,451 infants, because the quartile sizes range from 3,604 to 4,151. It is recorded as an alternative and not as an explanation.

The smoking comparison was tested for rounding. Table 3's 25.7% becomes 26% when rounded to a whole number. Dropping the decimal would give 25%. The other percentages in the same sentence (7%, 41% and 32%, against 7.2%, 41.3% and 32.1%) are the same under either rule, so they do not show which one was used.

## Falsification Checks & Alternative Explanations

The rounding explanation was tested directly, as described above. A missing-data explanation was considered next. The Methods state that records with missing birth outcome or demographic information were excluded from the analysis, which implies that every printed column is a complete-case set. A different set of quartile memberships would therefore have to be undisclosed, and this is recorded as not established.

A transcription error in one quartile cell is possible. The extracted text could not be compared with the typeset table beyond the extracted values, so this alternative is not excluded.

For the smoking figure, the alternative that the text uses a different denominator was tested. No other denominator for the 10-mile-plus group was found in the extracted tables, and the count of 1,969 matches Table 3. The alternative that the text describes a different subgroup was not supported, because the Discussion sentence cites Table 3. Dropping the decimal remains possible, and the printed values cannot confirm it.

For Table 2, the alternative that the printed t values use a reference other than the t distribution was tested. The printed values agree with B divided by SE within rounding, which supports the t reference. For the odds ratios, asymmetric CI methods were tested: the endpoints are symmetric on the log scale within rounding, so the midpoint check holds.

## Limitations & Scope of Verdict

The verdict covers the printed values in the extracted record. Supplementary material and figure data were not retrieved and were not checked. The raw data are described as available on request and were not retrieved, so no record-level check was possible. The Table 1 checks take the printed quartile sizes as given.

The printed birth counts reconcile: 22,273 geocoded and 5,724 not geocoded births sum to the 27,997 singleton births, and this was sealed as a passing check. The step from 22,273 to 17,420 complete births (15,451 plus 1,969) is explained in the Results by missing certificate data, mainly pre-pregnancy weight, but no count per item is printed.

The following items were not sealed. The Methods say "10% of births" did not live within 10 miles of a well. The complete-case counts give 1,969 of 17,420 (11.3%), and the Results print 89% for the other group. The sentence does not state its denominator, so this was not checked by a kernel mode. The Eq. 1 inverse-distance example has no printed table value and was not checked numerically. The race figure in the Discussion (7%) is a rounded text value against Table 3's 7.2% and was not sealed. The regression specifications are stated in the Methods, but no printed fit statistic was available to test.

The two sealed discrepancies are small. The birth-weight gap is 0.42 g on a standard deviation of about 549 g, and the smoking gap is 0.7 percentage points. Neither changes the sign or the reported significance of the odds ratios, so the headline impact is recorded as not affecting the headline.
