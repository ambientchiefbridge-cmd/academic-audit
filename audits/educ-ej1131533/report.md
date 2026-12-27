# Audit Report: Teachers' Views on Cyberloafing and Impression Management Tactics

- Work ID: `educ-ej1131533`
- Track: `education-policy`
- Journal: Journal of Education and Practice (2017, Vol. 8, No. 3)

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1131533` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1131533.pdf` (SHA-256: `25f6aa9f1680f274e0efd9e06f3f6dcb766e07550d63af1666e4bf717e30cb1f`)

The cached PDF's first pages match the work's title ("Teachers' Views on Cyberloafing and Impression Management Tactics") and its author list. The study is a relational screening survey of 316 secondary school teachers in one Turkish district. It uses the Impression Management Tactics Scale (22 items, five subscales) and a 14-item Cyberloafing Scale (major items 1 to 8, minor items 9 to 14). The Methods section states that non-parametric tests were used: Mann-Whitney U and Kruskal-Wallis H for group comparisons, and Spearman's rho for relationships. The survey data and any supplementary material were not retrieved.

Tables were read from the PDF text layer, not from page images, because no page renderer is available for this check. Column alignment was checked against row sums, rank-sum identities and the printed U values.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 4 correlations and their significance stars, the Table 3 Kruskal-Wallis statistics and p values, the Table 2 rank sums and U values, and the sample counts and percentages in Table 2, Table 3 and the abstract.

The Table 4 footnote reads "** p<.05". The Results text lists the correlations it calls "significant relationships", including exemplification with minor cyberloafing (r = .071). The Results text states that seniority does not create a significant difference for minor cyberloafing, citing "chi-square(2) = 9,6, p>.05". The sample description reads "40.5 % of them had 1-10 years experience, 50 % of them had 11-20 years experience and 9.5 % had 21 and more years experience" and "44.6 % were males".

## Deterministic Forensic Verification

Twenty-two checks were run and sealed: eleven discrepancies and eleven reproductions.

