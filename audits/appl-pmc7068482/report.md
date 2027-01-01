# Audit Report: Sugar-Sweetened and Diet Beverage Consumption in Philadelphia One Year after the Beverage Tax.

- Work ID: `appl-pmc7068482`
- Track: `applied-econ`
- DOI: `10.3390/ijerph17041336`
- PMCID: `PMC7068482`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

The audited article reports a quasi-experimental difference-in-differences analysis of within-person change in bottled water, sugar-sweetened beverage (SSB) and diet beverage consumption in Philadelphia, which adopted an excise tax on sugar-sweetened and diet beverages on 1 January 2017, against three comparison cities (Trenton, Camden and Wilmington). The analytic sample is 515 respondents: 357 in Philadelphia and 158 in the comparison cities. The article reports four tables; this audit uses all four.

The canonical source is the PMC JATS XML for PMC7068482, retrieved through the NCBI efetch endpoint and cached with the SHA-256 digest recorded in `source_snapshot.json`. The supplementary Tables S1 to S6 and Figures S1 to S3 were not retrieved, so every result that depends on them is untested. The only numbers used in this audit are those printed in the article body, its four tables, and the derived values recomputed from them.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages of Table 1 (baseline characteristics), Table 3 (categorical changes in frequency and ounces), Table 4B (odds ratios and 95% intervals for the direction of change), and three text figures about purchase location and survey retention. The abstract claims that 39.2% of Philadelphia respondents and 33.5% of comparison respondents decreased SSB frequency, and that 38.9% and 43.0% increased it. Those figures are the Table 3 A-ii values for SSB, and they are covered by the Table 3 checks.

The purchase-location text states that the share of respondents who bought sugary or diet beverages only outside Philadelphia rose from 15.1% (37/245) at baseline to 25.6% (65/254) at follow-up, and that the share who bought both inside and outside rose from 25.7% (63/245) to 32% (82/254). The Methods state that a total of 863 participants responded to the follow-up survey and that this is a 33% retention rate.

## Deterministic Forensic Verification

Every printed count in each Table 1 block was checked against the block's group size. The blocks are age, race/ethnicity, household income, education, BMI category, self-rated health, alcohol use, week of the baseline survey, and month pattern. For each block the total, Philadelphia and non-Philadelphia rows were tested as contingency rows with their printed group sizes (515, 357 and 158). All counts in each row add to the printed group size, and all 102 printed percentages reproduce at one decimal with half-up rounding. Binary Table 1 items (male sex, chronic condition, current smoking, cell-phone reach and border residence) print a single category, so they cannot be tested as partitions; the 15 printed percentages for these items were recomputed from their counts and all reproduce at one decimal (derived, not sealed).

Table 3 A-ii and B-ii were checked as four contingency tables, one for each combination of Philadelphia or comparison group and frequency or ounces. Each has three beverage rows with three categories; the 36 printed percentages reproduce at one decimal. The rows sum to the printed group sizes of 357 and 158. The bottled-water ounce rows match the frequency rows exactly in the printed table, so only the frequency table was separately compared for that beverage.

Table 4B reports ten distinct odds-ratio and interval pairs. Two bottled-water ounce rows repeat the frequency rows exactly and were not sealed separately. For each of the ten sealed rows, the odds ratio is the geometric midpoint of its printed 95% interval within two-decimal rounding (for example, bottled water decrease: midpoint 0.7707 against a printed 0.77). Each interval is wide (log-scale width 1.04 to 1.24), so each row is substantive. Normal-reference p values recomputed from the interval (z from the log ratio and the log interval width over 3.92) fall within the rounding bounds of the printed p values for all ten rows. Two Table 4A continuous estimates were also recomputed. Under a normal reference the results are 0.5017 for SSB ounces and 0.6471 for diet ounces, against printed 0.501 and 0.646. Under a t reference with 475 degrees of freedom they are 0.5008 to 0.5010 and 0.6464 to 0.6465 across the rounding bounds, which agree with the printed values. The paper does not state the degrees of freedom, so these rows are not sealed.

The paired-test p values in Table 2 were recomputed from the change means and standard deviations in Table 3 (t equal to the mean change divided by the standard deviation over the square root of n, with n − 1 degrees of freedom). All twelve values reproduce within the half-unit bounds of the printed mean change and standard deviation; for example, the non-Philadelphia diet frequency change has a recomputed range of 0.837 to 0.866 against a printed 0.862. Because Table 2 prints no t statistic, these are derived values and are not sealed.

