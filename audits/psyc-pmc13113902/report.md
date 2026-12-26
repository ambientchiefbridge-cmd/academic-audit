# Audit Report: Bilingualism in Context: A Bayesian Psychometric Network Analysis of Language and Culture Among U.S. Heritage Spanish-English Speakers of Latin American Descent.

- Work ID: `psyc-pmc13113902`
- Track: `psych-behavior`
- DOI: `10.3390/bs16040522`
- PMCID: `PMC13113902`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc13113902` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13113902&retmode=xml` (SHA-256: `ba23eb6bf631d1ea001e371868b745bfdd7a6a3d3bf11ae41e46a4202ea238e4`)

The audited article reports a Bayesian psychometric network analysis of language practices, bicultural identity and cognitive measures in U.S.-born heritage Spanish-English bilingual adults of Latin American descent. The partial correlation network has 17 nodes and 136 possible edges. The Methods describe a screening pool of 446 participants, from which 32 were removed for the Spanish language criterion (414 remained), 4 more for language-background criteria (410 remained), and 6 for interactional exposure criteria, leaving 404 analysed participants. Of 169 participants who completed the task on Pavlovia, 155 (91.7%) completed the tasks.

The canonical source is the JATS XML of the article (`pmc_pmc13113902`). The printed tables used are Table 1 (sociodemographics, n = 404), Table 2 (weighted adjacency matrix, 17 by 17 lower triangle), Table 3 (top ten models by posterior probability with Bayes factors) and Table 4 (strength, bridge strength and predictability). Supplementary material was not retrieved. The figures were not read as images, so the median probability network in Figure 1 and the ridgeline plots were not examined.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 counts and percentages for four demographic blocks and the multi-select Race block; the Pavlovia completion statement; the statement that 9.3% (n = 37) reported multiple ethnic identities; the strength and bridge strength values named in the Results (11 values) and the sample size in the abstract; the participant exclusion flow in the Methods; and the smallest-edge statement in Section 3.2.1, which gives the BSWQ_US-RAPM edge as -0.144.

The Results give the multiple-identity figure as "Overall, 9.3% ( n = 37 ) of participants reported multiple ethnic identities; for these responses, each component identity was included in the corresponding group count." The Table 1 note reads "Note: n = 404." The Methods state that "The final sample consisted of n = 404 participants." The Section 3.2.1 sentence reads "the smallest edge with a Bayes factor greater than 10 was -0.144 (BSWQ_US-RAPM)". Table 2 prints -0.09 in the RAPM_score row and BSWQ_US column.

## Deterministic Forensic Verification

Twenty-three checks were run. Five were contingency checks on Table 1 (Gender, Ethnicity, Generational status, Family income and Race). Each block's counts were tested against the printed percentages of 404, and the Race block was tested as a multi-select block: its nine categories sum to 505, so only its percentages were tested. The Gender block sums to 404 (207 + 178 + 18 + 1), the Ethnicity block to 404 (378 + 12 + 5 + 4 + 2 + 1 + 1 + 1), the Generational status block to 404 (327 + 48 + 20 + 7 + 2), and the Family income block to 404 (18 + 29 + 33 + 51 + 43 + 54 + 29 + 32 + 22 + 25 + 47 + 21). Every printed percentage reproduces when each count is divided by 404 and rounded to one decimal.

The Pavlovia completion statement was checked as 155 of 169, giving 91.72%, which reproduces as 91.7%. Eleven centrality checks compared Results values with Table 4: five strength values (Flanker, Mix, BSWQ_L2S, RAPM, AoCspa) and six bridge strength values (Biis_Harmony, BSWQ_US, Flanker, Stroop, RAPM, Mix). All eleven pass the matched-claim tolerance, which is the sum of the half-units of the two printed values. The Flanker strength check is near the threshold: Results 2.08 and Table 4 2.07 differ by 0.01, which equals the combined tolerance.

