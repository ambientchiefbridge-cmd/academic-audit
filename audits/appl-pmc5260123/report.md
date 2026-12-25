# Audit Report: The impact of out-of-pocket payments for dental care on household finances in low and middle income countries.

- Work ID: `appl-pmc5260123`
- Track: `applied-econ`
- DOI: `10.1186/s12889-017-4042-0`
- PMCID: `PMC5260123`
- Journal: BMC Public Health

## Target Work & Canonical Source Anchors

- `pmc_pmc5260123` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5260123&retmode=xml` (SHA-256 recorded in the source snapshot)

The study uses individual records from the World Health Survey (2002 to 2004) for 174,257 adults in 40 low and middle income countries, merged with country-level indicators. The outcomes are catastrophic health expenditure (CHE, 40 % or more of capacity to pay) and impoverishment. The exposure is any out-of-pocket payment for dental care in the last four weeks. The printed statistics used for recomputation are the adjusted odds ratios and 95 % confidence intervals in the abstract, Results text, Table 2 and Table 3, the country prevalences in Table 1, and the printed counts for the sample and country groups. Supplementary material is not listed for this article.

## Audited Claims & Verbatim Quotes

Two claim-consistency checks were sealed, and both pass. Each compares a printed odds ratio in the abstract with the same quantity in Table 2.

Quotes used:

- Abstract: "dental care had 1.88 (95% Confidence Interval: 1.78-1.99) greater odds of incurring CHE and 1.65 (95% CI: 1.52-1.80) greater odds of facing impoverishment, after adjustment for covariates."
- Table 2, dental care row: "Yes 1.81 [1.72-1.91]*** 1.88 [1.78-1.99]*** 1.53 [1.41-1.65]*** 1.65 [1.52-1.80]***".
- Table 3, dental care row: "Dental care 7.0 1.88 [1.78-1.99]*** 1.88 [1.78-1.99]***".
- Results, after Table 2 and before Table 3: "Results remained unchanged after further adjustment for other types of health services used in the last 4 weeks (Table 3)."

The matched comparisons use the same endpoint, arm, time window, population, adjustment label, scale and unit on both sides, with two distinct locations. Table 3 is not used in a matched comparison, because its footnote says the models also include all the listed health services. That is a different adjustment from Table 2.

## Deterministic Forensic Verification

Printed values: the adjusted odds ratios (1.88 and 1.65), their intervals, the Table 3 entries, the sample counts (62,961, 58,388 and 52,908 by income group) and the country counts (17, 15 and 8 by income group, and 10 listed exclusions from 50 eligible countries). Derived values: the tolerance for each matched comparison, which is the sum of two half-units at two decimals (0.005 + 0.005 = 0.01).

Matched comparisons (2 run, 2 sealed):

1. Abstract CHE (1.88) against Table 2 adjusted CHE odds ratio (1.88). Gap 0.00. Pass.
2. Abstract impoverishment (1.65) against Table 2 adjusted impoverishment odds ratio (1.65). Gap 0.00. Pass.

Table 3 dental care cell, not sealed. The Table 3 dental care row prints the same value and interval in both columns, 1.88 [1.78-1.99] for CHE and 1.88 [1.78-1.99] for impoverishment. Table 2 gives 1.65 [1.52-1.80] for impoverishment. The gap is 0.23, and the two intervals overlap only between 1.78 and 1.80. In every other Table 3 row, the two columns differ. The repeated cell is consistent with a copied entry, but the printed values cannot establish that. The Table 3 model adjusts for more variables than the Table 2 model, and "Results remained unchanged" does not say that the estimates are numerically the same.

Counts (not sealed as checks, because they are count-only reconciliations): 62,961 + 58,388 + 52,908 = 174,257, and 17 + 15 + 8 = 40. Eligible countries 50, less 10 listed exclusions, gives 40. The text ranges reproduce from the printed Table 3 values: 2.57 to 4.13 for the first service group and 1.53 to 1.92 for the second.

Items not sealed, with reasons:

- Table 1, Malawi. Table 1 lists Malawi in the low-income block. The Methods list Malawi among the countries excluded for missing household expenditure data. The count of 40 is consistent, but the membership is not. No kernel tests country lists, so this is recorded as inconclusive.
- Table 1, Bangladesh CHE, printed as 29.8 (8.0-31.6). The lower limit is 21.8 points below the estimate, while the upper limit is 1.8 points above it. Every other row of Table 1 has a much smaller asymmetry. At the sample size implied by the upper half-width (about 2,500, derived from a Wald standard error), a Wald interval gives a lower limit of 28.0, and a Wilson interval gives 28.0 at the same size. The printed lower limit of 8.0 is therefore not consistent with the printed estimate and upper limit. No kernel tests proportion confidence limits, so the row is not sealed.
- Table 1, all other rows. Each estimate lies inside its printed interval. This is containment only and is not substantive.
- Table 2 and Table 3, other covariates and services. No standard error, t statistic or p value is printed for these odds ratios. Only interval containment can be tested, which is not substantive.
- Stratified odds ratios in the Results (CHE 1.52, 2.34 and 1.63; impoverishment 1.38, 1.90 and 1.59). These are not printed in a table, and no standard error is given.
- Pooled prevalences (CHE 10.7 % and impoverishment 4.1 %). No printed table gives the pooled figure, so they cannot be recomputed.
- Dental care use of 7.0 %. The Results value matches Table 3, but the Table 3 column does not print a population label, so the match is recorded as inconclusive.
- Country ranges in the Results (CHE 3.1 % to 29.8 %, impoverishment 0.5 % to 10.8 %, dental care 1.5 % to 23.7 %). Each endpoint matches a Table 1 cell, but Table 1 does not print a population label, so these are not sealed as matched claims.

Totals: 2 checks sealed, both pass. Every other row is listed in the examination inventory with its status and reason.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two sealed comparisons, the kernel would report a mismatch if either printed value moved by more than 0.01, the sum of two half-units at two decimals. Both gaps are 0.00.

For the open Table 3 cell, a value near the Table 2 estimate of 1.65 (interval 1.52-1.80) would fit the statement that results were unchanged. If 1.88 is correct, the further adjustment raised the impoverishment estimate by 0.23. The paper does not comment on such a change.

Sensitivity to the headline: the paper's headline comparison is the adjusted odds in Table 2 and the abstract. Those values agree with each other (checks 1 and 2). The Table 3 cell enters only the second aim, the comparison with other services. The printed ranges in the Results (1.53 to 1.92 for the second service group) contain both 1.65 and 1.88, so the printed group range does not show which value is correct.

## Falsification Checks & Alternative Explanations

- Alternative adjustment. Table 3 adds the other health services to the model, so its estimates may differ from Table 2 for a legitimate reason. This is why the 1.65 and 1.88 pair is not sealed.
- Repeated cell. Identical estimates and intervals for two different outcomes are unusual, and no other Table 3 row shows them. This is recorded as an open question for the authors' output, not as a sealed result.
- Coincidental agreement. The two sealed comparisons also agree on both interval limits (1.78-1.99 and 1.52-1.80), not only on the point estimates.
- Country membership. Malawi appears in Table 1 and in the exclusion list. The count of 40 is the same either way, so the membership conflict does not change the reported counts, but it is recorded as inconclusive.

## Limitations & Scope of Verdict

The verdict covers the printed values in the cached full text. It does not cover the underlying survey microdata, which were not retrieved, or the supplementary material, which is not listed for this article. Table 1 does not print a population label, so matches to its cells are not sealed. No kernel tests proportion confidence limits, so the Bangladesh lower limit and the other Table 1 intervals are recorded as untested. The repeated Table 3 cell is unresolved, and settling it would need the model output or the microdata.