Four text shares were checked against Table 1 counts. The shares 15.1% (37/245), 25.7% (63/245), 25.6% (65/254) and 32% (82/254) reproduce from the printed counts over the printed asked-subsample totals. One Methods figure fails and is sealed (chk-txt-retention): 863 of the 2,767 baseline respondents answered the follow-up survey, which is 31.2%, and the paper prints 33% retention. The baseline rate of 5.56 times per week is listed under the falsification section.

Counts of run and passed rows, counted by script after the final edit: contingency checks, 16 sealed (9 from Table 1, 4 from Table 3, 2 from the text purchase-location figures, 1 from the retention figure), with 102 + 36 + 4 + 1 = 143 printed percentages run, 142 passing and 1 failing; table-ratio checks, 10 sealed of 10 distinct rows run, all passing.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under audit is a conservation rule: each printed count and its printed percentage must share one denominator, and each printed odds ratio must sit at the geometric centre of its printed interval. Under the printed two-decimal rounding of the ten sealed ratios and limits, the largest gap between a printed ratio and the midpoint of its interval is 0.006 on the ratio scale (diet beverage decrease and increase in ounces, midpoints 1.146 and 0.906 against printed 1.14 and 0.90). The widths of those intervals on the log scale are 1.04 to 1.24, so the midpoint rule separates the printed ratios from any alternative centre by a wide margin. The kernel verdict on these rows is the authority on the tolerance applied.

For the sealed retention figure, the value that fits the printed counts is 31% (863/2,767 = 31.19%). For the two Table 4A continuous estimates, the choice of reference distribution decides the third decimal. With a t reference, the printed intervals give 0.501 and 0.646, as printed, at any residual degrees of freedom from 460 to 490 (derived). With 515 respondents and the listed covariates, degrees of freedom in that range are plausible.

## Falsification Checks & Alternative Explanations

The two Table 4A p values differ from a normal reference by 0.0007 and 0.0011, and a t reference removes the difference. This is a matter of unstated degrees of freedom and is not a discrepancy in the paper.

The sealed finding concerns the text figure "33% retention". The Methods give 863 follow-up respondents and 2,767 baseline respondents (1,514 Philadelphia and 1,253 comparison). 863 divided by 2,767 is 31.2%, and the Philadelphia and comparison shares are 31.6% and 30.6%. A 33% share requires a base between 2,577 and 2,655, which the paper does not state, and the paper's loss breakdown (no response 50%, refusal 46%, other 3%) sums to 99% rather than 100%, within rounding. The Methods name the 2,767 baseline respondents as the group that was re-contacted, so the base is stated and the mismatch is sealed. Leaving out the 3% of losses with other reasons (about 57 people, derived) gives 31.9%, which also does not round to 33.

The third item is the text statement that the observed baseline SSB consumption was "approximately 5.56 times per week". Table 2 prints a Philadelphia baseline SSB mean of 22.6 times in 30 days, which is 5.27 times per week (22.6 × 7 / 30). The paper does not state the conversion used for 5.56, so it is listed as unresolved.

The text also states that a change of three times per week is 53% of the baseline (3 divided by 5.56), which is 54.0% on that arithmetic; the wording "approximately three" makes the gap a rounding matter, and it is noted without being sealed.

Table 2 footnote figures show small gaps between a total and the sum of its rounded components (for example, non-Philadelphia SSB follow-up 14.9 against 7.6 + 4.4 + 3.0 = 15.0). Each gap is within the combined rounding tolerance of three printed components and is a rounding effect.

## Limitations & Scope of Verdict

This audit covers the four printed tables and the text figures listed above. It does not cover the supplementary Tables S1 to S6, which the article cites for the daily-consumption results and the sensitivity analyses, nor Figures S1 to S3 (sample flow, power analysis and pre-tax sensitivity). The claims about daily consumption (about 80% unchanged, 24% daily SSB) and the power-analysis values (12.1 times per month, 209 ounces per month) were not tested.

The continuous difference-in-differences estimates print intervals without standard errors, and no degrees of freedom, so their p values were recomputed by hand and not sealed. The weekly-rate text figure is unresolved for the reason given. The external studies cited for comparison (Cawley and colleagues, Silver and colleagues, and Lee and colleagues) were not retrieved, so the figures attributed to them are untested.

The verdict FINDING_CONFIRMED rests on one check, the retention percentage. The other 25 sealed checks reproduce within rounding. The finding does not affect the article's headline result, which rests on the 515 analysed respondents. The verdict does not mean that every other statement in the article has been verified.
