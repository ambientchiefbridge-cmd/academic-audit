# Audit Report: Standardized and reproducible measurement of decision-making in mice.

- Work ID: `ml-pmc8137147`
- Track: `ml-compbio`
- DOI: `10.7554/elife.63711`
- PMCID: `PMC8137147`
- Journal: eLife

## Target Work & Canonical Source Anchors

- `pmc_pmc8137147` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8137147&retmode=xml` (SHA-256: `eb9aea02700b5857210dbefcbaf31f924869431170b3599c0d219f66d029b22d`)

The target is a 2021 eLife research article (JATS metadata: received 2020-10-03, accepted 2021-04-08, published 2021-05-20). It describes a standardized training protocol for a perceptual decision-making task in mice, run across seven laboratories in three countries. The main text reports 206 mice that started training, 140 that reached basic-task proficiency, and 98 that reached full-task proficiency, together with roughly 5 million recorded choices. Most of the paper is protocol description, descriptive plots, and model-based summaries.

The canonical source for this audit is the cached JATS XML body. The figure images, the appendix tables beyond the protocol table, and the deposited behaviour dataset (linked in the JATS metadata to a public repository) were not opened, and no value was read from a figure image. The JATS body also contains an author-response passage that restates one count differently from the main text. That passage was read and is recorded in the falsification section.

## Audited Claims & Verbatim Quotes

Claim A (training counts, Results). The verbatim text reads: "Out of 206 mice that started training, 140 achieved proficiency in the basic task, and 98 in the full task". The 206 and 140 figures are used for the sealed denominator check chk-1.

Claim B (exclusion counts, Methods). The verbatim text reads: "Out of the 206 mice that we trained, 66 did not complete Level one for the following reasons: 16 mice died or were culled due to infection, illness or injury;". The same section continues with "17 mice could not be trained due to experimental impediments", "14 mice did not learn in 40 days", "12 mice reached at least the first level within 40 days", and "For the remaining seven mice, the reason was undocumented." These clauses are used for the sealed reason-breakdown check chk-2.

Claim C (test statistics, Results). The verbatim text reads: "previous choices more strongly influenced behavior in the full task, both after rewarded (t(125) = 10.736, p<10 -6 ) and unrewarded trials (t(125) = 4.817, p<10 -6 )." The JATS rendering flattens the exponent, so the stated bound is read as p < 10^-6 for both statistics. These two statistics were recalculated and recorded in the verification section but not sealed.

Claim D (session counts, Results). The verbatim text reads: "some sessions were ended earlier (5,316/10,903 sessions) and others ended later (5,587/10,903 sessions)." The two printed counts sum to the printed denominator. The text does not state that the two categories are exhaustive, so the reconciliation was not sealed.

## Deterministic Forensic Verification

Rows run: 7 (two count reconciliations, two reason-level and session-level sums, and two t statistics with a printed p bound, plus the author-response count). Rows sealed as substantive checks: 2. Both sealed checks passed.

1. chk-1, 206 = 140 + 66. The printed 140 is reproduced by subtracting the printed 66 from the printed 206. Sealed as supplement_conservation (denominator_conservation), main text n 206, subgroups 140 and 66, declared missing or excluded set to 0 because the text declares no further exclusion at this step. Passed.
2. chk-2, 66 = 16 + 17 + 14 + 12 + 7. The five printed reason counts sum to the printed 66. The final count of 7 is printed as the word "seven". Sealed as supplement_conservation with the reason clauses bound to three locators. Passed.
3. t(125) = 10.736, p < 10^-6. The recalculated two-sided p is 1.87 x 10^-19, which is consistent with the printed inequality. Not sealed: the exponent notation "10 -6" cannot be bound to a numeric source cell by the check tooling, so this row is recorded only.
4. t(125) = 4.817, p < 10^-6. The recalculated two-sided p is 4.14 x 10^-6 and the one-sided p is 2.07 x 10^-6. Neither satisfies the printed bound. Not sealed for the same notation reason, and the significance decision at alpha 0.05 is unchanged. The discrepancy is recorded in the falsification section.
5. 5,316 + 5,587 = 10,903. The printed counts sum to the printed denominator. Not sealed, because the text does not state that the two categories are exhaustive.
6. Author-response count, 210 mice. This conflicts with the main text's 206. Recorded, not sealed.
7. Figure-supplement legend, n = 150 mice. Recorded, not sealed; the legend population is not stated.

Values were classified as follows. Printed values: 206, 140, 98, 66, 16, 17, 14, 12, 7, 125, 10.736, 4.817, 10^-6, 10,903, 5,316, and 5,587. Derived values: the two-sided and one-sided p values, the t threshold, the alternative-df p values, and all sums and differences. No value was read from a figure image.

Sensitivity thresholds. For a two-sided test at 125 degrees of freedom, a t statistic of at least 5.147 would be needed to reach p = 10^-6. The printed t of 4.817 would need to be about 0.33 larger to meet the printed bound. Rounding the printed t to three decimals (4.8165 to 4.8175) moves the recalculated p only between 4.13 and 4.15 x 10^-6, so rounding does not explain the difference. The count checks use integers printed directly, so their rounding bound is zero.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the count reconciliations that were sealed and the two t-statistic bounds that were recorded only. The first statistic satisfies its printed bound with a wide margin. The second does not satisfy its bound under any degrees of freedom tested, and the normal limit gives a two-sided p of 1.46 x 10^-6 for t = 4.817, which is still above 10^-6.

What value would have reproduced the printed bound? At 125 degrees of freedom, a two-sided t of at least 5.147 would reproduce p < 10^-6. Under a one-sided test the required t is lower, but the printed 4.817 still gives a one-sided p of 2.07 x 10^-6, so the bound is not reproduced under either tailedness.

The count reconciliations have no rounding sensitivity. The subtraction 206 - 66 = 140 and the sum 16 + 17 + 14 + 12 + 7 = 66 hold exactly with integer inputs printed in the text. A different denominator would change any subgroup proportion but would not change the arithmetic of these partitions.

## Falsification Checks & Alternative Explanations

Alternative tailedness and degrees of freedom for the second t statistic. Two-sided p values for t = 4.817 at df 50, 100, 124, 125, and 126 are 1.39 x 10^-5, 5.19 x 10^-6, 4.17 x 10^-6, 4.14 x 10^-6, and 4.11 x 10^-6. None reaches 10^-6. As degrees of freedom increase the two-sided p approaches 1.46 x 10^-6, so no degrees of freedom reproduce the printed bound. The paper states no multiplicity correction; a correction would only increase the p value, so it cannot reproduce the bound either. The significance decision at alpha 0.05 is the same under the printed and recalculated values.

Degrees of freedom for the ANOVA. The paper reports a one-way ANOVA as F(6) = 1.345, p = 0.2455, without the denominator degrees of freedom. For denominator df between 90 and 92 the p value lies between 0.2454 and 0.2457, which brackets the printed value. No integer df reproduces 0.2455 exactly at four decimals. This test was not sealed because the second df is not printed. Kruskal-Wallis and Wilcoxon p values were not recomputable without the per-mouse data.

Author-response count. The JATS body contains a passage beginning "Out of 210 mice, at least 66 subjects did not learn the basic task, and another 42 mice did not learn the full task version." The main text prints 206 mice that started training, not 210. The passage's own numbers do not reconcile with the main-text figure of 140: 210 - 66 = 144, while 140 - 98 = 42 matches only the 42 figure. The main-text count is used for chk-1 and chk-2. This single-count discrepancy is contradicted by the main text and is recorded, not sealed.

Figure-supplement count. The legend of one figure supplement reads "plotted over all labs (n = 150 mice)". The Results state that 140 mice reached basic proficiency and 206 started training. The population of the legend is not stated, so the 150 figure could not be derived from the text. Recorded, not sealed.

Retraction and correction notices. The precheck external registry block lists a Crossref "updated-by" relation with type correction and DOI 10.7554/elife.84310. That notice was not opened in this audit, and precheck did not raise a prior-scrutiny notice, so no prior_scrutiny entry was written. A reviewer should check that notice directly.

Table 1 of the paper (appendix table 1) is a standardization protocol table with protocol values and no statistics. It was read and not checked, because it contains no recomputable quantity.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict in this bundle means only that two substantive count checks passed: the 206 to 140 and 66 denominator reconciliation and the 66 to reason-count reconciliation. It does not reproduce the behavioural analyses, the model fits, the cross-laboratory comparisons, or the classifier results, because those depend on per-mouse data that were not downloaded and cannot be recomputed from the paper text. The deposited dataset, the appendix tables beyond the protocol table, and the figure images were not opened.

The two t statistics and their printed p bounds were recalculated but not sealed. The second statistic (t(125) = 4.817, p < 10^-6) does not satisfy its printed bound. The significance decision at alpha 0.05 does not change under the recalculated value. The author-response count (210 mice) and the figure-legend count (150 mice) conflict with the main text and are recorded without being sealed.

No statement is made here about the intent of any author. The findings describe only the printed numbers in the JATS body and the deterministic arithmetic performed on them.
