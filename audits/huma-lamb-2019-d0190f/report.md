# Audit Report: The impact of online use of English on motivation to learn

- Work ID: `huma-lamb-2019-d0190f`
- Track: `humanities`
- DOI: `10.1080/09588221.2018.1545670`
- Journal: Computer Assisted Language Learning (2019)
- Source used: the author-deposited accepted version of the article (White Rose Research Online PDF, 35 pages). The publisher's typeset version was not retrieved.

## Target Work & Canonical Source Anchors

The article reports a mixed-methods study. Its quantitative phase is a six-point survey given to 308 students at a state university in Jakarta: 200 in compulsory English courses and 108 in voluntary evening classes (Methods, PDF page 13). The survey has a Part A on out-of-class English use (OILE, 27 activities) and a Part B on motivation (five scales). Four follow-up interviews form the qualitative phase.

The canonical source is the PDF text of the accepted version. Table values were read from the extracted PDF text, and each quote used in a check was verified against that text. The appendix page with the motivation items was also viewed as a rendered page. No figure values were read. The raw survey responses and the item-level data were not retrieved, so every check uses printed values only.

## Audited Claims & Verbatim Quotes

Three groups of printed statements were tested.

First, Table 3 gives 28 Pearson correlations among eight variables. The footnote states: "**. Correlation is significant at the 0.01 level (2-tailed)." Each printed coefficient was tested against its significance mark with n = 308, the sample size printed in the Methods: "a 56-item questionnaire was administered to 308 students". One starred coefficient, r = .146 between the ought-to L2 self and self-assessment of proficiency, does not reproduce its mark (see the Deterministic Forensic Verification section).

Second, the text reports r = .192 between average overall OILE and attitudes to classroom learning, "significant at p < 0.001". This was tested with n = 308 and passes.

Third, Table 4 gives cluster sizes (28, 70, 95, 115) and cluster means for OILE, attitudes and self-assessed proficiency. The Table 2 overall means are 4.75 for attitudes and 4.40 for self-assessed proficiency. The cluster-weighted means were recomputed against these totals and both pass. The Methods state the motivation section as "27 items, divided into five pre-ordained scales", and the scale sizes given in the text and in the appendix were tested against that total. Both tests fail.

## Deterministic Forensic Verification

Checks run: 33. Sealed: 33 (27 correlations and the text correlation passed; 1 correlation was flagged; 2 weighted-mean checks passed; 2 item-count checks were flagged).

Correlation significance (28 checks, Table 3). Each r was tested with the two-tailed p computed from n = 308 (df 306). Printed values: r, n, the footnote threshold 0.01 and the marks. Derived values: p. For starred cells the check tests p below 0.01; for unmarked cells it tests p at or above 0.01. Twenty-seven of the 28 coefficients reproduce their marks. The exception is r = .146 (ought-to self by self-assessed proficiency, marked **): the two-tailed p is 0.0103 at the printed r, and 0.0100 to 0.0106 across the rounding bounds of .1455 to .1465. Each of those values is above 0.01, so the printed double-star mark is not supported by the paper's stated test. The result is sealed as a FINDING_CONFIRMED check with the claimed kernel verdict DECISION_P_MISMATCH.

Text correlation (1 check). r = .192 with n = 308 gives a two-tailed p of 0.0007, which is below the printed p < 0.001. This passes.

Weighted-mean conservation (2 checks, Table 4 against Table 2). Attitudes: the cluster-weighted mean of 3.47, 4.04, 5.16 and 5.14 with sizes 28, 70, 95 and 115 is 4.7444 (bounds 4.7394 to 4.7494), against the printed 4.75 (bounds 4.745 to 4.755). The intervals overlap, so the gap is inside rounding. Self-assessed proficiency: the weighted mean of 4.39, 4.01, 4.18 and 4.83 is 4.4031 (bounds 4.3981 to 4.4081), against the printed 4.40. This passes. The cluster sizes sum to 308, which matches the printed sample size. The overall OILE mean is not printed, so no check was run on it. The missing-data flag is false: the paper states no missing data.

Item counts (2 checks, Methods and appendix). The Methods state 27 motivation items. The scale sizes given in the Methods text are 5 (criterion), 6 (ideal L2 self), 5 (ought-to L2 self), 6 (attitudes) and 3 (self-assessment), which sum to 25. The appendix lists 5, 6, 6, 6 and 3 items, which sum to 26; its numbering runs from C1 to C27 but has no item C20. No missing or excluded items are declared in either place, so both checks fail. Both failures are sealed as SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY.

