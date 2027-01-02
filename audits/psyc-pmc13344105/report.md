# Audit Report: Views on the distribution of consciousness influence ethical judgements toward brain organoids as biological computers: an exploratory study.

- Work ID: `psyc-pmc13344105`
- Track: `psych-behavior`
- DOI: `10.1093/nc/niag023`
- PMCID: `PMC13344105`
- Journal: Neuroscience of consciousness

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC13344105 (`pmc_pmc13344105`, SHA-256 `9007e29f369463d17644941ab5b141ccf2aa2d80c071221afc6da79513e7c6ef`). The paper reports an exploratory online survey. It prints 350 initial respondents, 190 analysed after exclusions, three respondent clusters with printed sizes of 38, 60 and 87, and Tables 1 to 3 with chi-square statistics, degrees of freedom and P values. Figures 4 and 5 print the same kind of statistics in their captions.

Supplementary Document 1 (attrition procedure), Supplementary Tables 1 and 2 and Supplementary Figures 1 and 2 were not downloaded, so no supplementary value is used in any check. Figure statistics were taken from the printed captions; no figure image was read. Values are labelled printed when they appear in the article, derived when they were recomputed from printed values, and read from figure when they would come from an image (none were used).

## Audited Claims & Verbatim Quotes

The audited claims are: (1) the three cluster sizes, the percentages printed with them and the share of algorithms that chose three clusters (Results, consensus clustering paragraph, and the Figure 2C caption); (2) the participant flow from 350 initial respondents to 190 analysed (Methods, Ethics and data collection); (3) every chi-square statistic with its degrees of freedom and printed P value in Tables 1 to 3 and Figures 4 and 5.

Quoted passages used by the sealed checks:

- Figure 2C caption: "Respondents were assigned to each cluster (Cluster 1, n = 38; Cluster 2, n = 60, Cluster 3, n = 87)".
- Results: "Cluster 2 respondents (n = 60, 32.4%)" and "cluster 3 (n = 87, 47%)".
- Results: "The highest proportion of algorithms (45%) converged on grouping survey respondents into three clusters". Figure 2C caption: "Majority of cluster optimization algorithms (14/32) converged on three clusters".
- Methods: "A total of N = 190 survey responses, or 54.3% of respondents completing more than 20% of the survey, were used for subsequent analysis."
- Methods: "Our procedure yielded 350 initial respondents who completed at least 20% of the survey", followed by the five exclusion groups (17, 52, 6, 65 and 15).
- Figure 4F caption: "P = .0296, df = 2, chi-square = 7.03".
- Figure 5E caption: "P = .984, df = 2, chi-square = 0.319".
- Table 1: the row "Trust in Science" with chi-square 1.175 and P 0.278.

## Deterministic Forensic Verification

Eight checks are sealed in the proof. Seven record a discrepancy and one records a reproduced value.

