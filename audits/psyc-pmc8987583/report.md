# Audit Report: Online Mindfulness Intervention for Inflammatory Bowel Disease: Adherence and Efficacy.

- Work ID: `psyc-pmc8987583`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2021.709899`
- PMCID: `PMC8987583`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8987583` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8987583&retmode=xml` (SHA-256: `c68dec60d23190fb3f167a69c2b8f0433b7a730f18a15e21254bc053df422800`)

This bundle covers a study of an online, self-guided or supported mindfulness programme for adults with Crohn's disease or ulcerative colitis. The cached full text reports 119 cases logged, 11 excluded, 108 participants with at least one baseline measure, 33 participants who completed the protocol, and group sizes of 60 (self-guided) and 59 (supported). Table 1 gives disease and age characteristics for n = 108. Tables 2, 4 and 5 give paired before-and-after statistics for n = 33, and Table 3 gives baseline correlations for n = 108. The supplementary files were not listed in the cached source, and the figure images were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 percentages and counts, the paired t and P values in Tables 2, 4 and 5, the correlations and significance stars in Table 3, and the adherence numbers in the Abstract and Results. The Table 1 IBD classification block prints "Severe ulcerative colitis 29 13.0" under the caption "Disease characteristics of sample (n = 108)". The age block prints "Under 18 years old 24 22.2" through "55+ years old 3 2.8". The Methods state that "One hundred and eight individuals completed at least one baseline measure," and that "11 were excluded from analysis." The Results state that "Of the 60 participants randomly assigned to the self-guided group, 7 completed the protocol," and that "In the supported group, 26 of the 59 participants completed the entire study."

## Deterministic Forensic Verification

Each Table 1 block was tested with the contingency kernel against the caption total of 108. The IBD classification block has six rows, and five of them reproduce. The Severe ulcerative colitis row does not: its count of 29 gives 26.9% of 108, and the printed 13.0% does not match that count. The six IBD counts sum to 123 against the printed total of 108, and the printed percentages sum to 100.0. The age block has six rows, and all six counts and percentages reproduce on 108, with counts summing to 108. Rows run: 12 in Table 1. Rows sealed as failing: 1. Rows sealed as passing: 6 (one check).

The paired statistics in Tables 2, 4 and 5 were recomputed from the printed t values with 32 degrees of freedom (n = 33 minus one, the definition for a paired test). Rows run: 16 (two rows of Table 2, eight of Table 4 and six of Table 5). Twelve agree with the printed P value at three decimals. The RTQ row, printed in both Table 2 and Table 4 with t = 6.91 and P = 0.002, does not: the recomputed two-tailed P is 0.00000008. Both rows are sealed. The result holds for every df of 6 or more, so it does not rest on the exact sample size. The remaining two rows miss by about 0.001 or less: IBDQ (t = -1.868, printed 0.072, recomputed 0.071) and Distractibility (t = -1.59, printed 0.120, recomputed 0.1205 to 0.1228). These two are not sealed because the df is not printed and a small change in it removes the miss: df 30 gives 0.072 for IBDQ, and df 33 or more allows 0.120 for Distractibility.

Two further points in Table 5 are not sealed. Seven of its twelve means cannot come from whole-number totals of 33 people, but all twelve fit 32, so one missing response would explain them. The Routine row prints t = -2.76 for a mean change of 0.22 with SDs of 2.39 and 1.62; the SD of the change must be at least 0.77, which limits a paired t to about 1.7 in size. No kernel mode tests a t value against paired means and SDs.

The Table 3 correlations were recomputed with df 106 from n = 108. All 15 coefficients were checked against the significance stars. The MASS versus PHQ-9 coefficient (r = -0.52) carries one asterisk, but its recomputed two-tailed P is below 0.000001, which the footnote would mark with two asterisks. The remaining 14 stars match the footnote thresholds. Rows run: 15. Rows sealed: 0.

Text claims checked against the tables: the Results sentence that "No significant change was found ... for the IBDQ or PHQ-9" conflicts with Table 4, where PHQ-9 reads t = 2.72, P = 0.010*. The Discussion describes a significant decrease in depression, which agrees with the table. The Results state seventy-one participants attempted the first meditation, while the Table 2 figure captions give n = 78 at Time 1, and the Results' own -27.8% change from 108 gives 78. The Results call the OBS and RTQ tests independent t-tests, although the same 33 people were measured twice. The adherence percentages reproduce from their counts (11.7, 44.1 and 30.6), but the group sizes 60 and 59 sum to 119, not to the analysed 108.

Text statements that conflict with a printed table: two, the PHQ-9 sentence against Table 4, and the seventy-one sentence against the n = 78 captions. Neither is sealed: the PHQ-9 sentence prints no number, and seventy-one is printed only as a word, which the comparison kernel cannot bind.

Primary result, not sealed. The completion difference is reported as chi-square 15.75, with P = 0.000 and r = 0.38. From the printed counts 7 of 60 and 26 of 59, the Pearson chi-square is 15.58 (Yates 14.01), and phi is 0.36 with 119 cases, not the printed 0.38. With 54 people in each group, which adds up to the analysed 108, the same completer counts give 15.75 and 0.38 exactly. The test and the percentages therefore appear to use different group sizes, which the paper does not state. No kernel takes a printed chi-square statistic, so the result is reported as inconclusive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Severe ulcerative colitis row, the printed count of 29 over the caption total of 108 gives 26.85%, which rounds to 26.9 at one decimal, not 13.0. The printed 13.0% would require a count of 14 (14/108 = 12.96%, which rounds to 13.0). With 14 in place of 29, the six IBD counts sum to 108, which matches the caption total, and the six printed percentages still sum to 100.0. No other denominator closes the gap: a count of 29 would need a denominator of about 223 to print 13.0%, and no subgroup of the 108 is described in the paper. The sealed check therefore treats the printed count as the discrepancy, and the count 14 as the value that reproduces both the percentage and the total.

Rounding bounds. For the IBD block, each printed percentage lies within half a unit at one decimal of its count over 108, except the severe UC row. For the paired P values, the rounding bounds of the printed t values give df 32 ranges of 0.0709 to 0.0710 for IBDQ (printed 0.072, just outside), 0.0094 to 0.0096 for Routine (printed 0.010, agrees), 0.1205 to 0.1228 for Distractibility (printed 0.120, just outside) and 0.0103 to 0.0106 for PHQ-9 (printed 0.010, agrees). The RTQ P is outside any rounding bound: P = 0.002 would need a t of about 3.4 with 32 degrees of freedom.

Effect sizes were recomputed from the printed means and standard deviations. The pooled standard deviation reproduces most printed d values, for example IBDQ 0.21, BAI 0.65 and PHQ-9 0.52. The Table 5 subscales do not reproduce under the same formula (Awareness: printed d 0.64, pooled-SD value about 0.69), and the paper does not state which formula it used, so the d values were not sealed.

## Falsification Checks & Alternative Explanations

For the severe UC check, the falsification fields record the table footnote review and the methods sentence that 11 cases were excluded from analysis. That sentence does not supply a denominator for the IBD block, and the block's percentages sum to 100.0 only with the 13.0 cell, which is evidence that the block is a full partition. A denominator other than 108 was tested and does not close the gap.

For the age block, the passing check, the methods sentence confirming 108 participants with at least one baseline measure was used as the falsification quote.

Alternative explanations for the RTQ P value were considered. An independent-samples test (named in the Results) would give df 64, and the recomputed P is still below 0.000001, so the test name does not explain the printed 0.002. A different df does not change the conclusion, and the paper describes no model adjustment for these tests.

The completion chi-square was checked under Pearson and Yates forms. Neither reproduces 15.75 on the group sizes used for the percentages, 60 and 59, which sum to 119 rather than 108. Equal groups of 54 do reproduce it under Pearson. The paper does not state whether the 11 excluded cases belong to either group, so the explanation cannot be settled from the text.

The Results' sentence about PHQ-9 may reflect a difference between the stated analysis and the table. The table is internally consistent, since its t and P agree, so the sentence, not the table, is the item in conflict.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because one Table 1 count and one P value, printed in Tables 2 and 4, fail deterministic checks. The first is a count and percentage error in a descriptive table, and the second leaves the RTQ change significant at the same level. Neither changes the reported comparisons, and the headline impact is recorded as does_not_affect_headline with tier2_table_arithmetic.

The verdict does not address the primary completion comparison, the mixed-ANOVA F tests or the PHQ-9 text sentence, because each needs either a printed degree of freedom, a printed statistic that no kernel binds, or a figure not retrieved. Figure images, including the attrition flow chart (Figure 1), were not retrieved, and values read only from figures are not used. No supplementary files were listed in the cached source. Registry records were not part of this bundle.
