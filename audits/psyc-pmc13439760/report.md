# Audit Report: Cannabis policy priorities and public health: a survey of elected officials in California.

- Work ID: `psyc-pmc13439760`
- Track: `psych-behavior`
- DOI: `10.1186/s12889-026-27889-x`
- PMCID: `PMC13439760`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

- `pmc_pmc13439760` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13439760&retmode=xml` (SHA-256: `975a27f151fdab1cca9ef9e2905dcc7445f56a7a9ef0cab545a4aa918eb10003`)

The target paper is a survey of elected officials in California on cannabis policy. The cached full text reports 250 respondents in Table 1, of whom 155 were included in the political-affiliation analysis. The analysis sample in Tables 2 to 4 consists of 80 Democrats, 38 Republicans and 37 Independents, as stated in the Table 3 footnote. Table 3 reports odds ratios with 95% confidence intervals and overall p-values from likelihood ratio tests on logistic regressions, and Table 4 stratifies the same comparisons by whether cannabis retail was banned or allowed in the respondent's jurisdiction. The only source used here is the JATS full text. The figure in the cache was not read, and no supplementary file was used.

The printed Table 1 counts reconcile internally. The position rows sum to 250 (202 city council, 27 board of supervisors, 2 county district attorney, 8 county sheriff and 11 state legislature). Among the 202 city council respondents, the party columns 77, 30, 31 and 64 sum to 202, and the retail columns 113 and 89 also sum to 202.

## Audited Claims & Verbatim Quotes

The Table 2 row for licensing of medical retailers prints the total and party counts as "Licensing of medical retailers 107 (56%) 60 (75%) 16 (42%) 13 (35%)". The Table 3 row for the same outcome prints the odds ratios as "Licensing of medical retailers 0.24 (0.11 , 0.55) 0.18 (0.08 , 0.42) 0.74 (0.29, 1.89)". The Table 3 row for opposition to legal commerce prints "Opposition to legal commerce 5.91 (1.09, 32.01)". The Table 3 footnote states the analysis sample as "there were 80 Democrats, 38 Republicans, and 37 Independents", and states that the overall association is "based on likelihood ratio tests derived from logistic regressions".

All quotations above were extracted with the verified quote tool against the cached JATS file. Values written in this report without quotation marks are either printed table values or derived values from my own arithmetic, as labelled.

## Deterministic Forensic Verification

Four checks were run. Each carries the verdict REPRODUCED_CLEAN.

1. Contingency for licensing of medical retailers (`chk-1`): the table [[60, 20], [16, 22], [13, 24]], row totals 80, 38 and 37, stated N = 155. The yes counts are printed in Table 2, and the no counts are derived by subtraction. Printed column percentages 75, 42 and 35 match 60/80 = 75.0, 16/38 = 42.1 and 13/37 = 35.1 at the printed precision.
2. Odds ratio, Republicans versus Democrats, licensing of medical retailers (`chk-2`): printed 0.24 (0.11, 0.55). From the Table 2 counts, OR = (16 x 20)/(22 x 60) = 0.2424 with Wald 95% CI 0.1069 to 0.5499, which rounds to the printed values.
3. Odds ratio, Independents versus Democrats, licensing of medical retailers (`chk-3`): printed 0.18 (0.08, 0.42). From the counts, OR = (13 x 20)/(24 x 60) = 0.1806 with Wald 95% CI 0.0777 to 0.4197, which rounds to the printed values.
4. Odds ratio, Republicans versus Democrats, opposition to legal commerce (`chk-4`): printed 5.91 (1.09, 32.01). The geometric midpoint of the printed bounds is 5.9069, consistent with the printed 5.91 within rounding.

For checks 2 to 4, the rounding windows were computed from the printed decimals, not asserted. The geometric midpoint of the printed interval for check 2 lies in 0.2392 to 0.2526, overlapping the ratio window 0.235 to 0.245. For check 3 the window is 0.1764 to 0.1901, overlapping 0.175 to 0.185. For check 4 the window is 5.8928 to 5.9208, overlapping 5.905 to 5.915.

The printed overall p-values were not recomputed. They come from likelihood ratio tests on logistic regressions, and the regression inputs are not printed, so they cannot be reproduced from the table values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed counts feed the checks. The sensitivity of the party percentages to a single respondent is computed from the denominators: one Republican changes the Table 2 percentage by 2.6 points (1/38), one Democrat by 1.25 points (1/80) and one Independent by 2.7 points (1/37). The odds ratios are more sensitive than the percentages, because the cells are small. Moving one Republican respondent from no to yes changes the Republican-versus-Democrat odds ratio from 0.2424 to (17 x 20)/(21 x 60) = 0.2698, a change of about 11 percent (0.2698 divided by 0.2424 is 1.113).

One precheck lead was examined and is not counted. Table 4, in the Independents-versus-Republicans column for retail-allowing jurisdictions, prints the law enforcement cell as 0.02 (0.00, 0.48). A literal check of a printed lower bound of 0.00 for a ratio flags it as non-positive. Under rounding, the printed ratio lies in 0.015 to 0.025 and the printed upper bound in 0.475 to 0.485. If the interval is log-symmetric about the ratio, the implied lower bound L = r squared divided by U lies between 0.00046 and 0.00132, which is below 0.005 and therefore prints as 0.00. The cell is consistent with rounding, so it is reported and not counted as a defect.

## Falsification Checks & Alternative Explanations

The methods quotes are the Table 3 footnote statements quoted above. The main alternative explanation for any apparent mismatch between the Table 2 counts and the Table 3 odds ratios is that the odds ratios came from a different model, such as the stratified or adjusted logistic regressions, or from a different analysis sample. The printed Table 3 odds ratios for the three licensing-of-medical-retailers comparisons (0.24, 0.18 and 0.74 at two decimals) match the unadjusted two-by-two Wald intervals computed from the Table 2 counts, which is the simplest explanation for the printed values.

The Table 1 Democrat count of 85 differs from the 80 Democrats in the analysis. The Table 2 footnote describes the exclusions, which remove respondents without a party, respondents representing more than one jurisdiction, and respondents who did not answer all questions. This difference is explained by those exclusions and is not counted.

## Limitations & Scope of Verdict

The verdict covers the four checks above, which use printed counts and printed intervals from the cached JATS full text. The contingency check tests only the printed margins and percentages for one outcome. The odds-ratio checks test whether the printed ratios and intervals are consistent with the printed counts under the Wald method, at the printed decimal precision. The checks do not test the adjusted models, the likelihood ratio p-values or the stratified results in Table 4, because the regression inputs are not printed. The sample is small: 37 Independents and 38 Republicans produce wide intervals, and the sensitivity table above shows that a single respondent moves some cells substantially. The verdict does not assess the sampling frame, the response rate, the survey instrument or the policy conclusions drawn in the paper. The figure and supplementary files were not used. The verdict is REPRODUCED_CLEAN for the four checks listed, with the precheck lead and the Table 1 sample difference disclosed and not counted.
