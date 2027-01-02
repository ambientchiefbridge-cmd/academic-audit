# Audit Report: Quitting e-cigarettes: Quit attempts and quit intentions among youth and young adults.

- Work ID: `nutr-pmc7808959`
- Track: `nutrition-epi`
- DOI: `10.1016/j.pmedr.2020.101287`
- PMCID: `PMC7808959`
- Journal: Preventive medicine reports

## Target Work & Canonical Source Anchors

- `pmc_pmc7808959` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7808959&retmode=xml` (SHA-256: `c202d278e5eee4696721909c2351884bd2391d96ca1ce1c634c1f3636247a4e5`)

The target is a 2021 survey-based analysis. The analytic sample is current e-cigarette users aged 15 to 36 from a national probability-based cohort, surveyed from September to December 2019 (n = 1158). Outcomes are a past-year quit attempt, serious intention to quit within 30 days, and general intention to quit at any time. Table 1 gives weighted characteristics and weighted outcome percentages. Table 2 gives survey-weighted adjusted odds ratios (aOR) with 95% confidence intervals from logistic regression. The audit used the PMC JATS full text. The supplement was not retrieved, so nothing in it is tested here.

## Audited Claims & Verbatim Quotes

The audited claims are the abstract percentages (54.2% general intention, 15.3% serious intention, 33.3% past-year quit attempt), the abstract and Results aORs for harm perception, dependence, daily use, female sex, Black non-Hispanic race, and friend use, and the Results statements on the direction of the serious and general intention associations. The verbatim sources are Table 2 (for every odds ratio) and Table 1 (for the TOTAL row and the weighted means). Each sealed check carries its own quotation in `proof.json`.

The abstract sentence "Among current e-cigarette users, 54.2% reported general intentions to quit, 15.3% reported intention to quit within 30 days, and 33.3% reported a past-year quit attempt" matches the Table 1 TOTAL row (33.3, 15.3, 54.2). The Results sentence "increased harm perceptions (aOR = 2.08, 95% CI: 1.49-2.92)" matches the Table 2 harm perception row for past-year quit attempt. The abstract aOR of 0.23 (95% CI 0.12-0.43) for daily use matches the Table 2 daily row. The Results statement that "Daily users had lower odds of intending to quit" matches the daily rows of the serious and general columns (0.25 and 0.35).

## Deterministic Forensic Verification

Table 2 has 48 non-reference odds ratios with 95% intervals. Each was recomputed on the log scale as the geometric midpoint of its interval and compared with the printed ratio. Every ratio to midpoint ratio fell between 0.988 and 1.012, well inside the two-decimal rounding tolerance. The standard error implied by each interval, the z statistic and the two-sided p were also computed, and the star level printed beside each ratio matched the p implied by the interval in all 48 rows. Ten of the 48 rows were sealed as `log_ratio_ci_midpoint` checks, which is the per-type limit for passing rows. The other 38 were recomputed by hand and passed, and they are not sealed. Rows run: 48. Passed: 48. Sealed: 10.

Three text-against-table values were sealed as matched claim checks: the abstract 54.2%, the abstract aOR 0.23, and the Results aOR 2.08. Each pairs a printed value in the text with the same quantity in a table, with identical endpoint, arm, time, population, adjustment, scale and unit.

Table 1 was checked by hand. The six count blocks sum to 1158 in five blocks and to 1155 in the perceived financial situation block, which footnote d explains by three missing values. Block shares sum to 100 within rounding, with the race block at 99.9. The TOTAL row outcome percentages reproduce from the age partition within rounding (33.3, 15.3 and 54.2 against 33.3, 15.3 and 54.2 from the weighted age shares).

The weighted means in the lower block of Table 1 were recombined by hand from the printed outcome prevalences and the printed group means. Nine cells were compared. Dependence reconciles in all three outcome columns (implied 1.240, 1.239 and 1.240 against 1.24). Friend use reconciles for the past-year and general columns (1.953 and 1.952 against 1.95) but not for the serious column: the printed group means 1.95 and 0.99 with a 15.3% prevalence imply 1.137, not 1.95. The harm perception row does not reconcile in any column. The printed prevalences and group means imply 2.127, 2.121 and 2.124, against a printed total of 2.59. These are survey-weighted means. The conservation kernel is not substantive for weighted means, so the four non-reconciling cells are listed as inconclusive with the reason and are not sealed.

The stars for bivariate associations in Table 1 depend on survey-weighted chi-square and Wald tests. They cannot be recomputed from the printed weighted percentages and unweighted n, so they are untested.

An automated screen flagged the three harm perception cells as standard deviations that exceed the bounds of the scale. Those values are the means for respondents without each outcome (footnote i), not standard deviations, so the flag does not apply.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The headline intention and attempt associations in the abstract depend on Table 2 odds ratios, which reproduce from their printed intervals with no rounding disagreement. Their intervals were checked against the printed stars and ratios; the sensitivity of these results to the survey weights cannot be assessed, because the weights are not printed.

For the odds ratio checks, the tolerance is set by the printed two-decimal ratios and bounds. A ratio of 0.23 with a printed interval of 0.12 to 0.43 has a midpoint of 0.227, a difference of 0.003 that is within the half-unit rounding of the ratio and the two interval limits. The daily serious ratio of 0.25 with interval 0.11 to 0.57 gives a midpoint of 0.250. No printed value would have to change to make a reported ratio fall outside its interval.

For the two weighted-mean discrepancies, the value that would reproduce the printed harm total is not determinable from the paper. The printed total of 2.59 would require an outcome-group mean of about 2.76 in the no-outcome group, against a printed value of 2.07. The friend use serious-column figure would reproduce if the no-outcome mean were 1.95 rather than 0.99. Neither change can be identified from the printed text, so both remain unsealed.

## Falsification Checks & Alternative Explanations

The odds ratio checks were run on the printed ratios and intervals only. No alternative denominator, model or correction was needed, because the check recomputes only the log-midpoint relation and the CI-implied p. Each block prints its reference category as Ref, so every ratio is read against the stated reference.

The discrepancy in the harm row could arise from a different total, a different weighting scheme, or a typesetting problem. The paper states that it uses post-stratification weights and Stata's svy extension, but it does not state how the means in the lower block were formed. The serious-column friend use value could be a transcription problem affecting one of the group means. Neither explanation can be decided from the printed material, so both are listed as inconclusive with the reason.

The note in the Results that "no demographic differences were significantly associated with quit intentions" was checked by hand. Every demographic interval in the serious and general intention columns of Table 2 includes 1. The n of 1155 in Table 2 against 1158 in Table 1 is explained by footnote a.

The abstract describes findings as showing the over-half intention to quit. The 54.2% figure matches the table. The policy conclusions are interpretive and are not tested.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 values, the abstract and the Results text. It does not cover the underlying survey data, which were not downloaded, and it does not recompute the weights, the model fit statistics, or the bivariate tests. The supplement was not retrieved, so any models reported only there are outside scope. Ten odds ratio checks and three text-against-table matches are sealed. These support REPRODUCED_CLEAN for the printed odds ratios. The weighted-mean cells listed as inconclusive are reported with their reasons and are not sealed as defects. They do not feed any abstract claim. The verdict does not address causal interpretation, generalisability to other populations, or the policy conclusions. Counts in this report were taken from the final sealed bundle: sealed checks 13 (odds ratio checks 10, matched claim checks 3).