1. Cluster sizes (supplement_conservation). The printed sizes 38, 60 and 87 total 185 (derived). The analysed sample is printed as 190, and the text states that respondents were assigned to each cluster. No missing-assignment count is printed. Shortfall: 5 (derived). Tier 2. Headline impact unclear.
2. Participant flow (supplement_conservation). Printed: 350 initial, 190 analysed, and exclusion groups of 17, 52, 6, 65 and 15. The exclusion groups total 155 (derived). 350 minus 190 is 160 (derived). If some respondents met two exclusion reasons, fewer than 155 people would have been removed, so overlap would widen the gap. The parts sum to 345 against 350 (derived). Gap: 5. Tier 2. Headline impact does not affect headline, because the analysed N of 190 is used consistently across Tables 1 to 3.
3. Cluster 2 percentage (contingency). Printed: n = 60, 32.4%. On the printed N of 190, 60/190 = 31.58% (derived), which is 0.8 percentage points below the printed value and outside the half-unit of 0.05 at one decimal. No integer count out of 190 rounds to 32.4% (61/190 = 32.11%, 62/190 = 32.63%, derived). Tier 2. Headline impact does not affect headline.
4. Cluster 3 percentage (contingency). Printed: n = 87, 47%. On the printed N of 190, 87/190 = 45.79% (derived), which rounds to 46%. On 185 the value is 47.03% (derived). Tier 2. Headline impact does not affect headline.
5. Share of algorithms (contingency). The Results text says 45% of the 32 cluster optimization algorithms chose three clusters. The Figure 2C caption prints 14/32, which is 43.75% (derived) and rounds to 44%. Tier 2. Headline impact does not affect headline.
6. Figure 4F chi-square (nhst, chi2, df 2). Printed: 7.03 and P = .0296. The statistic gives P = .02975 (derived); over the statistic's rounding range the P lies between .02967 and .02982 (derived). The printed P needs a statistic of about 7.04 (derived). Tier 3. Both values are below .05, so the decision does not change.
7. Figure 5E chi-square (nhst, chi2, df 2). Printed: 0.319 and P = .984. The statistic gives P = .8526 (derived). The printed P corresponds to a statistic of about 0.0323 (derived); 0.0319 gives P = .9842 (derived). The printed statistic may contain a dropped digit; this is an observation, not a correction. Tier 2. Both values are non-significant, so the decision does not change.
8. Table 1 Trust in Science (nhst, chi2, df 1). Printed: 1.175 and P = .278. Derived P = .2784, which rounds to .278. Reproduced.

Recomputation of every printed chi-square P value: 66 rows were run (Tables 1 to 3: 53 rows; Figures 4 and 5: 13 rows). 63 rows reproduce within the rounding of the printed statistic and degrees of freedom. Three rows do not: Figure 4C, Figure 4F and Figure 5E. Figures 4F and 5E are sealed. Figure 4C is not sealed, because its printed P is written in scientific notation (8.78 × 10 to the power of −5) and the gate cannot bind that token. The derived P for chi-square 18.6 with 2 degrees of freedom is 9.14 × 10 to the power of −5 (derived), and the range over the statistic's rounding is 8.92 to 9.37 × 10 to the power of −5 (derived). The printed P lies below that range.

Rows near the rounding boundary that still reproduce: Table 2, spirit, application (P printed .607; derived range .6067 to .6136); Table 3, benefits, cluster (P printed .226; derived range .2248 to .2259); Table 2, perceptive, attribute (P printed .136; derived range .1364 to .1370). Each is inside its range and is not a finding.

Unsealed rows and reasons:

- Cluster 1 percentage 20%. With the derived denominator 185, 38/185 = 20.54%, which rounds to 21% (derived). On the printed N of 190 it is 20.0% (derived). The derived denominator cannot be bound, because it needs a three-term sum. Listed as unsealed; the cluster-size check above covers the same 185 versus 190 question.
- Spearman correlations in Figure 1B. Printed P values for ρ = 0.16 (P = .041), ρ = 0.17 (P = .050), ρ = 0.20 (P = .001) and ρ = −0.18 (P = .006) differ from the t approximation with n = 190 (derived: .027, .019, .006 and .013). The paper does not state how those P values were computed or which n each pair used, so the values are not deterministic. Unsealed.
- Wilcoxon signed-rank statistics (V = 1 528, P = .0643; V = 1 182, P = 2.69 × 10 to the power of −12; V = 6 775, P = 1.06 × 10 to the power of −6). The number of paired observations is not printed, and the exact or approximate method is not stated. Unsealed.
- Tukey-adjusted pairwise z values and P values in the cluster comparisons. The paper states Tukey adjustment, and the nhst kernel tests only unadjusted P values. Unsealed.
- 79.3% support for biocomputer research. No base is printed. On 190 no integer count gives 79.3% at one decimal (derived). Smaller bases do (69/87 = 79.31%, derived; 23/29 = 79.31%, derived), and the scale includes a "No opinion" option. The base is therefore not determined. Unsealed.
- 92.4% of removed respondents progressed through less than 5% of the survey. The base is not printed. Neither 155 nor 160 gives 92.4% (derived). Unsealed.
- Assignment accuracy of 98.9%, 95.0% and 84.1% (Figure 2C caption). No counts or base are printed. Not testable.
- PC1 28.5% and PC2 24%, summing to 52.5%, against the printed figure of 53%. The half-unit rule at zero decimals makes 52.5 round to 53. Not a finding.
- 190 out of 350 is 54.29% (derived), printed as 54.3%. Reproduces; not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The cluster-size finding and the two cluster-percentage findings share one question: whether the clusters cover 190 or 185 respondents. On 190, the counts 38, 60 and 87 give 20.0%, 31.6% and 45.8% (derived), so 20% reproduces and 32.4% and 47% do not. On 185 the counts give 20.5%, 32.4% and 47.0% (derived), so 32.4% and 47% reproduce and 20% does not. Neither denominator reproduces all three printed percentages.

