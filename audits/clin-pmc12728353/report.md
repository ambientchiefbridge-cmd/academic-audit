# Audit Report: A pilot randomized controlled trial to examine the impact of a therapy dog intervention on loneliness in adult patients hospitalized in a psychiatric unit.

- Work ID: `clin-pmc12728353`
- Track: `clinical-trials`
- DOI: `10.3389/fpsyt.2025.1582767`
- PMCID: `PMC12728353`
- Journal: Frontiers in psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc12728353` (`jats_xml`): cached PubMed Central full text for PMC12728353 (SHA-256 as recorded in `source_snapshot.json`)

The study is a three-arm pilot randomized controlled trial in 60 adults hospitalized on a general psychiatry unit: an animal-assisted intervention (AAI, 20 participants), a handler-only conversational control (CC, 20) and usual care (UC, 20). Loneliness was measured with the UCLA-SF, an analog scale and the UCLA-LS, with linear mixed models for the day 2 to day 4 and pre-post changes and for the baseline to day 5 change. Five tables were cached: Table 1 (demographics and baseline), Table 2 (therapy dogs), Table 3 (measures), Table 4 (mixed-model results for the intervention phase, by sex and dog ownership) and Table 5 (UCLA-LS baseline to day 5). The cached source lists no supplement, and the CONSORT diagram (Figure 1) was not retrieved as data.

## Audited Claims & Verbatim Quotes

The abstract claims that loneliness "decreased significantly more in the AAI group relative to the CC or UC groups in daily pre/post intervention sessions, and over the course of the 3-day intervention for all participants (p <.01)". The Table 4 all-participant rows give p < 0.001 for the pre-post by group interaction on both scales and p = 0.011 for the analog day by group interaction. The Table 1 baseline text states "At baseline scores on the UCLA-LS ranged from 20 to 73 (M = 57.1, SD = 11.7)", and the Methods state "Possible scores on the UCLA-LS range from 20 to 80." Table 1 prints the overall baseline UCLA-LS row as 57.1 (11.7) with group rows 69.4 (22.4), 66.7 (36.5) and 70.4 (22.2). The 1st Analog Loneliness row prints an overall 68.9 (27.4) with group rows 56.8 (10.7), 54.2 (13.9) and 60.5 (9.5).

## Deterministic Forensic Verification

Sealed checks: 17 in total, all failing (FINDING_CONFIRMED). Seven are F or chi-square p values (`nhst`), three are ANOVA degrees of freedom (`nhst`), two are subgroup mean and SD reconciliations of Table 1 rows (`table_ratio_and_subgroup`), one is a SPRITE feasibility test of a mean and SD on the 20 to 80 scale (`sprite_milp`), and four cover percentages (`contingency`): three ethnicity cells, one check each, and the three group cells of the job-seeking row. Passing checks sealed: 0. Every sealed check takes its inputs from printed values only: the statistic, the stated degrees of freedom, the printed p, or the printed means, SDs, group sizes and percentages.

Recomputed by hand, outside the kernel, and not sealed as findings:

- Table 4 and Table 5 F tests: 65 rows were recomputed with scipy. 59 reproduce at printed precision, counting the "p < 0.001" entries, which all agree. The six that do not are the sealed checks listed above.
- Table 1 ANOVA p values: age F(2,59) = 0.22 gives p = 0.8032 (printed 0.80); BIMS F(2,59) = 0.48 gives p = 0.6212 (range 0.6181 to 0.6242 over F rounding; printed 0.623, consistent); UCLA-LS baseline F(2,57) = 1.37 gives p = 0.2623 (printed 0.262); analog F(2,59) = 0.08 gives p = 0.9232 (range 0.9186 to 0.9278; printed 0.922, consistent).
- Table 1 chi-square values: sex 5.143 (p 0.2730), ethnicity 1.067 (0.5864), marital 7.466 (0.2799), dog 0.000 (1.00) and employment 5.815 (0.9251) reproduce. Race 7.99 on 6 df gives p = 0.2388 (range 0.2385 to 0.2392 over the rounding of the statistic), consistent with the printed 0.238 within rounding. Education is sealed.
- Table 1 chi-square values recomputed from the printed counts: sex 5.143, ethnicity 1.067, marital 7.466 and education 2.499 all match. For education this confirms the statistic and df, and the p value from the counts is 0.962, not 0.952. The race counts give 7.57 rather than the printed 7.99. That row is unsealed because the UC race column sums to 22 for 20 people, so the categories may overlap.
- Table 1 percentages: every cell was recomputed. The race cell AAI Asian 2 (10%) is unsealed: it reproduces on the caption's n = 20, while the other AAI race cells (4 is 21%, 13 is 68%) need 19, and the paper does not state that the race categories are exclusive.
- Job-seeking row: 5, 6 and 6 are printed as 29%, 35% and 35%. On 20 per group they are 25%, 30% and 30%. They equal 5, 6 and 6 over the row total of 17, so they appear to be row percentages in a column-percentage table. No note says so, and the row is sealed.
- Marital status, All column: the counts sum to 59. 31 of 59 is 52.54%, printed 52%. On N = 60 that cell fits, but the married cell (17, printed 29%) gives 28%, so the column mixes two bases. It is unsealed because the paper does not print 59 or state the base for the column.
- ANOVA degrees of freedom: age, BIMS and the analog row print (2, 59). Sixty people in three groups leave 57 error df, as the UCLA-LS row prints. 59 is the total df. The printed p values are the same to the printed precision, so this is a labelling-level finding.
- Group sums: ages AAI 36.5, CC 39.9, UC 39.6 give an overall mean of 38.67, consistent with the printed 38.7. Assuming 20 per group, the implied overall SD from the group rows is 17.846 to 17.952. That overlaps the printed 17.8 (17.75 to 17.85) only in the range 17.846 to 17.85, so it was not sealed.
- The two overall rows of Table 1 each match the group values of the other row: the implied overall values of the baseline UCLA-LS row from its groups are mean 68.8 and SD 27.4, the printed values of the 1st Analog row; the implied values of the 1st Analog row are mean 57.2 and SD 11.6, the printed values of the baseline row. This pattern is what the sealed subgroup checks detect. The printed ANOVA results follow the same pattern: the group cells of the UCLA-LS row give F of about 0.09, close to the analog row's printed 0.08, and the group cells of the analog row give about 1.5, near the UCLA-LS row's printed 1.37. The group cells of the two rows therefore appear to be interchanged. The infeasible SD of 36.5 has the same likely source, since it is possible on the 0 to 100 analog scale, so these three sealed checks probably reflect one table error.

Counts: 17 sealed checks, 17 failing, 0 passing sealed. Near-threshold rows: the sample SD of the UCLA-LS UC baseline (22.2 at mean 70.4) lies just above the largest SD the scale allows with population SD (22.04), but below it with sample SD (22.57), so it was not sealed; the age SD described above; BIMS and analog ANOVA p values within F rounding.

Checks reported by `verify` are taken from its output after the final seal.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The diagram traces the sealed families: the Table 4 and Table 5 p values, and the Table 1 overall rows, degrees of freedom and percentages. For the F tests, the counterfactual that reproduces each printed p is stated in its check: df2 = 22.42 for the females group row (p = 0.0494), p = 0.013 for the all-participant baseline to day 5 row (printed 0.13), F = 0.06 for the males analog group row (p = 0.9419), and df1 = 2 for the no-dog interaction (p = 0.8698). No alternative df2 reproduces the all-participant analog day by group p of 0.011 (the limit as df2 grows is 0.0120), so that row is not explained by degrees of freedom. The no-dog UCLA-SF group cell (F(2,57.09) = 4.262) repeats the F and df of the all-participant cell (F(2,57.09) = 4.26, p = 0.019), so the statistic, rather than the p of 0.162, may be the misprinted part.

For the overall rows, no weighting of the group rows can give the printed overall mean: the baseline groups are all between 66.7 and 70.4, and the analog groups are all between 54.2 and 60.5. The group n values do not affect this conclusion. The sample SD values follow the same pattern, since the group rows imply an overall SD of 27.4 for the baseline scale (printed 11.7) and 11.6 for the analog scale (printed 27.4).

For the ethnicity percentages, no whole-number denominator turns a count of 17 into 95% (17 divided by 17.8 to 18.0 is needed), and a count of 1 gives 2% only with a denominator between 40 and 66. Neither the block sums nor the overall n of 20 can supply that denominator.

## Falsification Checks & Alternative Explanations

Methods statements used as falsification quotes: the mixed models "were used to evaluate changes in UCLA-SF and analog measures of loneliness from day 2 to day 4" and "Demographic characteristics of the three intervention groups were compared with chi squared analyses for categorical variables and one-way ANOVAs for continuous variables". The Methods also state that "Analyses used all available data with maximum likelihood estimation". That statement applies to the mixed models and does not explain a subgroup mean that lies outside its group means, so the missing-data disclosure does not rescue the overall-row checks.

Benign alternatives tried before sealing: (1) a digit error in df2 for the females group row (22.42 instead of 522.42), which reproduces the printed p; (2) a digit error in the F statistic for the males analog row (0.06 instead of 0.65); (3) a numerator df of 2 instead of 1 for the no-dog interaction, which reproduces the printed p. Each alternative is a plausible typesetting error, but the printed statistic, df and p do not agree with one another as printed, so the rows stay sealed and the alternatives are reported for the reviewer. For the control-condition SD, the largest SD possible at mean 66.7 on a 20 to 80 scale is 24.9 with a population SD and 25.6 with a sample SD at n = 20, so 36.5 is infeasible under either convention.

The abstract's p < .01 statement is not contradicted for the UCLA-SF results, where the interaction is p < 0.001. It does not hold for the analog day 2 to 4 interaction, printed as 0.011 and recomputed as 0.013. The Results also report "more improvement in the analog scale of loneliness in the CC than the other groups" over those days, which differs in direction from the abstract's general statement. The abstract does not name a scale, so no kernel check can test this, and it is described here as an unsealed observation.

Not sealed, with reasons: the enrollment rate of 27.3% matches 72 of 264, and the registry record NCT05089201 lists an actual enrollment of 72, while the paper randomized 60 and does not explain the other 12 (explained by the registry count); the employment block prints four categories while its chi-square df of 12 implies seven (inconclusive); the no-dog PP and PP*G rows have df2 of 2159.14, which is large for a mixed model of 39 people and was not tested (no stated observation count).

## Limitations & Scope of Verdict

This verdict covers the printed statistics in the cached full text: Tables 1, 4 and 5 and the text statements that quote them. It does not cover Figure 1 (CONSORT), the measures' raw data, or any analysis not printed in the source. The mixed-model results were not recomputed from participant data; only the printed F, df and p values were checked. The overall-row findings depend on the printed group values, and the transposition pattern is a description of what the printed values reproduce, not a statement about how the table was assembled. The verdict does not assess the trial's design, its generalizability, or the conclusions drawn from the comparisons.
