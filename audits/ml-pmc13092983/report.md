# Audit Report: Brain entropy as a biomarker of major depression in adolescents and young adults: insights from multimodal resting-state functional magentic resonance imaging.

- Work ID: `ml-pmc13092983`
- Track: `ml-compbio`
- DOI: `10.1093/psyrad/kkag009`
- PMCID: `PMC13092983`
- Journal: Psychoradiology

## Target Work & Canonical Source Anchors

- `pmc_pmc13092983` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13092983&retmode=xml` (SHA-256: `5cc3689b413e3edcb974477eddaa4c70e4536b7bee6d5541c93237f597d5c0ef`)

The study is a cross-sectional neuroimaging classification study. It enrolled 204 people aged 12 to 24 years: 119 first-episode, drug-naive participants with major depressive disorder (MDD) and 85 healthy controls (HC). Resting-state fMRI was processed into four regional features (brain entropy, BEN; amplitude of low-frequency fluctuations, ALFF; regional homogeneity, ReHo; and functional connectivity density, FCD) across 90 AAL regions. A linear-kernel support vector machine with recursive feature elimination classified MDD against HC, and partial Spearman correlations linked selected regions to clinical scales within the MDD group. The paper prints four tables and no supplementary file was found in the cached source. The audit used the cached JATS full text and the authors' printed values.

## Audited Claims & Verbatim Quotes

The central claim is that adding BEN improves classification. The sealed comparison is quoted from the Discussion as "reached only AUC = 0.761." The same combination, FCD + ReHo + ALFF without BEN, is printed in Table 2 with an AUC of 0.833. The Results paragraph on the top three models gives the same combination as an AUC of about 0.83, which agrees with Table 2. The Discussion describes 0.761 as the best BEN-independent result. Table 2 gives a higher value for that combination, and 0.761 appears in Table 2 only as the F1-score of the same combination.

The headline AUC of 0.877 for BEN + FCD + ALFF and its permutation P below 0.001 match Table 2 row 1. The Results values of about 0.88 and 0.84 also match.

## Deterministic Forensic Verification

Claim-consistency checks compare two printed values that describe the same quantity under matching context. One comparison was sealed: the Discussion AUC of 0.761 against the Table 2 AUC of 0.833 for the same combination, with a printed precision of three decimals. The two values differ by 0.072, far outside the rounding tolerance of 0.001, so the sealed result is a mismatch. The check is recorded as CLAIM_CONSISTENCY_MISMATCH with tier 2 (table arithmetic). It does not affect the headline: the abstract cites the AUC of 0.877 and the direction of the BEN comparison, and both hold in Table 2.

The other printed statistics agree with their inputs. All 12 Welch p values in Table 1 were recomputed from the printed means, SDs and group sizes of 119 and 85. All 12 of 12 lie within the rounding range of the printed value; seven printed values are shown as below 0.001 and are consistent with that bound. The sex comparison gives a Yates-corrected chi-square p of 0.243 and an uncorrected Cramer's V of 0.092, matching the printed 0.243 and 0.092.

For Table 4, all 8 partial Spearman p values were recomputed as two-sided t tests with 114 degrees of freedom (119 participants less two and three covariates). All 8 of 8 lie within the rounding range of the printed value. With 117 degrees of freedom (no covariate adjustment), every recomputed p value would be smaller than the printed one, so the covariate adjustment is what the printed values reflect.

The permutation P value for the top model is consistent with 1000 permutations. The smallest attainable two-sided P is 0.000999 (derived), which rounds to 0.001.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 2 gives an AUC of 0.833 for the FCD + ReHo + ALFF combination. The gain from adding BEN at the best model is then 0.877 minus 0.833, or 0.044. The two values the Discussion sets side by side imply a gain of 0.877 minus 0.761, or 0.116. The Discussion does not print either difference; both are derived here. The table-based gain is about 38% of the gain the Discussion values imply. The direction of the conclusion holds: the best model with BEN still outperforms the best model without it, and each of the 7 combinations in Table 2 has a higher AUC when BEN is added. The size of the advantage is what the Discussion overstates.

The F1 explanation is the most plausible source. Table 2 row 3 gives F1 = 0.761 for this combination. No AUC value in Table 2 equals 0.761, and the Discussion's own ranking of the top models is consistent with the AUC column. Had the F1 value been used, the sentence would describe a different metric than the one the comparison uses elsewhere in the paper.

## Falsification Checks & Alternative Explanations

Alternative readings were checked. The value 0.761 is not the AUC of any other combination in Table 2. The Results and Table 2 agree on 0.833, and the Discussion is the only place that gives 0.761 as an AUC. A rounding explanation is excluded because the difference, 72 times the printed precision, is far too large to be produced by rounding. A different model or cross-validation scheme is excluded because the same combination and the same scheme are reported in both places.

The published correction (PMC13554457) was read. It corrects only the spelling of a word in the title, so it does not explain or repair the mismatch.

The AUC values are mean values across repeated folds, so the F1 column cannot be rederived from the averaged precision and recall. That limits the Table 2 F1 check, and it is not sealed.

The Carlisle-style baseline lead was reviewed and not sealed. Table 1 compares MDD with healthy controls, which is a case-control design. Group differences are expected by design, and a baseline balance test assumes randomized allocation.

Two wording claims were not sealed. The Discussion says AUC values 'generally ranged from 0.75 to 0.88.' Of the 15 AUC values in Table 2, 7 fall in that interval and the rest are lower, including 0.434 for FCD alone. The FDR statement in Table 4 cannot be recomputed because the family size is not stated.

## Limitations & Scope of Verdict

The verdict covers the text and printed tables of the cached JATS full text. The classification pipeline was not re-executed, so the AUC and permutation values were checked for internal consistency, not for reproduction. The supplementary material was not found, and any statement that depends on it was not tested. The sealed item is a tier-2 table-text mismatch in a single Discussion sentence; the headline direction of the result is supported by the printed table values, while the size of the gain implied by the Discussion is not.
