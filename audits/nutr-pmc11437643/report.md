# Audit Report: Effects of physical and psychological multimorbidity on the risk of dementia: multinational prospective cohorts and a meta-analysis.

- Work ID: `nutr-pmc11437643`
- Track: `nutrition-epi`
- DOI: `10.1186/s12916-024-03642-2`
- PMCID: `PMC11437643`
- Journal: BMC medicine

## Target Work & Canonical Source Anchors

The audited article reports two prospective cohorts, the US Health and Retirement Study (HRS) and the Survey of Health, Ageing and Retirement in Europe (SHARE), with follow-up from 2012 to 2018. The article reports 30,313 (HRS) and 39,300 (SHARE) participants aged 60 years or older at baseline, reduces these to 9926 (HRS) and 6699 (SHARE) with normal cognition, and analyses 8543 (US) and 5939 (continental Europe) participants after excluding records with missing exposure or covariate data. The exposure has four groups: none, physical disorder only, psychological disorder only, and both. The outcome is dementia, analysed with competing-risk models (Fine-Gray) in three nested models, with DerSimonian-Laird pooling across the two cohorts.

The canonical source is the JATS XML of the article, cached from the PMC efetch endpoint (`pmc_pmc11437643`, SHA-256 `86df1c4c0000c0787ddbed36130fb679dc953a6474a5815b0aaa8a4ca4b79421`). The two printed tables in the main text are Table 1 (characteristics by exposure group, with column percentages and chi-square P values for each region) and Table 2 (dementia incidence and hazard ratios with 95% CIs). The supplementary file (Additional file 1, Tables S1 to S6) was not retrieved, and the flow diagram (Figure 1) and subgroup forest plot (Figure 2) were not read as images. Those items are therefore outside the verified scope.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 counts, percentages and P values; the Table 1 N-row percentages (17.29% and 15.52%); the Table 2 hazard ratios and intervals in the univariate, adjusted and pooled models; the incidence rates in the Results (6.21 and 8.27 per 1000 person-years); and one sentence about sex composition in the continental European sample.

The sex sentence in the Results reads: "with 2512 (42.3%) being female". The Table 1 Gender block for continental Europe prints "Female 823 (55.01) 1720 (53.80) 162 (73.97) 722 (70.30)" and "Male 673 (44.99) 1477 (46.20) 57 (26.03) 305 (29.70)". The US Results sentence reads "4984 (58.34%) being female", and the US Female cells in Table 1 are 427, 3603, 41 and 913.

Table 2 prints the Model 3 multimorbidity hazard ratio for continental Europe as "1.86 (1.08, 3.21)" and for the US as "2.76 (1.61, 4.72)". The Results text gives the same values (aHR = 1.86; 95% CI: 1.08, 3.21 and aHR = 2.76; 95% CI: 1.61, 4.72). The pooled Model 3 value is printed as "2.15 (1.27, 3.03)", matching the Results text (aHR = 2.15; 95% CI: 1.27, 3.03).

## Deterministic Forensic Verification

Thirty-nine checks were run and all thirty-nine were sealed. Thirty-eight of them reproduce: they are contingency checks on Table 1, log-scale midpoint checks on the individual-cohort hazard ratios, and the N-row percentage checks. One is a discrepancy, sealed as a finding. Every sealed check is listed in the examination inventory of the proof.

Table 1 was checked with 18 contingency checks (nine blocks in each region) and two N-row checks. The Pearson chi-square test with uncorrected P values was used because the Methods name the chi-square test for categorical variables. Every block's counts sum to the printed column N: 1496, 3197, 219 and 1027 in continental Europe, and 794, 6354, 69 and 1326 in the US. All 192 block percentages reproduce when each count is divided by its column N and rounded to the printed decimals. The eight N-row percentages reproduce when each count is divided by the regional total (5939 or 8543). Recomputed P values are below 0.001 in every block that prints "< 0.001", including the US Smoking block (recomputed about 2e-8) and the US Drinking block (about 2e-17). The two blocks that print a numerical P value reproduce: continental Europe Drinking (recomputed 0.2146, printed 0.215) and continental Europe Smoking (recomputed 0.0840, printed 0.084).