Two checks are discrepancies. First, 37 of 404 is 9.16%, which rounds to 9.2%, not the printed 9.3%. The printed figure would correspond to a denominator of 398 (37/398 = 9.30%), and the paper does not report that denominator. Table 1 sums to 404 in the Ethnicity block, which includes a Missing row of 1. This is sealed as a contingency margin finding. Second, the Results value -0.144 for the BSWQ_US-RAPM edge differs from the printed Table 2 value of -0.09 by 0.054. The tolerance for the two printed values is 0.0055, so the gap is about ten times the tolerance. This is sealed as a matched claim mismatch.

The abstract's sample of 404 matches the Table 1 note. Three participant flows were checked and each partitions exactly: 446 = 32 + 414; 414 = 3 + 1 + 410; and 410 = 6 + 404.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the single discrepancy with the most direct check: the Section 3.2.1 edge value against Table 2. If the text value were the printed Table 2 value, it would read -0.09, which lies outside the Results statement by 0.054. A reading of the text value as a different posterior summary, such as the median probability network drawn in Figure 1, could in principle reconcile the two, but the paper does not state which summary Table 2 prints, and the figure was not examined.

For the multiple-identity figure, the printed 9.3% would reproduce with a denominator of 398 (37/398 = 9.30%) and the same count of 37. No count within one unit of 37 reproduces 9.3% from 404 (36/404 = 8.91%, 38/404 = 9.41%). The printed value therefore cannot be explained by a rounding change alone.

Several values were not sealed because they could not be recomputed from the printed tables. The Results give an average R2 predictability of 30.4%. The mean of the 17 printed Table 4 predictability values is 0.3047, and rounding bounds on the mean are 0.2997 to 0.3097, which contains 30.4%. The Results give a mean absolute edge weight of 0.057. The mean absolute printed weight over all 136 pairs is 0.0600, with rounding bounds of 0.0550 to 0.0650, which also contains 0.057, but the averaging set is not stated. The Table 4 strength values also cannot be recomputed from Table 2: absolute row sums of Table 2 range from 0.64 (CDLi) to 1.26 (BSWQ_CS and Biis_Harmony), while Table 4 strengths range from 0.21 to 2.07, and Table 4 is described as a model average.

## Falsification Checks & Alternative Explanations

For the Section 3.2.1 edge mismatch, the alternative explanations checked were: a different posterior summary (the median probability network versus the posterior mean matrix printed in Table 2); a transcription error in the text; and a labelling error in Table 2, whose title reads "Diagonal weights matrix" while its footnote refers to partial correlations. None of these can be confirmed from the printed material. The Table 2 caption and footnote disagree, and the paper does not state which estimate the table prints, so the discrepancy is reported as found rather than attributed to a cause. The other two edges printed in the same Results sentence do agree with Table 2 at its two decimals (0.056 against 0.06, and -0.441 against -0.44), which supports reading the sentence and the table as the same estimate and makes a different posterior summary less likely.

One further pair was compared by hand and is not a finding. The Discussion prints a partial correlation of -0.17 between Biis_Harmony and BSWQ_US, and Table 2 prints -0.18. The gap of 0.01 equals the combined rounding tolerance of the two values, so it passes the matched rule.

For the multiple-identity figure, the alternative explanations checked were a different denominator (398 would reproduce the printed value, but no such number appears in the paper), a count difference (no count within one unit of 37 reproduces 9.3%), and a multi-select effect (the Race block is multi-select and sums to 505, but the Ethnicity block sums to 404, so multi-select responses do not change this denominator).

The Table 1 Race block was checked for partition. Its categories sum to 505 against 404 respondents, which is expected for a multi-select item, so the excess is not a finding. The Table 4 label "Usesspa" differs from the Table 2 label "Usespa"; this is a labelling inconsistency and was not tested numerically.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Results, Methods and abstract text in the cached JATS XML, and the 23 checks listed in the proof. It does not cover supplementary material, the figures, or any source version other than the cached copy. Table 2 prints no standard errors, intervals or p values for the partial correlations, so the edge values could be checked only against the text. The 9.3% and -0.144 discrepancies are reported as printed, with the alternatives above; the paper's own explanation was not available. Online source drift was not assessed for this report. Neutral bounds: the two discrepancies rest only on the printed values and the stated denominators, and they do not bear on the headline network conclusions, which the Results present as descriptive.
