# Audit Report: Dividing lives: The impacts of delayed school tracking on inequalities in cognitive aging in Europe.

- Work ID: `appl-pmc13769803`
- Track: `applied-econ`
- DOI: `10.1016/j.socscimed.2026.119236`
- PMCID: `PMC13769803`
- Journal: Social science & medicine (1982)

## Target Work & Canonical Source Anchors

- `pmc_pmc13769803` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13769803&retmode=xml` (SHA-256: `6c3786060591eb9505e06c5b285a836d7a5c21ae4b68416a3ad4411a9e4ca47b`)

The article is a cross-sectional survey that adds retrospective life-course data. It links SHARE respondents aged 50 and older from 14 European countries to the legal age at first school tracking by country and birth cohort (Table 1). The estimation sample is 28,439 respondents. The outcome is summary word recall (0 to 20; mean 9.382, SD 3.426). The key parameter is the interaction between childhood SES (standardised) and tracking age centred on 11 years, estimated with country-by-cohort fixed effects and clustered standard errors at the country-by-cohort level (346 clusters). The audit covers the cached JATS XML only. The Appendix tables and figures were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the printed regression coefficients in Tables 3 to 6, with their clustered standard errors and significance stars, and the headline prose figures in the abstract and results. Each table row was extracted with `desk quote` against the cached XML. Every sealed check quotes the table row that contains its coefficient and standard error, the Table 3 footnote that carries the star legend (`***: p < 0.01`, `**: p < 0.05`, `*: p < 0.1`), and the Table 3 note that prints 346 clusters. The Table 3 legend is applied to Tables 4 to 6, which print no legend of their own. The methods sentence on clustering and the 346 clusters is quoted from the Methods section.

The abstract's figure that a one-year increase reduces the SES gradient by around 8% is derived from the printed coefficients as 0.0501/0.6129 = 0.0817 (8.2 percent, derived). That rounds to the printed 8 percent.

## Deterministic Forensic Verification

Rows run: 32 printed coefficient rows in Tables 3 to 6, including the SES main effects and the interactions. Of these, 27 carry a star and were all sealed as `nhst` checks. The other 5 carry no star (Table 3 column 1 tracking-age main effect; Table 4 college and academic-high-school interactions; Table 6 compulsory-schooling and minimum-leaving-age interactions). They were computed by hand and all have two-tailed p above 0.1 (values 0.318 to 0.859, derived), consistent with no star. They are not sealed, because the kernel tests a printed threshold and a no-star row needs an operator interpretation this bundle does not supply.

Method for each sealed check: the statistic is the printed coefficient divided by its printed clustered standard error (derived t, rounded to four decimals). The degrees of freedom are 346, the printed cluster count, which is the reference the paper implies. The two-tailed p is computed from that t. The test passes when the p falls under the threshold of the printed star level.

All 27 sealed checks return REPRODUCED_CLEAN. The stars reproduce for every row under 346 degrees of freedom, under 345, and under a normal reference, and across the full range of printed-precision bounds on beta and SE (4 decimals). Two rows sit closest to a threshold. Table 5 high-prestige interaction (-0.0057, SE 0.0023) has derived p between 0.0110 and 0.0167 across the rounding bounds, so three stars would require p below 0.01; the printed two stars hold. Table 4 no-HS interaction (0.0051, SE 0.0024) has derived p between 0.0291 and 0.0400, which keeps it below 0.05 and above 0.01.

The two-tailed convention is the one the printed stars support. Under a one-tailed reading, the Table 5 high-prestige interaction would have p about 0.0068 and three stars, which does not match the printed two stars. No other row changes its star level under a one-tailed reading.

Prose figures checked against the tables, all derived: the SES gap of 1.2 points at median tracking age (2 x 0.6129 = 1.23, which rounds to 1.2), and about 0.35 SD (1.2258/3.426 = 0.358, within the rounding of the printed 1.2) are consistent. The statement of almost 3 additional years and about 0.67 SD for education is not: 2 x 1.5460 = 3.09 years, and 3.09/4.483 = 0.69 SD. No kernel mode tests text-derived figures, so this is recorded as inconclusive and not sealed.

Count reconciliations: 37,987 - 9,012 - 465 - 66 - 5 = 28,439 exactly. The same n appears in Tables 2, 4, 5 and 6, and the n for the job outcomes (26,210 and 26,063) reconciles with 2,229 missing occupation codes and 147 armed-forces cases. These are count-only reconciliations and are not counted as substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the headline interaction (Table 3 column 2, -0.0501, SE 0.0140), the derived t is -3.58 and the derived two-tailed p is 0.0004 with 346 degrees of freedom. Changing the SE by its half-unit rounding bound (0.00005) changes p only within 0.00037 to 0.00042, so the three-star level holds for any value the printed digits allow.

Sensitivity to the degrees of freedom is small for every row, because every starred t value exceeds 2.1 in absolute value and the p values sit away from the thresholds except for the two rows discussed above. Under 345 df and under a normal reference, no star changes.

Printed values are the coefficients, standard errors, means, standard deviations, observation counts, cluster counts and the sample size. Derived values are the t statistics, the p values, the ratios and the SD equivalences. No values were read off a figure image.

## Falsification Checks & Alternative Explanations

Degrees of freedom: the paper does not state the reference distribution. The cluster count is 346. Using 345 (clusters minus one) or a normal reference gives the same star level in every sealed row, so the choice does not affect the result.

Cluster count: Table 1 lists 13 countries with 25 birth years each (1936 to 1960) and the Netherlands with 23 (1936 to 1958). That gives 348 country-by-birth-year cells if the cohort is a single birth year. The paper prints 346 clusters and does not say whether two cells are empty or how cohorts are defined. The discrepancy cannot be resolved from the printed text, so it is recorded and not sealed.

Missing data coding: the Methods section says missing cognitive tests are coded -1, and separately that 465 observations with missing cognition are dropped. The text does not say whether any -1 codes remain in the estimation sample. The 465 figure is consistent with the sample flow, but the coding is not fully specified. This is recorded as unclear.

Cohort eligibility: the Sample section says respondents born before 1960 are kept, while Table 1 includes 1960 cohorts for Belgium and the 1936 to 1960 range for several countries. The inclusive reading is used in this report. The difference affects only the cluster count discussed above.

Stability of the interaction across specifications: the coefficient on SES times tracking age is -0.0501 in Table 3 column 2 and -0.0451 in Table 6 column 3, a change of about 10 percent. The prose describes the coefficient as largely unchanged. Whether a 10 percent change is largely unchanged is a judgment, and no kernel mode tests it.

Education shares: the four printed proportions in Table 2 (0.399, 0.203, 0.146, 0.253) sum to 1.001. This lies within the rounding range of four values printed to three decimals (0.998 to 1.002). No counts are printed, so no contingency test applies.

## Limitations & Scope of Verdict

The verdict covers the 27 sealed star checks on the printed coefficients in Tables 3 to 6, with the Table 3 legend applied to Tables 4 to 6. It does not cover the Appendix tables, the robustness estimates in Appendix C, the Gateway to Global Aging policy data, the SHARE microdata, the first-job occupation coding, or the figures. The Appendix tables and figures were not retrieved, so the appendix robustness claims and the statement that the interaction survives alternative SES measures and cognitive outcomes are not tested here.

The check confirms that the printed star levels follow from the printed coefficients and standard errors under the stated degrees of freedom. It does not test the identification strategy, the parallel-trends diagnostics in Figure 6, the placebo test, or whether the estimates would survive alternative clustering. The 5 unstarred rows were computed by hand and not sealed. The text-derived figures and the cluster and missing-data points above are unsealed, with the reasons given.
