# Audit Report: Racial and Ethnic Disparities in Cesarean Delivery and Indications Among Nulliparous, Term, Singleton, Vertex Women.

- Work ID: `nutr-pmc9249704`
- Track: `nutrition-epi`
- DOI: `10.1007/s40615-021-01057-w`
- PMCID: `PMC9249704`
- Journal: Journal of racial and ethnic health disparities

## Target Work & Canonical Source Anchors

- `pmc_pmc9249704` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9249704&retmode=xml` (SHA-256: `09af6d08a3daa14461ecf2574957e0ee84a719454ae3819780d79ba41767d46c`)

The target is a retrospective cohort of 16,587 nulliparous, term, singleton, vertex deliveries at Kaiser Permanente Northern California between 1 January 2016 and 30 June 2017. The paper states that 16,824 deliveries were identified and 237 were excluded, which gives 16,587 (98.59%) included; the derived figures agree with the printed count. The race and ethnicity group sizes printed in Tables 1 and 2 (4,599 Asian/Pacific Islander, 883 Black, 3,668 Hispanic, 533 multiple races/American Indian/Alaska Native, 6,904 White) add to 16,587. The source is a single JATS XML record. The supplement count is zero, so no supplementary tables were available. The precheck found no retraction, expression of concern, or PubPeer entry for the target or its references that was surfaced by the tools.

## Audited Claims & Verbatim Quotes

The audit examined the four printed tables. Table 2 reports, for each binary perinatal or labor factor, the count and printed percentage for each race and ethnicity group, with a chi-squared p-value in the final column. The four rows sealed as checks are chorioamnionitis (printed p = 0.0005), intrauterine growth restriction (printed p = 0.006), fetal macrosomia (printed p = 0.0004), and induction of labor (printed p = 0.001). Each row's verbatim locator is stored in `proof.json` and was produced with `desk.py quote`. Table 3 reports adjusted odds ratios for cesarean delivery, fetal intolerance of labor, and failure to progress. Table 4 reports adjusted linear regression estimates for the length of the second stage of labor.

The text also states an adjusted odds ratio for cesarean delivery in each race group. Those statements are discussed under the discrepancy list below.

## Deterministic Forensic Verification

Rows run and sealed:

- Count-sum blocks, Table 1 (4 blocks: age, marital status, income, education): 19 category rows, each block sums to the printed group size in all five race groups (zero difference in every cell). Sealed: not entered as separate checks.
- Count-sum blocks, Table 2 (9 blocks, including delivery type): 19 category rows, all sum to the group sizes (zero difference). Sealed: not entered as separate checks.
- Printed count and percentage rows in Tables 1 and 2: 38 rows, 190 cells. Every printed percentage reproduces at two decimals. No cell failed. Sealed: covered by the contingency checks below.
- Chi-squared p-values in Table 2 (contingency, uncorrected Pearson, 5 x 2 tables with 4 degrees of freedom): 4 rows run and sealed as `contingency` checks, all four recomputed p-values round to the printed values. Derived p-values: chorioamnionitis 0.000538, growth restriction 0.00571, macrosomia 0.000360, induction 0.00109. Delivery type (p < 0.0001) was run once for information and not sealed, since the printed value is a bound only.
- Table 3 adjusted odds ratios (12 rows, 3 outcomes by 4 race groups): log-midpoint of each printed interval, with the 0.005 half-unit rounding on each printed value, is compatible with the printed point estimate in all 12 rows. Across the 12 rows, the derived log-midpoints span 0.758 to 1.733 on the ratio scale, and each derived range overlaps the rounding range of its printed point estimate. Not sealed, since the intervals are wide and the method is not stated.
- Table 4 adjusted regression estimates (5 rows, including intercept): standard errors derived from the printed intervals reproduce the printed p-values within the rounding of the intervals. Not sealed, because the derived standard error restates the same interval as the point estimate and p-value together.

Rows that sit near a threshold or a rounding edge: the Table 4 row for multiple races/American Indian/Alaska Native (printed β 0.19, 95% CI 0.00 to 0.38, printed p 0.06; derived two-sided p 0.050 at the point estimate and between 0.039 and 0.063 under the rounding of the printed values) lies close to the 0.05 boundary and its interval includes zero. The sealed chorioamnionitis (0.000538 derived against printed 0.0005) and macrosomia (0.000360 derived against printed 0.0004) rows fall within 0.00001 of the 4-decimal rounding edges. Both still round to the printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked is the cross-tabulation of printed counts. Each chi-squared p-value was recomputed from the printed counts alone, so the value that would have reproduced the printed figure is the value derived from the counts. The derived values are recomputed values. The printed values are the p-values printed in the table. The percentages were read from the printed table and checked against the recomputed ratios. Rounding bounds are: half of the last printed decimal for each percentage (0.005 percentage points at two decimals), and half of the last printed decimal for each p-value. Under that tolerance, a percentage row would be flagged only when the derived and printed values differ by more than two half-units. No percentage row exceeded that threshold. The read-off values from the figure images were not used in any check.

## Falsification Checks & Alternative Explanations

The four sealed checks use the uncorrected Pearson chi-squared test, which the table footnote names as the test of association. A Yates-type correction or an exact test would change the p-values, and the paper does not state that either was applied. The uncorrected test reproduces each printed p-value to the printed precision, so the sealed results hold under the stated test.

The race group sizes are identical across Tables 1 and 2 and across all rows, so no alternative denominator was needed.

Discrepancies recorded in this report but not entered as checks:

1. The text gives the adjusted odds ratio for Asian women as 1.59 with a 95% CI of 1.45 to 2.06. Table 3 gives 1.59 (1.44 to 1.76) for the same group. The text interval is the same as the Black interval (1.45 to 2.06) printed in Table 3. The printed point estimate 1.59 is not at the log midpoint of the text interval (implied 1.73), while the Table 3 interval is consistent with 1.59. This is a single text entry that the table contradicts, and it is recorded here only.
2. The text reports, without a table and with the note "data not shown", that Black women reaching 10 cm dilation have an adjusted odds ratio of 0.50 (0.30 to 0.81). The derived log-midpoint of the printed bounds lies between 0.487 and 0.499 under rounding, so the point estimate sits just outside that range. The interval method is not stated. Asymmetric log-scale intervals, such as profile-likelihood intervals, are a benign alternative, and the outcome is not tabulated, so the check cannot be run from printed data.
3. The text's adjusted odds ratios for reaching 10 cm dilation (Asian 0.77, Hispanic 0.68) are for a different outcome from the failure-to-progress column of Table 3 (Asian 1.46). They are not compared.
4. The Table 1 age mean and standard deviation and the Table 2 gestational age and birth weight rows have no printed group total. Their F-tests and weighted means were not recomputed.
5. The text statement that the cesarean rate was 22.47% (3727/16,587) matches the derived value of 22.47%.

## Limitations & Scope of Verdict

The verdict covers the four sealed contingency checks only. These four checks reproduce the printed chi-squared p-values from printed counts. Together with the 38 count and percentage rows that reconcile, they meet the threshold of at least two substantive verified checks for REPRODUCED_CLEAN. The verdict does not evaluate the regression models, which need individual-level data. The Table 3 and Table 4 values were checked only for internal arithmetic consistency and are not sealed. No raw data or supplement was available. The discrepancies in the list above are reported as observed in the printed text and tables, and none of them is counted in the verdict.