Table 2 was checked with 18 hazard ratio checks, one per cohort row and model (six rows by three models). Each check tests whether the printed ratio sits on the log-scale midpoint of its printed interval within the printed rounding. All 18 reproduce. The implied log midpoints are, for example, 1.755 for continental Europe physical disorder in Model 1 (printed 1.75) and 2.591 for continental Europe multimorbidity in Model 1 (printed 2.59).

The nine pooled rows of Table 2 were run through the same kernel check and all nine are flagged. Six flags are log-scale asymmetry (for example, the pooled Model 1 multimorbidity row prints 3.08 (1.69, 4.47), whose log-scale midpoint is 2.749), and the three pooled "only psychological disorder" rows, printed 0.99 (-0.76, 2.74), 0.87 (-0.66, 2.39) and 0.83 (-0.69, 2.36), have a negative lower bound. These nine rows are listed as unsealed below.

The sex sentence was tested with a flow check. The four continental European exposure groups partition the analysed sample, so their female counts should sum to the female total in the Results. The Female cells sum to 3427 (57.7% of 5939), not 2512. The printed 2512 equals the sum of the four Male cells (673 + 1477 + 57 + 305 = 2512), and 2512/5939 = 42.3%. The discrepancy is 915 participants. This check is sealed as a finding.

Incidence in the Results was checked by derivation. Person-years are not printed. Using each group's printed case count and printed rate, the implied person-years are 24,788 to 24,835 for continental Europe and 47,968 to 48,034 for the US. The implied overall rates are 6.201 to 6.213 per 1000 person-years (printed 6.21) and 8.265 to 8.276 (printed 8.27). Both printed values fall inside the derived bounds. This derivation is recorded by hand and is not a kernel check.

Table 2 proportions printed as "n/N" (for example 0.01 for 22/1496) were checked by hand. Each equals its count over the printed denominator rounded to two decimals: 22/1496 = 0.0147, 86/3197 = 0.0269, 2/219 = 0.0091, 44/1027 = 0.0428, 16/794 = 0.0202, 272/6354 = 0.0428, 4/69 = 0.0580 and 105/1326 = 0.0792. The denominators match the Table 1 N row in every case.

The Results percentages for the univariate and adjusted hazard ratios (86%, 176% and 115%) equal the printed ratios minus one, expressed as percentages.

Unsealed rows and claims, each with its reason:

1. Pooled hazard ratios, Table 2 pooled outcome rows (nine values, including the pooled Model 3 value of 2.15 (1.27, 3.03) used in the Abstract). The paper states that DerSimonian-Laird random-effects pooling was used, but it does not state the scale on which the pooled intervals were computed. The printed intervals are symmetric about each point estimate on the linear scale; for example, the Model 3 multimorbidity interval has midpoint (1.27 + 3.03) / 2 = 2.15, while its log-scale midpoint is 1.962. The three pooled "only psychological disorder" intervals have negative lower bounds, which would be impossible for a log-scale ratio interval but are consistent with a linear-scale interval. Because the pooling scale is not stated, the nine rows are not sealed as findings.
2. Supplementary Tables S1 to S6 and the reclassification estimates quoted in the Results (134% and 165%) were not retrieved, so they are not checked.
3. Median ages and interquartile ranges in the Results (71.00 years, IQR 65.00 to 78.00) are not printed in a table and cannot be recomputed from the tables.
4. The sample-flow counts in the Methods (30,313, 39,300, 9926 and 6699) depend on Figure 1, which was not read. Only the reuse of 9926 and 6699 in the sensitivity analysis was compared with the text.
5. Pseudo log-likelihoods and model degrees of freedom in Table 2 have no kernel mode.

