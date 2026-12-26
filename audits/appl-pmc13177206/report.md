# Audit Report: Restrictive abortion policy climate is associated with increased depression symptoms among women in the United States: Findings from a 25-year longitudinal study.

- Work ID: `appl-pmc13177206`
- Track: `applied-econ`
- DOI: `10.1016/j.ssmmh.2026.100600`
- PMCID: `PMC13177206`
- Journal: SSM. Mental health

## Target Work & Canonical Source Anchors

- `pmc_pmc13177206` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13177206&retmode=xml` (SHA-256: `ebaac3b1b86efc83c48e497a8d214e0c6a7f3e42ae6b9468e20ec724be955311`)

The study uses Monitoring the Future panel respondents surveyed from 1990 to 2015 at ages 19 to 45 across the 50 states. The Methods give 19,881 female respondents with 50,995 observations and 15,723 male respondents with 38,618 observations. The outcome is a four-item depression index, analysed as a dichotomous score of 10 or more (log-binomial multilevel model, risk ratios) and as a continuous score (Poisson). The exposure is a count of 18 restrictive abortion policies per state and year, mean-standardised so that one unit is about four laws. Table 1 reports the complete-case sample split at the median policy climate, with a highly restrictive column of 24,817 weighted respondents and a not highly restrictive column of 42,072. Table 2 reports risk ratios for female respondents, unadjusted and adjusted. The supplementary tables and figures were not downloaded, so no number that appears only there was checked.

The JATS full text was the only source used. Every check below cites a passage from that file, and every quoted passage was verified against it with the quote gate.

## Audited Claims & Verbatim Quotes

The audited claims are the adjusted risk ratio for depression symptoms among female respondents (Table 2 and the Results and Abstract), the unadjusted and adjusted depression-score ratios, the interaction estimates by sex and by religiosity, the negative-control estimate, and the descriptive values in Table 1 and the Results paragraph that compares the two policy-climate groups. The sample-size statements in the Abstract, Methods, Table 1 caption and Table 2 caption were also compared with each other.

Quotes are not reproduced in this report. Each check in the proof file carries its own verified quotation, with the XML location.

The main quotation for the primary estimate is the Table 2 row for the adjusted association, which prints 1.07 with a 95% interval of 1.02 to 1.12. The Abstract prints the same point estimate with an upper limit of 1.11. The Results paragraph prints 1.07 with 1.02 to 1.12. The interaction estimate by religiosity is printed as 0.06 with an interval of -0.11 to 0.02, and the surrounding sentence describes the interaction test as confirming that the two religiosity strata differ.

## Deterministic Forensic Verification

The verifier ran 32 kernel checks. Six failed and are sealed as FINDING_CONFIRMED. The other 26 pass and are sealed as REPRODUCED_CLEAN. The checks fall into four groups.

Table 1 percentages (contingency, 5 checks). The sex rows, the White race row, the urban, suburban and rural rows and the non-White row were recomputed against the printed column totals of 24,817 and 42,072. Fourteen of the sixteen printed cells reproduce on the printed column totals. The non-White highly restrictive cell is printed as 24%, while 5,791 divided by 24,817 is 23.33%. The depression-symptoms cell in the highly restrictive column is printed as 14%, while 3,607 divided by 24,817 is 14.53%, which rounds to 15%. Both are sealed. The non-restrictive cells of those two rows (28% and 15%) reproduce and are recorded in the same checks.

Count totals (claim consistency, flow mode, 7 checks). The race, sex, respondent and less restrictive urbanicity counts were summed against their printed totals and reproduce exactly. The highly restrictive urban, suburban and rural counts sum to 24,818 against a column total of 24,817; these are weighted frequencies, and the difference of one is within rounding, as explained below. The female and male observation counts in the Methods (50,995 and 38,618) sum to 89,613, while the Table 1 caption prints 89,618 observations. That check is sealed.

Text against table (claim consistency, matched mode, 18 checks). The Results paragraph that compares the two policy-climate groups was compared with each Table 1 value it quotes. Fourteen of the sixteen comparisons reproduce, covering the White share, the mean age for the highly restrictive group, the rural share for the highly restrictive group, and the state-level Gini coefficient, wage gap, legislator, Republican-vote and Black-population values. Two fail. The text gives a mean age of 24 for the less restrictive group where Table 1 prints 34.26. The text gives a rural share of 28% for the less restrictive group where Table 1 prints 19%. Both are sealed. The Abstract upper limit of 1.11 and the Table 2 upper limit of 1.12 differ by 0.01, which is exactly the sum of the two half-units of rounding, so the matched comparison passes at the kernel tolerance. The Abstract and Results point estimates of 1.07 each match Table 2, so the Abstract and Results primary comparisons are counted among the 18 matched checks.

Interaction intervals (regression consistency, containment, 2 checks). The printed religiosity interaction estimate of 0.06 lies outside its printed interval of -0.11 to 0.02, and that check is sealed. The sex interaction estimate of 0.00 lies inside its interval of -0.04 to 0.06 and passes.

Hand checks that were not sealed. Each printed risk ratio lies inside its printed interval. On the log scale the midpoint of each printed interval rounds to the printed estimate: adjusted 1.07, unadjusted 0.99, high-religiosity 1.03, low-religiosity 1.08, negative-control 0.94, and depression-score 1.01 (the last from a narrow interval that the containment rule treats as containment only). The male adjusted risk ratio is printed as 1.03 in the Abstract and 1.04 in the Results; its interval of 0.99 to 1.08 allows an estimate anywhere from about 1.029 to 1.039, so both printed values are within tolerance. The Results sentence about high religiosity cites an interval of 1.00 to 1.02 for the depression-score ratio, which differs from the full-sample interval in Table 2. The two are different models, so the two intervals are compared only as separate estimates.

Unsealed, with reasons. The Table 1 p-values are design-based (Rao-Scott) and their degrees of freedom are not printed, so they were not recomputed. The Table 1 means and standard deviations cannot be tested without the individual data. The statement that there were on average 807 unique respondents per state cannot be reproduced from the printed totals, because respondents who moved are counted in more than one state. The statement that a 7% increase corresponds to over 200,000 women relies on an external population figure that is not printed in the data sections, so it was not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the six sealed discrepancies as a flow from the printed source passage to the recomputed value. Each recomputed value is one derived by the audit, not printed by the paper.

Non-White highly restrictive cell. The printed count 5,791 over the printed column total 24,817 gives 23.33%, which rounds to 23%, not the printed 24%. The printed percentage would need a column denominator between about 23,637 and 24,643. That range lies below the printed race total of 24,817 (19,026 plus 5,791), which the two race counts exhaust, so it cannot be the denominator of these counts.

Depression-symptoms highly restrictive cell. The printed count 3,607 over 24,817 gives 14.53%, which rounds to 15%, not the printed 14%. A printed 14% needs a count between 3,351 and 3,598 on the same total, so the printed count is 9 above the upper bound. A printed 14% would require a column total between about 24,876 and 26,718, which is larger than the total the paper prints.

Observation totals. The Methods counts 50,995 and 38,618 sum to 89,613. The Table 1 caption prints 89,618, a difference of 5. A caption total of 89,613 would close the mismatch, a change of one digit (8 to 3).

Mean age in the Results. The sentence gives 24 for the less restrictive group. Table 1 prints 34.26 for that column and 35.19 for the highly restrictive column. The restrictive-group value in the same sentence (35) matches, and the direction of the contrast holds on the table values (a difference of 0.93 years).

Rural share in the Results. The sentence gives 24% and 28%. Table 1 prints 24% and 19%. The 28% appears in the table as the Non-White share of the less restrictive column (28.30%), which suggests a row mix-up. The paper does not say that. The sentence states that people in more restrictive states were more likely to live in a rural area; that direction holds on the table values (24% against 19%) but not on the values printed in the sentence (24% against 28%).

Religiosity interaction. The printed interval of -0.11 to 0.02 contains zero, and the printed estimate of 0.06 lies outside it. If the printed sign were negative (-0.06), the estimate would fall inside the printed interval. The sentence describing the interaction as confirmed is not supported by the printed interval in either case.

Sensitivity. No printed value changes the direction of the primary adjusted estimate. The sealed text and table discrepancies are either in descriptive rows or in comparisons that do not enter the risk-ratio estimates.

## Falsification Checks & Alternative Explanations

Each sealed finding was rerun under the benign alternatives the paper leaves open. For the two Table 1 percentage cells, the alternatives were the block sum and the overall total, both 24,817 for the highly restrictive column. The paper states that the complete-case sample is shown in Table 1, so the printed percentages should use the printed complete-case total. No other denominator is printed. The imputed datasets used for the models are not described numerically, and their percentages are not printed, so they cannot be tested.

For the count sums, the alternatives were rounding of weighted counts and complete-case selection. Table 1 labels its cells as weighted frequencies, so each printed cell is a rounded non-integer value. Three rounded parts and a rounded total can differ by up to two from rounding alone, which explains the difference of one in the highly restrictive urbanicity rows. The observation totals are unweighted counts, so the mismatch of five cannot be explained by rounding of integer counts, and complete-case selection cannot produce a Table 1 total above the eligible-sample counts that the Methods state.

For the two text values, the alternatives were a different age statistic (median or a different sample) and a different subgroup. The Table 1 caption and the Results describe the same complete-case sample, and the table prints means, so neither alternative is stated.

For the religiosity interaction, the alternative was a reversed sign convention for the reference stratum. A reversed convention would change the sign of the estimate, not the relation between the printed estimate and its interval, so the printed pair is inconsistent under either convention. The interval is printed without a standard error, so the check tests containment only. The paper states that Wald tests were used for interaction terms on the additive scale, but it does not print the test statistic or its p value.

The matched comparison between the Abstract and Table 2 (1.11 against 1.12) is within the two half-unit tolerance and is recorded as a passing check. The male estimate (1.03 in the Abstract, 1.04 in the Results) is also within tolerance and is recorded in this report only, because it compares two text passages and no table.

## Limitations & Scope of Verdict

The verdict covers the printed content of the JATS full text only. The supplementary tables and figures were not downloaded, so the confounder-by-confounder models, the missing-data analysis and the policy-count figures were not checked. The underlying Monitoring the Future data are available by request and were not retrieved, so no individual-level recomputation was possible. The design-based Table 1 p values and the model-based confidence intervals beyond the printed values were not recomputed.

The sealed findings are small in magnitude. Two concern Table 1 percentages, two concern descriptive values in the Results text, one concerns an observation total that differs by five, and one concerns an interaction estimate whose effect on a stated conclusion is marked unclear for review. The primary adjusted estimate and its interval reproduce from the printed table. The verdict does not address whether the associations are causal, which the design cannot establish, and it does not assess the policy coding or the choice of confounders.
