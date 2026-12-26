# Audit Report: Sleep disturbances as risk factors for suicidal thoughts and behaviours: a meta-analysis of longitudinal studies

- Work ID: `psyc-pmc7431543`
- Track: `psychology`
- PMCID: `PMC7431543`

## Target Work & Canonical Source Anchors

- `pmc_pmc7431543` (`jats_xml`): cached PMC full-text JATS for PMC7431543, the source for every quotation below. The article reports a random-effects meta-analysis of 42 longitudinal studies published from 1982 to 2019, with 156 effect sizes (ideation k = 85, attempt k = 39, death k = 32). Each effect is an odds ratio for a sleep-related predictor and a later suicide-related outcome. Table 1 gives pooled odds ratios with 95% confidence intervals by predictor category and outcome, and Table 2 gives publication-bias diagnostics: fail-safe N, Egger's test of the intercept, and Duval and Tweedie trim-and-fill.

The article states that random-effects models were fitted with the metafor package and that odds ratios were the effect size. The supplementary reference list was not downloaded. No registry record was used, and no individual participant data are involved.

## Audited Claims & Verbatim Quotes

The abstract claims that sleep disturbances are statistically significant but weak risk factors, and the Results give an overall OR of 1.59 (95% CI 1.46-1.73) and category-specific ORs of 1.33 to 1.73 by outcome. The Results report insomnia as the strongest predictor of suicidal ideation (OR 2.10, 95% CI 1.83-2.41), and nightmares as predictors of attempt (OR 1.81, 95% CI 1.12-2.92).

The Results state: "Sleep duration did not significantly predict suicide ideation (OR 0.95 [95% CI 0.70-1.29], k = 12), or attempt (OR 1.12 [95% CI 0.75-1.68], k = 4)." Table 1 prints the same attempt interval with OR 1.10.

The Results state, for insomnia: "Point estimates were smaller predicting suicide attempt (OR 1.78 [95% CI 1.38-2.29], k = 16) and suicide death (OR 1.54 [95% CI 1.04-2.29], k = 8)." The Discussion states: "The strongest predictor of suicide death in this study was insomnia, which approximately doubles the risk of suicide death (OR 2.10). This increases the odds to 0.0003."

The Results describe the sample: "Nearly half of prediction cases (k = 75; 48.07%) were drawn from community samples; 19.23% (k = 30) were drawn from clinical samples, and 32.69% (k = 51)." The outcome split is "Suicide ideation ... (k = 85; 54.49%), followed by attempt (k = 39; 25%) and death (k = 32; 20.51%)." The measure split is "self-report (k = 110; 70.51%) ... interviews (k = 29; 18.59%), actigraphy (k = 10; 6.41%), or polysomnography (k = 7; 4.49%)."

## Deterministic Forensic Verification

Twenty-two checks were run and all 22 were sealed. Seventeen passed and five did not.

The seventeen Table 1 odds ratios were each run through the log-scale midpoint rule, and sixteen are sealed as midpoint checks. Under that rule, the printed OR should equal the geometric mean of its printed limits within rounding. Of the sixteen sealed cells, fifteen pass and one fails: sleep disturbances and suicidal ideation (OR 1.61, CI 0.60-2.69; log-scale midpoint 1.27, log gap 0.237). The sleep duration and suicide attempt cell (OR 1.10, CI 0.75-1.68) was not sealed as a kernel finding because the kernel did not flag it; by hand its midpoint is 1.12 (log gap 0.020), outside the rounding tolerance of about 0.009, and that disagreement is sealed through the claim check below.

Two claim-consistency checks compare the same printed quantity in two places. The sleep duration and attempt value differs between Table 1 (1.10) and the Results text (1.12); the printed interval supports 1.12. The insomnia and suicide death value differs between the Results (1.54) and the Discussion (2.10). The Results value is the one shown in Table 1 for that cell.

Three contingency checks covered the category counts and their percentages. The outcome split (85, 39, 32) and the measure split (110, 29, 10, 7) each partition the 156 effect sizes, and all their printed percentages reproduce at the printed decimals. The sample-type share for community samples is printed as 48.07 percent, but 75 of 156 is 48.077 percent, which rounds to 48.08. This fails the half-unit tolerance at two decimals; the other two shares reproduce.

One weighted-mean check failed. The mean follow-up is printed as 61.31 months over all cases, and as 23.61, 31.60 and 197.40 months for ideation, attempt and death. Weighted by the printed 85, 39 and 32 cases, the three means give 61.257, a gap of 0.053 where rounding allows about 0.01.

Other shares were recomputed by hand and reproduce: 22 of 42 studies (52.38%), the predictor shares of 55, 27, 16 and 13 cases (35.26, 17.31, 10.26 and 8.33%), and the age shares of 106 and 4 cases (67.95 and 2.56%). The 29.49% share for minors has no printed count and fits 46 of 156. The 76% of effects described as nonsignificant has no printed count and was not tested.

