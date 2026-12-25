# Loneliness in the United States: A 2018 National Panel Survey (appl-pmc7323762)

## Target Work & Canonical Source Anchors

The target is Bruce and colleagues, "Loneliness in the United States: A 2018 National Panel Survey of Demographic, Structural, Cognitive, and Behavioral Characteristics," American Journal of Health Promotion, 2019, DOI 10.1177/0890117119856551, PMCID PMC7323762. The canonical source is the cached JATS full text (source_id pmc_pmc7323762). The paper reports 20,096 respondents (Abstract, Participants; Table 1 title). The Methods state that responses were required to all questions. The paper has five tables and one figure. The figure was not used in any calculation or comparison. Precheck found no supplement, no retraction, no registry number and no linked code repository.

The analysis covers Table 1 (demographics, unweighted and weighted), Table 2 (structural characteristics, unweighted and weighted), Table 3 (survey-weighted group means), and Table 4 (multivariable regression). The abstract and results text were compared with the tables where both print the same quantity.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The central claim checked here is that the printed demographic counts describe the stated sample of 20,096. The Table 1 title reads "Total Sample (N = 20 096) Demographic Characteristics, Weighted, and Unweighted Totals and Percentages." The Methods read: "In order to avoid missing data or implausible values, responses were required to all questions." Table 2 is titled "Sample Structural Characteristics, Weighted, and Unweighted Totals and Percentages." Each sealed check carries its own table locator and its own quote.

The abstract claims a survey-weighted overall mean of 44.03 (standard error 0.09). The abstract also gives standardized betas of -0.19 for social support, -0.14 for meaningful daily interactions, +0.20 for social anxiety, +0.05 for social media overuse and +0.03 for text-based social media. All five match the corresponding Table 4 rows by reading. Table 4 prints no standard errors or t values, so none of them could be recomputed.

## Deterministic Forensic Verification

The gate sealed 15 checks, all of type supplement_conservation (denominator_conservation mode): 11 returned REPRODUCED_CLEAN and 4 returned SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY. Each check sums printed subgroup counts for one block and compares the sum with main_text_n = 20,096, with declared_missing_or_excluded = 0 because the Methods require complete responses. Tables 1 and 2 contain 22 rows (11 blocks, each unweighted and weighted). Of these, 15 rows were sealed. The seven unsealed rows are age weighted, race/ethnicity weighted, marital status unweighted, living situation unweighted and weighted, and employment unweighted and weighted; each is described below.

Clean checks: gender (unweighted and weighted), age (unweighted), race/ethnicity (unweighted), census region (unweighted and weighted), urban-rural (unweighted and weighted), veteran status (unweighted and weighted), and marital status (weighted). Each of these sums to exactly 20,096. The printed percentages in these rows reproduce when recomputed against 20,096 with half-up rounding; that recomputation was done by hand and is not a sealed contingency check. These are the substantive checks behind REPRODUCED_CLEAN.

Discrepancy checks (sealed, FINDING_CONFIRMED, severity tier 2): education unweighted sums to 19,581 (515 below N); education weighted sums to 19,588 (508 below); household income unweighted sums to 19,452 (644 below); household income weighted sums to 19,597 (499 below). Under the paper's required-response statement, the education and income gaps have no declared source. 

Weighted age sums to 20,097 (one above N) and weighted race/ethnicity to 20,095 (one below). A weighted count is a sum of fractional weights printed to the nearest whole person, so each cell can be off by up to 0.5. Four cells allow a gap of up to 2.0 and five cells up to 2.5. Both one-count gaps are inside that half-unit tolerance, so they are rounding differences and were not sealed as discrepancies.

Percentage comparisons not sealed. I recomputed each printed percentage against N = 20,096 and against each row sum. These misses were not sealed as contingency checks because the gate cannot bind the space-separated denominator 20 096 or counts such as 12 450 and 16 227. Each miss is listed with both printed values:

- Marital status, unweighted (the five counts sum to exactly 20,096): Single 4,590 is 22.84% of N, printed 22%. A printed 22% implies 4,321 to 4,522.
- Living situation, unweighted: Living with others 15,815 is 78.70% of N, printed 77%. Living alone and living with others sum to exactly N, so no denominator up to N gives 77%.
- Living situation, weighted: Living with others 16,227 is 80.75% of N, printed 79%. Single-parent home 508 is 2.53% of N, printed 2%.
- Education, unweighted: Some college 5,018 is 24.97% of N, printed 26%. College degree 7,529 is 37.47%, printed 38%. Graduate degree 2,911 is 14.49%, printed 15%.
- Education, weighted: High school 3,692 is 18.37%, printed 19%. College degree 7,699 is 38.31%, printed 39%. Graduate degree 3,448 is 17.16%, printed 18%.
- Income, unweighted: $25,000-$39,999 at 3,211 is 15.98%, printed 17%. $125,000-$149,999 at 894 is 4.45%, printed 5%.
- Income, weighted: $50,000-$59,999 at 1,493 is 7.43%, printed 8%. $125,000-$149,999 at 1,501 is 7.47%, printed 8%. $150,000 or more at 1,905 is 9.48%, printed 10%.
- Employment, unweighted: Employed 11,104 is 55.25% of N, printed 57%. Unemployed 2,422 is 12.05%, printed 13%. Homemaker 1,691 is 8.41%, printed 9%.
- Employment, weighted: Employed 12,134 is 60.38%, printed 63%. Unemployed 2,100 is 10.45%, printed 11%. Retired 3,691 is 18.37%, printed 19%.