Count sums that were checked but are not substantive: the two sample splits (200 + 108 = 308) and the cluster sizes (28 + 70 + 95 + 115 = 308) both reconcile. The 2-tailed footnote and the text were read together for every check, and the quoted passages are the ones listed in each check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The flagged correlation depends on n and on the tail convention. Printed values are r = .146 and n = 308 (printed). Derived values are the two-tailed p of 0.0103 at r = .146, with bounds 0.0100 to 0.0106 from the half-unit rounding of r. Under the alternatives the paper does not rule out, the mark is still not reproduced: a smaller n, for example from pairwise deletion, gives p = 0.0114 at n = 300 and larger values at smaller n. The mark would only be reproduced at n of 309 or more (r = .1465) or 313 or more (r = .1455), and the paper prints no n above 308. Under a one-tailed test the p would be 0.0051 and the mark would be reproduced; the footnote states 2-tailed, so that alternative is excluded by the paper's own convention. No multiplicity correction is named in the table or footnote, so no correction was applied.

For the item counts, the alternatives considered were the text total (25 from the stated scale sizes), the appendix total (26) and the stated total (27). Each differs from the others, and no declared exclusion closes the gap. A reading in which some items belong to two scales would change the sums only if the paper said so; it does not.

The weighted means are insensitive to the rounding of the cluster means: the largest possible shift is 0.005 in either direction, and both printed totals lie within that band.

## Falsification Checks & Alternative Explanations

For the flagged correlation, the candidate explanations are: a different n (not printed; smaller n makes the mark less supported), a one-tailed test (excluded by the footnote), a rounding error in r (bounds checked; no bound reaches p below 0.01 at n = 308), and a multiplicity correction (none named). None of these reproduces the printed mark. The paper does not say how the marks were assigned, so the result is reported as a mismatch between the printed mark and the stated test, not as a statement about how the authors computed it.

For the item counts, the explanations considered were declared exclusions (none declared), items counted in more than one scale (not stated), and the appendix numbering gap (C20 is absent from the rendered appendix page as well as from the extracted text, so it was left out of the printed list). None of these closes the gap between the stated total of 27 and the printed scale sizes.

Passed checks were tested against the same alternatives. The text correlation of r = .192 is significant at p < 0.001 with n = 308 (p = 0.0007). It would stop meeting that threshold at n of 290 or fewer (p = 0.0065 at n = 200), so the pass depends on the printed sample size. The weighted means pass under rounding. The check assumes the printed cluster sizes (28, 70, 95, 115) cover all 308 respondents, which they do; the paper states no missing-data rule.

Not sealed, with the reason:

1. "Just over 60% of the survey respondents" answered the final open item (Table 5, n = 176). 176 / 308 = 57.1%, which is not "just over 60%". The paper does not say whether n = 176 counts respondents or usable suggestions, so the two figures may have different bases. Reported as unsealed.
2. Composite correlation for overall OILE. The text's r = .192 cannot be recomputed from Table 3. Equal-weight standardized scales would give about .174, but the scale standard deviations are not printed and the composite correlation depends on them. Reported as unsealed, not deterministic.
3. ANOVA for cluster 4 on self-assessed proficiency ("p < 0.001"). No F statistic or degrees of freedom are printed. Reported as unsealed.
4. Mann-Whitney results for age ("mean difference = 0.20, p = 0.027, r = 0.13" and "mean difference = 0.57, p = 0.000, r = 0.24"). The group sizes and the U or Z statistics are not printed. With n = 308 the effect sizes are consistent (Z from p = 0.027 gives r = 0.126, which rounds to 0.13; p = 0.000 with r = 0.24 is consistent with Z of about 4.2), but no kernel mode converts p and n into a Mann-Whitney effect size. Reported as unsealed.
5. Table 2 significance marks for gender and course type. Group means and test statistics are not printed. Reported as unsealed.
6. Table 1 item means and SDs. No item-level n is printed, so no check is possible. Reported as unsealed.
7. Table 5 suggestion counts (26, 26, 22, 14, 13, 10). The total n = 176 is printed, but the counts are not a partition of it, so no sum check applies. Reported as unsealed.
8. Interview counts (one, five, 25 and 22 volunteers per cluster) and the Cluster 1 gender and course counts. No interview total is printed, so these cannot be reconciled. Reported as unsealed.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of three sealed checks: one significance mark in Table 3 that the printed n and stated test do not reproduce, and two item-count mismatches in the Methods and appendix. Each is a deterministic discrepancy under the paper's own printed values. The headline finding about online English use and attitudes to class learning is not affected: the flagged correlation is between two motivation variables, and the item-count mismatches do not enter any reported analysis.

The audit used only printed values from the accepted-version PDF. The raw responses, the item-level data and the publisher's typeset version were not retrieved, so the audit cannot establish which mark or item count the published version carries, and it cannot recompute the omitted tests (ANOVA, Mann-Whitney, the group comparisons in Table 2). The two item-count findings concern how the questionnaire is described. The numbering up to C27, with C28 as the open item, suggests that 27 items were administered and that one was left out of the appendix, but the paper does not say so. The flagged correlation misses the 0.01 level by a small margin and remains significant at 0.05.
