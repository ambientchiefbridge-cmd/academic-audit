# Audit Report: Substitution of marijuana for opioids in a national survey of US adults.

- Work ID: `psyc-pmc6777788`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0222577`
- PMCID: `PMC6777788`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The target is a 2019 PLoS ONE research article by Ishida, Wong, Cohen, Vali, Steigerwald and Keyhani. It reports an internet survey of 16,280 US adults drawn from GfK's KnowledgePanel in September and October 2017. The analytic sample is the 9,003 respondents, a printed response rate of 55.3 percent. The analysis restricts to 486 respondents who ever used marijuana and used prescribed opioids for pain in the past 12 months. Of these, 187 reported substituting marijuana for opioids and 276 did not. The remaining 23 refused the substitution question, as shown in Table 1.

The canonical source is the PMC JATS XML at the anchor `pmc_pmc6777788` (`jats_xml`, SHA-256 `26967bc86045b676386cfc954a8d2c7452b61fc295bbf8063d0cf83bc84ae1d7`). Every quote in this report was extracted from the cached full text with `desk.py quote`. The paper has two tables. Table 1 gives frequencies of opioid use, marijuana use, the substitution question, and reasons. Table 2 gives counts and printed odds ratios with 95 percent confidence intervals for each characteristic. The Supporting Information file S1 is cited but was not part of the cached source, so the baseline comparison with NSDUH (Table A) was not checked.

## Audited Claims & Verbatim Quotes

The audited quantities are the printed counts in Tables 1 and 2, the group sizes stated in the table headers, and the fifteen non-reference odds ratios with confidence intervals in Table 2. The header reads "Did Substitute Marijuana (n = 187)" and the companion header reads "Did Not Substitute Marijuana (n = 276)". Both were extracted and verified with `desk.py quote`. The Table 2 footnote, extracted verbatim, reads "Numbers are unweighted, and percentages are weighted", which governs how the printed percentages can be used. The Methods sentence "we used logistic regression to determine associations" was verified and is cited as the methods quote for the odds-ratio checks.

The printed percentages in both tables are weighted. Because the counts are unweighted, the printed percentages cannot be recomputed from the printed counts, and they are not counted as checks.

## Deterministic Forensic Verification

Method. Two families of deterministic checks were run. The first family, run with the contingency check, sums each characteristic's cells for the two outcome groups and compares the sums with the printed group sizes of 187 and 276. The second family, run with the ratio-interval check, tests whether each printed odds ratio equals the geometric midpoint of its printed 95 percent confidence interval on the log scale, within the rounding of two decimals. Totals and midpoints are derived. Printed values are taken from the tables.

Margin checks. For each of the seven characteristics the substitution row sums to 187 and the no-substitution row sums to 276 (derived). The age row gives 32+42+75+38 = 187 and 31+66+115+64 = 276. The gender row gives 82+105 = 187 and 130+146 = 276. The race and ethnicity row gives 18+23+13+133 = 187 and 27+25+16+208 = 276. Education gives 71+68+48 = 187 and 87+106+83 = 276. Household income gives 47+49+24+67 = 187 and 61+60+47+108 = 276. Employment gives 103+84 = 187 and 139+137 = 276. Legalization status gives 75+50+62 = 187 and 112+74+90 = 276. All seven checks reconcile exactly.

Table 1 reconciliation. The change-in-opioid-requirement categories sum to 486 (14+18+244+31+63+93+23, derived). The substitution group is the sum of the three reduction categories, 31+63+93 = 187 (derived), and the no-substitution group is the sum of the increase and no-change categories, 14+18+244 = 276 (derived). The refused category is 23, and 187+276+23 = 486. The opioid frequency categories and the marijuana frequency categories each sum to 486 (derived). The 9,003 respondents against 16,280 invited gives a response rate of 55.30 percent (derived), which matches the printed 55.3.

Odds-ratio midpoint checks. For each of the 15 printed odds ratios the geometric midpoint of the printed interval was computed as the square root of the product of the bounds (derived). Under the rounding of each printed bound by up to 0.005, the feasible range of that midpoint was computed, and it overlaps the rounding bucket of the printed ratio in every case. Examples are as follows. For 1.86 (0.91, 3.79) the midpoint is 1.8571 and the feasible range is 1.8508 to 1.8634, which overlaps the printed bucket of 1.855 to 1.865. For 0.94 (0.57, 1.53) the midpoint is 0.9339, the feasible range is 0.9282 to 0.9395, and the printed bucket is 0.935 to 0.945, so the overlap is 0.935 to 0.9395. All 15 checks are consistent.

Discrepancies not counted. Several printed values cannot be reproduced from the unweighted counts, and none is counted. The 41 percent figure for reduction or cessation in the text corresponds to 187 of 486 unweighted, or 38.48 percent (derived), and the difference is consistent with weighting. The 43 percent daily opioid use corresponds to 197 of 486, or 40.53 percent unweighted (derived). The 8 percent increase corresponds to 32 of 486, or 6.58 percent unweighted (derived). The reason percentages, 36, 32 and 26, correspond to 37.97, 33.69 and 21.39 percent of 187 unweighted (derived), and the denominator for the reasons is not printed. The printed odds ratios are described as multivariable, but the crude ratios from the printed counts differ: the 18 to 34 versus 65 and older crude ratio is 1.7385 (derived) against the printed 1.86, and the female versus male crude ratio is 0.8771 (derived) against the printed 0.81. The adjustment set and weights are not printed, so these differences are not counted. The Methods state that 4 missing cases were dropped from the logistic model, and the refused cases were excluded, but the analytic n of the model is not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path of each check: printed counts and group sizes are summed to a margin, and each printed odds ratio and interval is converted to a log-scale midpoint and compared with its rounding bucket. For the seven characteristic tables, the sums equal 187 and 276 exactly, so no counterfactual is needed.

For the reference categories a sensitivity value was computed. If the 23 refused respondents were allocated to the substitution group, the substitution margin would be 210 (derived) and the margins for the characteristic tables would no longer match the printed header of 187. The printed headers therefore show that refused cases were excluded from both outcome groups. For the odds-ratio checks, rounding the printed bounds by up to 0.005 moves the geometric midpoint by at most about 0.006 for the 18 to 34 ratio (derived, from the feasible range 1.8508 to 1.8634). Each printed ratio is therefore reproduced under rounding, and a larger shift would be needed to create a mismatch.

The counterfactuals are arithmetic only. The crude ratios that differ from the printed ratios, and the weighted percentages that differ from the unweighted shares, are not used to infer which model or weights the authors applied.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: weighting. The printed percentages and probably the odds ratios use GfK sampling weights, as the footnote and the Statistical analysis section state. Weighted shares differ from unweighted shares, which accounts for the differences reported above. This explanation was tested only as far as the footnote allows, because the weights are not printed.

Alternative explanation 2: adjustment. The printed odds ratios differ from crude ratios derived from the counts, which is consistent with a multivariable model that adjusts for the other characteristics. The adjustment set is described in the text as socio-demographic characteristics and state legalization status. The coefficients for the adjusted model are not printed beyond the 15 ratios and intervals, so the model cannot be refit.

Alternative explanation 3: refusals and missing data. The margin checks show that the 23 refused respondents are absent from both outcome groups. The text also states that 4 cases with missing data were dropped from the logistic model. The model sample size is not printed, so the number of cases used in each odds ratio cannot be determined from the cached text. This explanation is consistent with the margin checks but could not be tested beyond that.

Alternative explanation 4: the midpoint check is weak. A log-scale midpoint check confirms that each printed ratio sits between the printed bounds in the way a Wald interval would. It does not confirm the standard errors, the model, or the weights. The 15 checks are therefore a consistency test on the printed table, and they do not establish that the estimates are correct.

Whole-row duplication. Table 2 rows were inspected for whole-row duplication, and no row repeats the counts or test statistics of another row.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that the printed counts in Table 2 reconcile to the printed group sizes for each of the seven characteristics, and that the fifteen printed odds ratios are consistent with their printed 95 percent confidence intervals under two-decimal rounding. It does not assess the questionnaire, the sampling frame, the response rate calculation, the choice of outcome, or the validity of the substitution question, which the authors tested on a convenience sample of 40 adults.

No p-values are printed in the paper, so no p-value checks were available. The weighted percentages and the adjusted odds ratios cannot be recomputed from the printed unweighted counts, and they were not counted. The supplementary tables and the questionnaire in S1 File were not part of the cached source. The paper's own limitations, including recall bias and possible underreporting of substitution in states without legalization, are described in the text and are not re-evaluated here. Of the seven margin checks and fifteen odds-ratio checks described above, the verdict rests on all twenty-two together.