Rows that sit near a rounding threshold but pass: South, weighted (7,539) is 37.51% of N, printed 38%; Widowed, unweighted (915) is 4.55%, printed 5%. Neither is a miss, but both are within 0.05 points of the rounding boundary.

Table 3 is survey-weighted, so no conservation test applies. Table 4 prints no standard errors or t values, so its betas and P values cannot be recomputed. The abstract's values for social support (-0.19), meaningful daily interactions (-0.14), social anxiety (+0.20), social media overuse (+0.05) and Twitter use (+0.03) match the printed Table 4 values, signs included.

Row count: 22 rows run across Tables 1 and 2 (unweighted and weighted, 11 blocks), 15 rows sealed, 7 rows left unsealed as described above. The sealed check count is the number printed by verify.

## Counterfactual Mechanism & Sensitivity Analysis

The education and income gaps are the only sealed discrepancies. Each was rerun under benign alternatives. Using the row sum as the base clears all four education and income rows, but that base is an undisclosed subset of the sample and the Methods do not permit it. Using the stated 20,096 as the base leaves all four failing. The gaps as shares of N are: education unweighted 2.56% (515 of 20,096), education weighted 2.53% (508), income unweighted 3.20% (644), income weighted 2.48% (499). These are derived values.

The two weighted one-count rows clear exactly when one printed count changes by one: age weighted with 2,252 changed to 2,251 or another single count reduced; race weighted with 472 changed to 473. They were not sealed, for the rounding reason given above.

No printed value in this bundle was read from a figure. Printed values are the table counts and percentages and the N in the title and abstract. Derived values are row sums, gaps, recomputed percentages and implied count ranges.

For employment, one base between 19,311 and 19,376 (unweighted) or between 19,109 and 19,414 (weighted) reproduces all five printed percentages. That base is smaller than the sum of the five printed rows (19,924 and 19,936), so it cannot be their total, and the paper does not print it. For education and income, only the undisclosed row-sum base reproduces the printed percentages.

## Falsification Checks & Alternative Explanations

Alternative one: missing data. The paper states that responses were required, so a missing-data explanation for the education and income gaps is excluded by the Methods text as written. The Table 2 footnote lists grade school and some high school among the collected education answers. If the High school row leaves those respondents out, that could account for the education gap. The table prints no such count, and Table 3 labels the group "High school or less", so this is not confirmed. If the authors later disclose missing responses, the sealed education and income checks would need to be rerun with that declared count.

Alternative two: unprinted categories. The employment footnote lists military and don't know/not sure as collected categories. The table prints neither, so the 172 and 160 unweighted and weighted gaps may be those categories. This explanation depends on counts the paper does not print, so employment was left unsealed. The printed employment percentages do not reproduce against N or any row sum, which would still require explanation.

Alternative three: weighting. Both weightings were checked for every block. The weighted education and income gaps match the unweighted pattern, so weighting does not explain them.

Alternative four: denominator choice. The row-sum base reproduces the education and income percentages exactly. It was rejected as a benign explanation because it implies a subset of respondents the Methods do not allow, and because the living-situation percentages that reproduce only against the three-row sum (20,638 unweighted, 20,604 weighted) exceed N.

Alternative five: rounding. The age and race weighted discrepancies are one count each. Integer rounding of four or five weighted cells can produce a gap of this size, so these two rows are treated as rounding differences.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, based on four sealed discrepancy checks across education and income. Twenty-one printed Table 2 cells that miss their percentages against N are reported but not sealed, because the gate cannot bind the space-separated denominator. The verdict therefore covers only the count conservation of the printed blocks; it does not establish that the printed percentages are internally consistent with N.

The regression in Table 4 is not tested. The paper prints no standard errors or t values, and the standard deviations needed to link the unstandardized and standardized betas are not printed. The headline finding about correlates of loneliness is therefore not tested by any sealed check. The headline impact is recorded as unclear because the demographic counts feed the weighting targets and the regression sample composition, which could not be verified here.

The mean of 44.03 is survey-weighted and was not tested. No check was made of the abstract's social anxiety or social media coefficients against Table 4, because those rows print no standard errors.
