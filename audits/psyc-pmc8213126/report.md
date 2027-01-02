# Audit Report: Evaluation of an integrated intervention to reduce psychological distress and intimate partner violence in refugees: Results from the Nguvu cluster randomized feasibility trial.

- Work ID: `psyc-pmc8213126`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0252982`
- PMCID: `PMC8213126`
- Journal: PLoS One (2021)

## Target Work & Canonical Source Anchors

- `pmc_pmc8213126` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8213126&retmode=xml` (SHA-256: `13eb0af907dbf73a81068abd5a094a4fc190743f31729e66407c2cc6f9102791`). This full-text JATS XML is the source of every quote and every printed number below.

The article reports a feasibility cluster randomized trial in Nyarugusu refugee camp. Women's groups were randomized to the Nguvu intervention (eight weekly sessions of integrated psychological and intimate partner violence content) or to usual care, and 311 women were enrolled. Table 1 gives baseline characteristics by cluster and by individual, and Table 4 and Table 5 give adjusted mean differences. The Results report acceptability, attrition and intervention completion. Supplementary File S1 is cited for the attrition and completion models and was not retrieved.

## Audited Claims & Verbatim Quotes

Table 1 header: "Full sample (n = 311) Clusters (k = 43) Individuals (n = 311)". The religion block of Table 1 reads: "Catholic 58(18.71) 18.11(16.00) 19.95(23.77) 28(18.30) 30(19.11) REF REF Methodist/Free/United 58(18.71) 28.09(22.12) 12.34(17.01) 39(25.49) 19(12.10) 0.45 0.21-0.96 Other Christian religion 162(52.26) 41.78(19.58) 60.25(21.57) 70(45.75) 92(58.60) 1.23 0.67-2.24 Muslim 15(4.84) 5.59(10.25) 4.75(8.28) 7(4.58) 8(5.10) 1.07 0.34-3.33 Other 17(5.48) 6.43(15.98) 2.71(4.76) 9(5.88) 8(5.10) 0.83 0.28-2.45".

The Results text states: "Almost all participants had children (96.7%; 4.8 children, on average)." Table 1 prints the same row as: "Has children (ref = none), cluster mean %(SD), individual n(%) 301(96.78) 98.39(4.20) 92.98(15.22) 150(98.04) 151(95.57)".

One claim was sealed: the text value of 96.7% against the printed 96.78 in Table 1. The religion categories were also compared with the sample sizes printed for the full sample and the Nguvu arm (311 and 158).

## Deterministic Forensic Verification

The matched-value mode of the claim-consistency kernel compared the text percentage with the Table 1 cell. The text value has one decimal place and the table value has two, so the tolerance is 0.055 points. The difference is 96.78 minus 96.70, which is 0.08 points. The check fails and is sealed as CLAIM_CONSISTENCY_MISMATCH with tier3_minor_rounding.

The religion categories were added up by hand. In the full sample the five categories sum to 310, against a printed total of 311. In the Nguvu individual column they sum to 157, against a printed total of 158. The usual-care column sums to 153 against 153. These one-person gaps are not sealed, because the table's own percentages show that one Nguvu participant has no religion answer, as explained below.

Hand checks that agree with the printed values were not sealed as kernel checks. Nine binary-row odds ratios in Table 1 were recomputed from the individual counts with the Woolf interval, and each printed odds ratio and interval agrees at two decimals. The midpoints of 44 printed interval rows in Tables 4 and 5 equal the printed estimates within rounding. Attrition percentages (36 of 311, 15 of 158 and 21 of 153) and completion percentages (92, 47 and 13 of 158) agree with the text. The text odds ratio of 10.8 with interval 3.7 to 32.1 has a geometric midpoint of 10.9, which is within the rounding of the printed limits.

The attrition difference is reported as p = 0.246. The test is not named. An uncorrected chi-square on 15 of 158 against 21 of 153 gives p = 0.244, the Yates-corrected version gives 0.323, and Fisher's exact test gives 0.289. The printed value matches none of these exactly, so the row is recorded as inconclusive and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the children row, no whole-number count out of 311 women gives 96.7%. The nearest counts give 96.46% (300) and 96.78% (301). A truncation of 96.78 to one decimal would print 96.7, which is the most direct explanation of the text value. Other percentages in the same paragraph are rounded, not truncated: 4.87 is printed as 4.9. The underlying count is not in question.

For the religion rows, the printed percentages use the sums rather than the stated sample sizes. The full-sample percentages use 310 as denominator: 58/310 = 18.71%, which is the printed 18.71%. With the stated 311 the same cell would be 18.65%. In the Nguvu column, 30/157 = 19.11%, which is the printed 19.11%. With the stated 158 it would be 18.99%. The printed percentages therefore imply a denominator of 310 in the full sample and 157 in the Nguvu column. The single missing woman is in the Nguvu arm and so also in the full sample.

The checks in this pass do not test the adjusted models in Tables 4 and 5, so they say nothing about the primary comparisons.

## Falsification Checks & Alternative Explanations

For the children row, the alternative explanations are rounding method and a different denominator. Truncation explains the value without changing the count. A different denominator is not printed anywhere in the paper. For 301 to round to 96.7, the denominator would need to lie between 311.11 and 311.43, and no whole number falls in that range, so it was not accepted as an explanation.

For the religion rows, a missing answer explains the gap. The printed percentages use 310 and 157 as denominators. Other Table 1 rows do the same: literacy uses 293, and the resettlement rows use 310, 309 and 308. Table 4 gives further support. The unadjusted model has 275 women and the model that adds education, religion and number of children has 274. The paper prints no footnote about these denominators, but the numbers agree with each other, so the gap is a missing-data denominator and not an arithmetic failure.

The precheck lead based on a Carlisle-Stouffer baseline test was considered. Several Table 1 rows have small baseline p values, and the correlation-adjusted combined test flags imbalance. The Results text and Table 2 acknowledge baseline imbalances, and the analysis adjusts for them. The lead was therefore recorded as explained and not sealed as a separate kernel check in this pass.

Five Table 3 percentages were also flagged by the precheck lead scan: 298 of 303 (98.35%) for controlling behaviours, 144 of 147 (97.96%) and 154 of 156 (98.72%) by arm, and 224 of 228 (98.25%) for IPV injury with its arm rows 116 of 118 (98.31%) and 108 of 110 (98.18%). Each percentage reproduces on its printed denominator, so the arithmetic is consistent. The denominators are smaller than the arm sizes and the full sample, and the text does not state the rule that selects these subsets. They are recorded as inconclusive rather than sealed, because no printed rule tests the subset.

Other text statements that could not be tested are listed in the inventory. These include the 21-versus-22 cluster allocation, which conflicts between the Results text (21 groups to Nguvu, 22 to usual care) and the Table 1 header (usual care k = 21 and Nguvu k = 22). A one-cluster difference is within the integer tolerance of the kernel, so it was not sealed. The Table 1 coefficients for continuous rows cannot be tested because no standard errors are printed.

## Limitations & Scope of Verdict

The verdict covers one sealed check against the full-text JATS XML retrieved for this work. It is not a verdict on the trial's design, its randomization procedure, its outcome measures or its conclusions. The supplementary files were not retrieved, so model-based p values and the attrition logistic models could not be recomputed. The abstract was not compared line by line, and figures were not read.

The kernel's integer tolerance accepts a one-unit difference in a count. Any one-unit discrepancy that the integer tolerance accepts is therefore not sealed, and this applies to the cluster-count conflict above. The sealed check is arithmetic on printed values and does not assess how the counts were collected. The finding is small and has no bearing on the headline outcome.
