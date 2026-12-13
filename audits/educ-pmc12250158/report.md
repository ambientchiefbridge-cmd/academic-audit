# Audit Report: Prevalence of fast food consumption and associated factors among secondary school adolescents in Jigjiga Town Somali Region Eastern Ethiopia

- Work ID: `educ-pmc12250158`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0327787`
- PMCID: `PMC12250158`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12250158` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12250158&retmode=xml` (SHA-256: `078d7c6346dcbebfc9ad448a92584b492307b460742a17caa584277504f56a72`)

The target is a cross-sectional school survey of secondary school adolescents in Jigjiga town, Somali Region, Eastern Ethiopia, conducted in 2024 and published in PLoS One in 2025. The printed sample is 413 adolescents. Table 1 prints the age groups as 223 (17 to 19 years) and 190 (14 to 16 years), and the sexes as 183 female and 230 male. The abstract prints a prevalence of fast food consumption of 49.2 % (95% CI: 44.2, 54.1). Derived from the printed count, 203 of 413 is 49.15 %. An exact Clopper-Pearson 95% interval for 203 of 413 is 44.23 % to 54.09 %, which matches the printed interval at the printed precision. The Wald interval (44.33 % to 53.97 %) and the Wilson interval (44.36 % to 53.96 %) do not match at one decimal. The paper does not state which interval method it used. The audit used only the XML tables and the abstract text. No figure values were read, and the three figures were not used.

## Audited Claims & Verbatim Quotes

The audit tested the following printed statements. The prevalence claim in the abstract reads: "The prevalence of fast food consumption among adolescents was 49.2 % (95% CI: 44.2, 54.1)." The methods state the model type and the reporting convention: "Adjusted odds ratios (AORs) with 95% CIs were reported." Table 4 prints the age row as "Age of the respondents 17-19 94 (42.2%) 129 (57.8%) Ref Ref 14-16 109 (57.4%) 81 (42.6%) 1.84 (1.24,2.73) 2.02 (1.30, 3.16)". The sex row reads "Sex of the respondents Female 71 (38.8%) 112 (61.2%) Ref Ref Male 132 (57.4%) 98 (42.6%) 2.12 (1.43,3.15) 1.94 (1.25, 3.01)". The audited claims were the printed Yes and No counts, the printed row percentages, the printed row totals from Table 1, and the printed crude or adjusted odds ratio intervals for these two rows.

## Deterministic Forensic Verification

Four checks were run and all reproduced at the printed precision. Checks 1 and 2 are contingency checks. Each one verifies that the Yes and No counts in Table 4 sum to the Table 1 row total for the same group, and that each printed row percentage equals its count divided by that total at one decimal. For the age block, the Yes counts 94 and 109 divided by 223 and 190 give 42.15 % and 57.37 %, which round to the printed 42.2 % and 57.4 %. For the sex block, 71 divided by 183 gives 38.80 % and 132 divided by 230 gives 57.39 %, which round to the printed 38.8 % and 57.4 %. The row sums 94 + 129 = 223 and 109 + 81 = 190 match Table 1, and 71 + 112 = 183 and 132 + 98 = 230 also match.

Checks 3 and 4 are table ratio checks. Each one tests whether the printed ratio lies at the geometric midpoint of the printed interval, within the rounding bounds implied by the two-decimal interval limits. For the age adjusted odds ratio, the geometric midpoint of 1.30 and 3.16 is 2.027, and the rounding bounds allow a midpoint range of about 2.020 to 2.034, which contains the printed 2.02. For the sex crude odds ratio, the geometric midpoint of 1.43 and 3.15 is 2.120, and the rounding bounds allow about 2.113 to 2.129, which contains the printed 2.12.

Values in this section are of three kinds. Printed values are the counts, totals, percentages, odds ratios and intervals in the XML tables and abstract. Derived values are the row sums, the row percentages, the crude odds ratios and Wald intervals I computed from the Table 4 two-by-two counts, and the geometric midpoints. No values were read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Table 4 counts to the four checks. The row percentage check is sensitive to the count. For the age block, the printed 42.2 % requires the Yes count to lie between 42.15 % and 42.25 % of 223, which is 94 only. A Yes count of 93 would give 41.70 %, and a count of 95 would give 42.60 %, and both would fail the printed value. The sex block is similarly narrow. The printed 38.8 % requires a Yes count of 71 out of 183, since 70 gives 38.25 % and 72 gives 39.34 %.

For the crude odds ratios, the same two-by-two counts reproduce the printed Table 4 intervals within rounding for most rows. Recomputing the crude odds ratio for the age group gives 1.847 with a Wald interval of 1.248 to 2.732. The printed value is 1.84 with an interval of 1.24 to 2.73. The lower bound differs by 0.008. That is below the threshold set for this audit, so it is recorded in the discrepancy list below and not counted. The printed counts reproduce the printed row totals and the printed rows, so no alternative denominator or exclusion is needed to account for the crude values.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed percentages are column percentages or use another denominator. This was ruled out. The printed percentages equal the Yes count divided by the Table 1 group total, which makes them row percentages, and they reproduce at one decimal for both blocks. The second alternative is that the intervals use a different method. For the crude odds ratios the Wald interval from the printed counts reproduces the printed interval to within 0.01 on each bound. For the single prevalence, the exact Clopper-Pearson interval reproduces the printed bounds. This is consistent with the paper reporting an exact interval without naming it.

The third alternative is that the printed adjusted odds ratio intervals contain a mismatch that changes a significance decision. For the adjusted rows listed in the discrepancy list, the printed ratio lies within about 0.01 of the geometric midpoint of the printed interval, and the decision that the interval excludes 1 agrees with the printed p-value in every row. Several printed p-values differ slightly from the p-value implied by the printed adjusted interval. The differences are small and do not change the significance decision, so they are recorded below and not counted. The adjusted p-values themselves cannot be recomputed from the printed table alone because the model covariates and the full model fit are not printed.

## Limitations & Scope of Verdict

The audit used the JATS XML tables and the abstract only. No individual-level data, analysis code, or supplement was used, and the supplement files listed in the precheck were not opened. The adjusted odds ratios can only be checked for internal consistency between the printed point estimate and interval, not reproduced from data. The verdict covers four checks: two contingency checks on the age and sex blocks of Table 4 and two ratio checks on the age adjusted and sex crude odds ratios. The verdict does not evaluate the study design, the sampling frame, or the causal reading of the associated factors.

Discrepancies seen but not counted, all recorded here: the crude age lower bound printed 1.24 against 1.248 derived; the crude income ratio printed 1.47 against 1.479 derived; the crude fruit 3 to 4 times ratio printed 0.61 against 0.618 derived; the crude both-sources ratio printed 1.72 with lower bound 1.02 against 1.727 and 1.029 derived; the adjusted income midpoint printed 1.34 against a derived range of about 1.346 to 1.351; the printed p-value for living with others is "0.000", a printed truncation pattern; the printed p-value for income is 0.227 where the printed interval implies about 0.237; the printed p-value for the not-both retailer category is 0.605 where the printed interval implies about 0.616; the fruit 3 to 4 times adjusted p-value is 0.110 where the printed interval implies about 0.106; and the Table 1 category label "Ruler" appears where a rural label is expected. None of these changes a significance decision or a checked total.
