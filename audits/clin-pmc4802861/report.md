# Audit Report: Effects of a behavioral and health literacy intervention to reduce sugar-sweetened beverages: a randomized-controlled trial.

- Work ID: `clin-pmc4802861`
- Track: `clinical-trials`
- DOI: `10.1186/s12966-016-0362-1`
- PMCID: `PMC4802861`
- Journal: The international journal of behavioral nutrition and physical activity

## Target Work & Canonical Source Anchors

- `pmc_pmc4802861` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4802861&retmode=xml` (SHA-256: `9aa916cca73925f942f45f69c452a63b95948510dd685971e7ce1b06ee93a38d`)
- `ctgov_nct02193009` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02193009` (SHA-256: `51f1eabf7681be963c922af33fdbc6d7172814f026628e74bf3a11c4e3b1bd3b`)

The target is a 2016 randomized trial report in the International Journal of Behavioral Nutrition and Physical Activity. It evaluates SIPsmartER, a six-month program to reduce sugar-sweetened beverage intake, against MoveMore, a physical-activity comparison program, among adults in a medically underserved rural region of southwest Virginia. The audit used the article XML for every printed number. The registry record is pinned as a source anchor and no check depends on it. The article lists no supplementary file.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 baseline percentages and chi-square p values, the Table 3 adjusted weight change and its interval, the Table 3 BMI interval, and the sample flow from randomization to analysis. Representative verbatim passages from the article XML are:

- Table 3, weight row: "Weight, kg | 90.7 (26.4) | 90.2 (26.4) | -0.5 (-0.9, -0.0)* | 90.4 (24.3) | 90.5 (24.7) | 1.0 (-0.2, 0.4) | -0.6 (-1.1, -0.1)*".
- Results text, BMI: "non-significant 0.10 (95 % CI = -0.23, 0.43; NS) kg/m 2 gain among MoveMore participants", against Table 3: "0.10 (-0.09, 0.30)".
- Results text, weight status: "overweight (21.5 %) or obese (57.0 %)".
- Table 1, number of children: "At least 1 child in household 149 (50) 77 (49) 72 (50)" and "No children in household 147 (50) 74 (51) 73 (50)".
- Table 1 footnote: "Cells do not always equal 100 % due to rounding".
- Methods: "enrolled participants were randomly assigned to SIP smart ER ( n = 155) or MoveMore ( n = 146)".
- Results: "Retention was 74 % at 6 month follow-up" and "Five women reported being pregnant at baseline and/or the 6 month follow-up and were excluded from analysis."

## Deterministic Forensic Verification

Twenty-one deterministic checks were run. Fourteen returned a printed-value mismatch and seven reproduced the printed figures.

Mismatches in Table 1 percentages (contingency checks, each with the column total as denominator): the two children-in-household percentages in the SIPsmartER column are reversed, since 77 of 151 is 51.0 percent and 74 of 151 is 49.0 percent, while the table prints 49 and 51 (check chk-t1-children-pct-swapped, severity tier 2). Seven single-cell percentages also differ from their counts at the printed precision: African American in SIPsmartER, 10 of 151 is 6.6 percent against a printed 6; income 15,000 to 34,999 in SIPsmartER, 52 of 151 is 34.4 percent against a printed 35; income 35,000 to 54,999 in MoveMore, 21 of 145 is 14.5 percent against a printed 15; Other race in the total sample, 1 of 296 is 0.3 percent against a printed 0.5; more than one race in the total sample, 7 of 296 is 2.4 percent against a printed 2.5; Hispanic or Latina in MoveMore, 1 of 145 is 0.7 percent against a printed 0.5; and underweight in MoveMore, 2 of 145 is 1.4 percent against a printed 1.5. Each is severity tier 3.

Mismatches in the Results text percentages (contingency checks, severity tier 3): 21.5 percent overweight is printed where Table 1 counts 64 of 296, which is 21.6 percent, and 57.0 percent obese is printed where Table 1 counts 168 of 296, which is 56.8 percent.

Mismatch in a Table 1 p value (contingency check, Pearson p on the printed counts, severity tier 3): unable to work has chi-square 2.354 and p 0.124967, which rounds to 0.12 against a printed 0.13 (check chk-t1-unable-chi2). The printed statistic of 2.35 reproduces.

Mismatch in the MoveMore BMI interval (two matched-claim checks, severity tier 2): the Results sentence that cites Table 3, and the abstract, print -0.23 to 0.43 for the change of 0.10. Table 3 prints -0.09 to 0.30 (checks chk-bmi-mm-ci-lower and chk-bmi-mm-ci-upper).

Mismatch in Table 3 (regression consistency): the MoveMore adjusted weight change is printed as 1.0 with a 95 percent interval of -0.2 to 0.4. The point estimate lies outside its own interval (check chk-t3-weight-mm-ci, severity tier 2).

Reproduced checks: the SIPsmartER BMI change of -0.21 lies inside its printed interval of -0.35 to -0.06 (check chk-t3-bmi-sip-ci). The randomized arms of 155 and 146 sum to the 301 enrolled and randomized (check chk-sample-flow-155-146). Four chi-square p values reproduce at printed precision on the printed counts: race as Caucasian against all other races (chi-square 2.216, p 0.137), income in four categories (6.886, p 0.0756), education (0.152, p 0.6965) and number of children (0.053, p 0.8179). The health literacy p value of 0.18 reproduces under Fisher's exact test (0.176, derived), which the Methods name as one of the tests used; the Pearson p is 0.172.