Table 4 correlations (18 cells, N = 316, df = 314, t approximation for Spearman's rho). The paper does not state whether tests are one- or two-tailed, so each cell was computed both ways. Five starred cells fail under both choices and are sealed as discrepancies: cyberloafing with exemplification r = .091 (two-tailed p = 0.106, one-tailed 0.053); major cyberloafing with exemplification r = .082 (0.146, 0.073); major cyberloafing with intimidation r = .050 (0.376, 0.188); major cyberloafing with supplication r = .062 (0.272, 0.136); and minor cyberloafing with exemplification r = .071 (0.208, 0.104). Eight starred cells reproduce under both choices and are sealed as passes: cyberloafing with total (r = .135, p = 0.0163), self-promotion (r = .119, p = 0.0345) and ingratiation (r = .159, p = 0.0046); major cyberloafing with self-promotion (r = .118, p = 0.036) and ingratiation (r = .131, p = 0.0198); minor cyberloafing with total (r = .141, p = 0.0121), ingratiation (r = .146, p = 0.0093) and intimidation (r = .135, p = 0.0163).

Five further starred cells fail only under the two-tailed choice and hold under the one-tailed choice. They are listed, not sealed, because the paper does not state the tails: cyberloafing with intimidation r = .105 (two-tailed 0.062, one-tailed 0.031); cyberloafing with supplication r = .095 (0.092, 0.046); major cyberloafing with total r = .100 (0.076, 0.038); minor cyberloafing with self-promotion r = .100 (0.076, 0.038); and minor cyberloafing with supplication r = .098 (0.082, 0.041).

Table 3 Kruskal-Wallis tests (seven rows, df = 2, upper tail). Six rows fail. Total: chi-square(2) = 6.0 gives p = 0.0498 (range 0.0486 to 0.0510 over the printed rounding), not the printed 0.50. Minor cyberloafing: chi-square(2) = 9.6 gives p = 0.0082 (range 0.0080 to 0.0084), not the printed 0.08, so the printed decision (not significant) reverses. Self-promotion: 2.5 gives 0.2865, not 0.27. Ingratiation: 13 gives 0.0015, not 0.01. Exemplification: 3.2 gives 0.2019, not 0.19. Intimidation: 0.7 gives 0.7047, not 0.68. In the last four rows the decision is unchanged. Supplication (3.5, printed 0.17, recomputed 0.1738) reproduces. The two remaining rows of Table 3, major cyberloafing (17) and cyberloafing total (16), give p below 0.001 and agree with their printed 0.00.

The printed mean ranks give an independent check on the statistics and the column alignment. The untied Kruskal-Wallis formula on N = 128, 158 and 30 gives H = 5.99 for the total row and H = 9.60 for minor cyberloafing, against printed 6.0 and 9.6. The mismatch in those two rows is therefore in the printed p values, not in the statistics. The printed 0.50 and 0.08 would each match with one more zero after the decimal point (0.050 and 0.008).

Sample composition (two contingency checks, both pass). The seniority counts 128, 158 and 30 from Table 3 sum to 316 and reproduce the abstract's 40.5, 50 and 9.5 percent. The male count 141 from Table 2 reproduces the printed 44.6 percent of 316.

Rows listed and not sealed. The Table 2 rank sums do not all satisfy the identities implied by the printed U values. For the self-promotion row, the male rank sum printed as 22569 is inconsistent with its mean rank of 160.14, which implies 22580, and with the total of 50086 for N = 316 (the two printed rank sums total 50075). The supplication row prints female N = 141 and male N = 175, the reverse of every other row; its rank sum of 25176 and U of 9776 fit N = 175 for females. The Table 2 heading reads "Sum of Squares", but the column holds rank sums. No kernel mode tests rank-sum identities, so these are listed, not sealed. Mann-Whitney p values were estimated by hand with the normal approximation. The cyberloafing total row prints U = 10018 with p = 0.04, while the approximation gives z = -2.87 and p = 0.004, and a tie correction could only make that p smaller. Both values are below .05. No kernel check can test a U statistic, so this row is listed, not sealed. The other eight printed Mann-Whitney p values agree with the approximation or, for exemplification (0.007 against a printed 0.00), could do so after a tie correction. The seniority U values in the Results text (7513, 7380, 1209, 1382, 1336 and 1402) are not printed in any table and could not be checked. The Table 1 totals (1.43 and 2.69) are consistent with the item-weighted means of their subscales at printed precision.

Summary of rows: 18 correlations and 7 Kruskal-Wallis rows were checked, with 2 contingency checks on sample composition, giving 22 sealed checks. Of the 18 correlation cells, 5 were sealed as discrepancies, 8 were sealed as passes, and 5 are listed unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each correlation, the printed double star is read as p < .05 with N = 316 (df = 314). The t approximation for each r gives the two-tailed and one-tailed p values above. The five sealed failures exceed .05 under both choices, so they do not depend on the tails.

For the Kruskal-Wallis rows, the printed statistics were rounded to one decimal, and the ranges quoted above come from that rounding. For the total row, a statistic printed as 6.0 gives p between 0.0486 and 0.0510, which straddles .05, but the printed 0.50 lies outside that range for any statistic in the rounding interval. For minor cyberloafing, the statistic 9.6 gives p between 0.0080 and 0.0084 across its rounding interval, so the printed decision cannot be reconciled with the printed statistic at any rounding.

A plausible counterfactual for the correlations is that the stars were placed on the wrong cells. Under two-tailed testing, the cells with r above about .110 are significant at N = 316. Of those eight, the Results text lists seven, and it also lists exemplification with minor cyberloafing, which is not significant.

## Falsification Checks & Alternative Explanations

The Spearman checks assume that the printed correlations are Spearman's rho on the printed N of 316, as the Methods section states. The paper gives no tie correction and no exact p value to compare. An exact permutation test at this N is not expected to differ materially from the t approximation. The five sealed correlation failures stay above .05 under both tail choices, so a different tail convention cannot clear them.

The Results text partly corrects the table. It names eight significant correlations and says the remaining ones are not statistically significant. Four of the five sealed cells (.091, .082, .050 and .062) are among those remaining ones, so for them the stars in Table 4 conflict with the text as well as with the recomputation, and the double stars may have been applied to every cell by default. The fifth cell, exemplification with minor cyberloafing (.071), is named as significant in both the Results and the Discussion, so the text does not clear it. The text also treats minor cyberloafing with intimidation (.135) as not significant, although its star reproduces.

The five cells listed as unsealed depend on the unstated tail choice. Their printed stars are consistent with a one-tailed test and inconsistent with a two-tailed test, and the paper does not say which was used. They are not sealed because the result depends on something the paper does not state.

The Kruskal-Wallis checks assume that the printed statistic is the chi-square approximation with df = 2 for three seniority groups, as the Methods section states. No tie correction or other adjustment is stated, so the printed statistic is used as given. No alternative df is available. The Table 2 rank-sum discrepancies could arise from a transcription error, from a different N in the supplication row, or from a subset computation. The paper does not say which, and the sealed checks do not depend on Table 2.

## Limitations & Scope of Verdict

The verdict covers the printed statistics and tables in the cached PDF, read from its text layer. The raw survey data and any supplementary material were not retrieved, so no Mann-Whitney or Kruskal-Wallis statistic was recomputed from data. Table layouts were read from the text layer, which lacks table rules, so column alignment was checked by arithmetic and a misalignment in the source could still change a reading.

The verdict does not assess the instrument, the sampling, or the interpretation of the means. The sealed discrepancies are recorded with headline impact "unclear" at the top level, and the exemplification and minor cyberloafing correlation is marked unclear because the Results text states it as significant. A reviewer should compare these values with the published PDF before any headline conclusion is drawn.