The eight Table 1 count/percentage leads from the lead screen all concern the N-row percentages. Those percentages are of the regional total (5939 or 8543), not of the column-header N that the screen assumed. Each reproduces with the regional total, so none is a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that would reconcile the sentence with the table is a label or value swap in the continental European Gender rows. If the Female and Male rows (counts and percentages together) were exchanged, the Female cells would sum to 2512 and the Male cells to 3427, and the Results sentence would agree. The US Gender block shows the opposite arrangement: its Female cells sum to 4984, which matches the US Results sentence (58.34%) and so supports the printed labels for the US. The paper does not state which reading is intended, and the printed text and table cannot both be correct as printed.

Rounding sensitivity for the sentence's percentage: 2512 divided by 5939 is 42.297%, and the bounds from a count of 2511.5 to 2512.5 are 42.288% to 42.305%. The printed 42.3% lies inside these bounds, so the percentage is consistent with 2512 and not with 3427. For the Female cells summed to 3427, the percentage of 5939 is 57.703%.

For the pooled intervals, a sensitivity check of the scale assumption was run without sealing. The printed Model 3 multimorbidity interval (1.27 to 3.03) has a log-scale midpoint of 1.962, not the printed point estimate 2.15, while its linear midpoint is exactly 2.15. The pooled rows therefore fit a linear-scale interval better than a log-scale one. Because the paper does not state the scale, the pooled rows remain unsealed rather than being classed as a finding.

## Falsification Checks & Alternative Explanations

The sex-sentence finding was tested against the following alternatives. First, the Results sentence could refer to a different population; the sentence refers to the same 5939 continental European participants described in the same paragraph, so no different population is stated. Second, unanswered sex items could explain a shortfall. They cannot here: in each continental European exposure group the Female and Male cells sum to the group N (for example 823 + 673 = 1496), so the Gender item is complete for all 5939 participants and the Female cells must total 3427. Third, the difference could be a rounding effect; the 915 gap is far outside the half-unit rounding tolerance of any printed count. Fourth, the US Gender block agrees with its text, which argues against a systematic labelling error in the table as a whole.

The Table 1 chi-square checks were tested against two alternatives: that the P values come from a different test, and that the columns are categorised differently. The Methods name the chi-square test for categorical variables, and the recomputed uncorrected Pearson P values match the printed values at the printed precision. A likelihood-ratio form was also computed for the two borderline rows (continental Europe Drinking 0.2289 and Smoking 0.0827). The printed 0.215 and 0.084 correspond to the Pearson form, so the Pearson reading is the one that reproduces the table.

The hazard ratio midpoint checks were tested against the alternative that the printed intervals are asymmetric by method. A passing result under the log-scale assumption does not depend on that alternative, because the kernel result is a reproduction at the printed precision.

Pooled rows were tested against two alternatives: linear-scale pooling and a rounding error in the printed bounds. Both are plausible from the text alone, and neither is stated, so the pooled rows are unsealed as noted above.

## Limitations & Scope of Verdict

This verdict covers the two printed tables in the main text, the Results sentences that quote their values, and the derived incidence figures. It does not cover the supplementary tables, the figures, the sample-flow counts before the analysis sample, or the medians, because those were not retrieved or cannot be recomputed from the printed content. Online source drift was not assessed for this report.

The overall verdict is FINDING_CONFIRMED with a single sealed discrepancy: the female count in the continental European Results sentence does not agree with the Table 1 Gender cells, and the figure in the sentence equals the male cell total. The discrepancy does not involve the hazard ratios, the mortality estimates or the pooled outcomes, so it is classed as not affecting the headline result (tier 2, table arithmetic).

Across the 39 sealed checks, 38 reproduce and one discrepancy is sealed. The nine pooled hazard-ratio rows, the supplementary material and the figures remain outside the sealed set for the reasons given above. The verdict is provisional for the pooled rows and not a judgement about the study's conclusions.