Hand recomputations that were not run as kernel checks: every Table 1 block with all categories printed sums to its column totals, which are 296, 151 and 145. The printed cell for income of 55,000 or more, 37 of 296, is exactly 12.5 percent and prints as 12, which is consistent with round-half-to-even and was not treated as a failure. The between-arm relative effects in Table 2 equal the differences of the printed arm-level changes within rounding, and the sugar-intake intervals are centred on their estimates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The weight mismatch has a specific counterfactual. If the MoveMore point estimate were 0.1 rather than 1.0, it would lie inside its interval of -0.2 to 0.4, and the printed relative effect of -0.6 would equal the SIPsmartER change of -0.5 minus 0.1. With the printed 1.0, the relative effect would be -1.5 (derived). The unadjusted means in the same row also favour 0.1: 90.4 at baseline and 90.5 at six months gives a difference of 0.1 (derived). This supports a transcription error in the single cell, not a different analysis.

The children-in-household percentages have a simpler counterfactual. Exchanging the two printed labels reproduces both values exactly: 77 of 151 is 51.0 percent and 74 of 151 is 49.0 percent (derived). No rounding convention moves 51.0 to 49, so the pair is exchanged rather than rounded.

The p-value mismatch is very small. The exact p for the unable-to-work test lies 0.000033 below the rounding boundary at 0.125. Rounding twice, first to 0.125 and then to 0.13, would give the printed value, and so would a p taken from the rounded statistic of 2.35 (0.1253, derived). The Yates p is 0.168 and Fisher's exact p is 0.166 (derived), so neither of those tests explains it.

The single-cell percentage mismatches are rounding-scale in size, with the largest gap 0.6 percentage points (African American in SIPsmartER). Every percentage printed with a decimal in Table 1 and the weight-status sentence ends in .0 or .5 and equals the true value rounded to the nearest half percent. Rounding to a half percent first and then to a whole percent would also account for the 6, 35 and 15. The paper does not state this rule, so the values are sealed as mismatches at their printed precision.

The two MoveMore BMI intervals share a centre but differ in width: 0.66 in the text and 0.39 in Table 3 (derived). Both include zero, so the change is non-significant under either.

## Falsification Checks & Alternative Explanations

Four alternatives were tested. First, a missing-data explanation for the percentage mismatches. The rows of Table 1 sum exactly to the column totals (for example, race in SIPsmartER is 137 + 10 + 3 + 1 = 151, and in MoveMore 138 + 3 + 4 + 0 = 145), so no item-level denominator smaller than the column total is supported by the printed counts. The table footnote attributes differences to rounding, but a two-point reversal of the children pair and the 1.0 weight estimate cannot arise from rounding.

Second, a test-variant explanation for the p values. Pearson, likelihood-ratio, Yates-corrected and Fisher's exact p values were computed. Fisher's exact test reproduces 0.18 for health literacy, so that value is recorded as reproduced. None of the four gives 0.13 for unable to work.

Third, a different-analysis explanation for the weight estimate. An adjusted estimate of 1.0 with an interval of -0.2 to 0.4 cannot be a valid interval for the same estimate. No adjusted or unadjusted analysis in the printed table yields 1.0, while the unadjusted means give 0.1 (derived).

Fourth, a second-analysis explanation for the BMI interval. The Results sentence cites Table 3, and its SIPsmartER estimate and interval match the table exactly. No other analysis is labelled.

Further items are unsealed. The ethnicity chi-square of 0.48 with p 0.79 fits 2 degrees of freedom, while the printed Hispanic counts as a two-by-two table give 0.30 and p 0.59 (derived); the third category and the layout are not printed. The Table 2 relative effect on total energy intake, -234 (-444 to -24), carries the marker for p < 0.01, while its interval implies about 0.029 (derived); the kernel has no mode for a threshold marker. The age category labels 18 to 24 and 24 to 44 overlap at 24, which is a labelling matter and was not treated as a computed discrepancy.

## Limitations & Scope of Verdict

The verdict covers the printed figures in the article XML: Tables 1 to 3, the Methods and Results text, and the abstract. The registry record was pinned but not used. No supplementary file is listed, and no individual-level data were available, so model estimates were checked only for interval containment and p-value reproduction, not refitted. The exact layout of the chi-square tests is inferred from the counts, since the article does not print the test layout. The retention figure of 74 percent cannot be recomputed because no six-month completer count is printed, and the count of teach-back calls completed is not printed either.

The headline findings concern SIPsmartER's effect on sugar-sweetened beverage kilocalories and its BMI change. The reported intervals for those effects and the sugar-intake results in Table 2 reproduce from the printed figures, so the headline impact is recorded as not affected. The fourteen mismatches lie in baseline characteristics, the comparison group's weight estimate and BMI interval, and the p value of one baseline test. The BMI interval also appears in the abstract, but the change it describes is non-significant either way. The verdict is FINDING_CONFIRMED and is limited to these printed values. It makes no claim about how the discrepancies arose.