For the chi-square rows, the sensitivity question is how far the statistic would have to move. For Figure 4F, the printed P of .0296 needs a statistic of about 7.04 (derived), so the printed 7.03 is short by about 0.01. For Figure 5E, the printed P of .984 needs a statistic of about 0.0323 (derived). Both changes leave the decisions at the .05 threshold unchanged. No reported significance decision changes under any value in the rounding ranges recomputed here.

The recomputation uses the printed statistics and degrees of freedom only. No model was refitted, so the effect of the cluster-size discrepancy on the ordinal regression estimates cannot be assessed from the printed values.

## Falsification Checks & Alternative Explanations

Cluster sizes and percentages. Alternative 1: the five respondents are unassigned, so the 190 analysed respondents would be the wrong base for the cluster tables. The text does not say this, and Table 1 uses 190 for the same respondents, so the alternative is not a genuine non-finding. Alternative 2: the cluster tables use 185 for a reason stated elsewhere. Only Figure 2C's sizes and the percentages 32.4% and 47% point that way; the 20% does not. No stated rule resolves this, so the discrepancy is sealed.

Participant flow. Alternative 1: the bounce hits described in the Ethics paragraph (completed less than 20% of the survey) explain the gap. The text defines the 350 as respondents who completed at least 20%, so bounce hits are outside the 350 and cannot account for a shortfall within it. Alternative 2: the supplementary attrition document contains a sixth exclusion group. That document was not retrieved, so this cannot be tested. The main text states the exclusion groups as a complete list introduced by "were removed from the dataset"; the gap is therefore sealed, with the supplement noted as unchecked.

Figure 4F and Figure 5E. Alternative 1: a different degrees-of-freedom value. Figure 5E with one degree of freedom gives P = .5722 (derived), which does not match either. Figure 4F with one degree of freedom gives P = .0080 (derived), which does not match either. Alternative 2: the statistic is a likelihood-ratio rather than Wald chi-square. The paper does not state which, so the check still applies to the printed df of 2. Alternative 3: a multiple-comparison correction. The Tukey adjustment described in the Methods applies to pairwise contrasts, not to these omnibus tests, so it does not explain them.

Figure 4C. The printed P is in scientific notation and cannot be bound by the gate. It is reported here and not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed main-text counts, the printed statistics in Tables 1 to 3 and Figures 4 and 5, and the cluster percentages. The verdict does not cover the supplementary materials, which were not downloaded. It does not cover any analysis that needs the individual-level survey data, such as a refitted ordinal regression, a recomputed Spearman correlation matrix, or a recomputed Wilcoxon test. It is limited to internal consistency of the printed values. None of the sealed findings concerns the direction of any reported comparison, and none changes a significance decision at the .05 threshold.

The sealed findings are: a five-respondent shortfall in the cluster sizes against the analysed sample, a five-respondent shortfall in the participant flow, two cluster percentages that do not reproduce on the printed N, a share of algorithms that does not match its printed count, and two chi-square P values that do not match their printed statistics. Their headline impact is recorded as unclear for the cluster-size finding and as not affecting the headline for the others.