Table 2 was checked by converting each printed Egger z value to a two-sided normal p value. All five rows agree with their printed p at two decimals. The suicide-death row (z 0.02, p 0.99) agrees only at the lower end of the rounding range of z: an unrounded z between 0.015 and 0.0188 gives p of 0.985 to 0.988, which prints as 0.99, while z of exactly 0.02 gives 0.984. The ideation row (z -2.00, p 0.05) gives p = 0.0455, which rounds to 0.05; the Results treat that row as significant publication bias, which is a borderline decision at the 0.05 threshold. Fail-safe N, the trim-and-fill counts and adjusted ORs depend on study-level inputs that are not printed, and were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sleep disturbances and ideation cell, the printed lower limit of 0.60 is the one that breaks the symmetry. Replacing only that limit with 0.96 gives sqrt(0.96 x 2.69) = 1.61, which reproduces the printed point estimate. The printed value alone cannot show which limit was printed in error; the upper limit would have to be 4.32 to reproduce the point estimate with the printed lower limit. Both versions of the interval include 1, so the non-significance statement in the Results is unchanged.

For the sleep duration and attempt cell, the interval 0.75 to 1.68 has a log-scale midpoint of 1.12 (1.1225). The printed 1.10 is outside rounding, and the Results text matches the interval. Both intervals include 1.

For the insomnia and suicide death statement, the Discussion's risk arithmetic uses the base rate of 14.5 per 100,000 quoted in the same paragraph. Multiplying that base rate by 2.10 gives 0.00030, which the paper prints as 0.0003. Multiplying by the printed death OR of 1.54 gives 0.00022. The statement that insomnia "approximately doubles the risk" therefore depends on the value that the Results do not report for death. With OR 1.54, the increase in odds is about 54 percent. The significance decision in the Results is unchanged.

The 48.07 percent discrepancy changes only the second decimal of a descriptive share and does not feed any estimate.

## Falsification Checks & Alternative Explanations

For each discrepancy, the alternatives considered were a different subgroup, a different adjustment, and a typographical error. The subgroup and adjustment alternatives are ruled out: the Results and Table 1 state no covariates, the same k values appear in both places, and the same interval limits are printed in both places. The typographical alternative fits each case: a mistyped lower limit (sleep disturbances), a single digit in the point estimate (sleep duration), or a value carried from the ideation row (insomnia death, where 2.10 is the printed ideation estimate).

For the 0.0003 figure, the alternative is a different base rate or a different odds conversion. The base rate of 14.5 per 100,000 is the one the paper prints, and odds and risk differ little at this rate. Of the printed odds ratios, only 2.10 reproduces 0.0003; 1.54 gives 0.0002.

Random-effects odds ratios with log-scale intervals are the standard construction, and the other fifteen cells are symmetric on the log scale. The paper's interval method is therefore the log-scale method, and a different method does not explain the failing cell or the sleep duration cell.

For the follow-up mean, cases with a missing follow-up length would change the weights. With the printed group means, at least 17 of the 156 cases would have to be missing to reach 61.31 within rounding, and the paper reports none. Using the pooled-analysis counts of 84, 36 and 32 gives 62.09, which does not reproduce 61.31 either. An interval built on the plain odds ratio scale was also tried for the sleep disturbances cell: the midpoint of 0.60 and 2.69 is 1.645, which does not round to 1.61.

The overall estimates in the Results (1.59, 1.73, 1.54 and 1.33) and the eight moderator odds ratios (2.30, 2.48, 2.19, 1.52, 1.45, 0.78, 1.55 and 1.63) were put through the same midpoint rule and pass; they were not sealed. The statement that significant evidence of publication bias was not detected for all outcomes agrees with the all-outcomes Egger row (z -1.31, p 0.19).

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 cells, the Table 2 Egger values, the category counts and percentages, and the Results and Discussion numbers that restate them. The supplementary reference list was not downloaded. Study-level effect sizes, weights and moderator models were not printed, so the overall pooled estimates, the heterogeneity statistics, the fail-safe N values, and the trim-and-fill outputs were not recomputed. The fifteen moderator QM statistics print their degrees of freedom, and a hand recomputation of each chi-square p value agrees with the printed p; these were not sealed.

The findings concern printed values. Each affects a single number or sentence. None of the sealed discrepancies changes a printed significance decision in Table 1 or the Results. The Discussion's doubled-risk statement for insomnia and suicide death is a claim-level discrepancy. It does not affect the headline conclusion that these predictors are weak, because the Results value of 1.54 is the weaker of the two.

The Results count 85 ideation, 39 attempt and 32 death cases, which sum to 156, while the pooled analyses use 84, 36 and 32, and Table 2 also has a suicide plan row. The paper does not state how the plan cases were classed or why the pooled numbers are lower, so the two sets of counts are not necessarily the same quantity and this is unsealed. The verdict does not evaluate the search strategy, the inclusion decisions, the coding of predictors, or the moderator analyses, which the paper describes as limitations.

Checks run: 22 in total, all sealed: 17 passing and 5 discrepancies. The discrepancies are Table 1 sleep disturbances and ideation (or-dist_id), the two claim-consistency checks (cc-duration-attempt, cc-insomnia-death), the sample-type share (ct-sample-type), and the mean follow-up (wm-followup). The Table 1 sleep duration and attempt cell was run and not flagged by the kernel; its hand-computed disagreement is recorded above and is sealed through cc-duration-attempt.
