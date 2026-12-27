# Audit Report: ClinVar and HGMD genomic variant classification accuracy has improved over time, as measured by implied disease burden.

- Work ID: `nutr-pmc10347827`
- Track: `nutrition-epi`
- DOI: `10.1186/s13073-023-01199-y`
- PMCID: `PMC10347827`
- Journal: Genome medicine

## Target Work & Canonical Source Anchors

The target is a 2023 Genome Medicine article comparing the false-positive rates of ClinVar and HGMD pathogenic variant sets. It uses the 1000 Genomes Project (1KGP) phase 3 samples as a screen: individuals who carry two pathogenic genotypes for a screened inborn error of metabolism are counted as indicated affected, and the counts are compared with the expected incidence. The canonical source is the PMC JATS XML for PMC10347827 (SHA-256 343dd8e2e6c9bd85d4f0b5498eef06c0f1487efe0feb5265521a4a1db060d0ce, retrieved 2026-12-26). The main text, Methods, Results, Discussion, Table 1 and Table 2 were audited from that file. Additional files 1 to 9 and the Dryad data record were not downloaded. The ClinVar archives and the HGMD subscription data were not retrieved, so every archive-derived count is taken from the paper as printed.

## Audited Claims & Verbatim Quotes

Claim A (Results, ancestry): "While 26.4% of individuals in 1KGP are of African ancestry (Fig. 1 B), 25 out of 37 (67.6%) of indicated affected individuals had African ancestry."

Claim B (Results, HGMD evidence): "Additionally, 14 out of 19 studies (74%) did not show any direct evidence for the functional effect of the variant."

Claim C (Results, recategorization): "Out of 16,857 ClinVar variants, 3772 (22%) were recategorized between April 2014 and December 2020," and "we found 1655 (34%) were recategorized by the end of 2020."

Claim D (Results, HGMD recategorization): "Out of 4777 variants classified as DM or DM? in 2014 or 2016, just 40 (0.8%) were recategorized," and "the remaining 33 were towards reduced evidence for pathogenicity (0.7% of all DM or DM? variants)."

Further claims checked: the odds ratios 5.8 (2.8 to 12.8), 6.7 (4.5 to 10.2) and 4.2 (3.0 to 5.9) for African ancestry; the ancestry p-values; the 70% fall in indicated individuals for Select HGMD (37 to 11); the 97% fall in the Full ClinVar rate (7.3 to 0.22 per 1000); the population incidence of 1 in 3200; the gnomAD v2.1 exome total of 106,814; and the gene and reclassification counts in Tables 1 and 2.

## Deterministic Forensic Verification

Kernel rows run: 7. Kernel rows sealed: 7. All seven passed, so the overall verdict is REPRODUCED_CLEAN.

| Check | Printed | Computed from printed counts | Result |
| --- | --- | --- | --- |
| C01, 1KGP African share | 26.4% | 661 / 2504 = 26.40% | pass |
| C02, indicated affected, African share, 2014 | 67.6% | 25 / 37 = 67.57% | pass |
| C03, HGMD studies without direct evidence | 74% | 14 / 19 = 73.68% | pass |
| C04, ClinVar variants recategorized | 22% | 3772 / 16857 = 22.38% | pass |
| C05, ClinVar P/LP recategorized | 34% | 1655 / 4917 = 33.66% | pass |
| C06, HGMD DM or DM? recategorized | 0.8% | 40 / 4777 = 0.84% | pass |
| C07, HGMD moved to reduced evidence | 0.7% | 33 / 4777 = 0.69% | pass |

Hand checks that were run and are not sealed, with the reason for each:

1. Odds ratios for African ancestry (5.8, 6.7 and 4.2). These reproduce with exact conditional intervals only when the whole 1KGP sample is the background (661 of 2504). With the indicated individuals removed from the background the values become 5.99, 7.59 and 4.68. The paper does not state the 2x2 layout, so the odds ratios are untested rather than sealed.
2. The p-values for the ancestry skew (p below 10^-6 and below 10^-15). Fisher two-sided values under the full-background layout are 2.5E-07, 1E-23 and 2E-17, consistent with the printed bounds. The same layout dependence applies.
3. The 70% fall in Select HGMD indicated individuals. (37 minus 11) divided by 37 is 70.3%, consistent. The count of 26 is derived, not printed.
4. The 97% fall in the Full ClinVar rate. Recomputed from the printed rates, 96.9% to 97.1% under rounding of both rates. Consistent.
5. The Bonferroni threshold. 0.05 divided by 222 is 2.25 x 10^-4. The printed value is 2.2 x 10^-4. The second significant digit is low by rounding, since two figures give 2.3 x 10^-4. No kernel mode tests a derived threshold, so this is reported and not sealed.
6. The 8% of all P/LP variants. Derived from the printed 22% of 1655. Consistent if the reduced-confidence count is 369 to 372 of 4917. The count is not printed.
7. The roughly 60% growth in cataloged variants, and the 81% and 26% falls in the Select and Full HGMD rates. The variant totals behind these rates are not printed, so they are inconclusive.
8. Table counts. Table 1 gene counts (3, 2, 2, 1, 1, 1, 1) sum to 11, and 8 + 1 + 1 of the 11 variants are reclassified. Table 2 gene counts sum to 19, and 16 + 3 = 19. These are count-only sums and are not substantive.
9. The incidence statement. 2504 divided by 3200 is 0.78, below one expected case, consistent with the text.

Totals: 7 kernel rows run and sealed, all passing. Hand checks: 9 items, listed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed 26.4% is compatible with 660, 661 or 662 African individuals out of 2504, so the percentage alone does not fix the count. The Methods print 661, which gives 26.40%, and that count is used. The printed 67.6% fixes the count at 25 of 37, because no other integer out of 37 rounds to 67.6%. For the 22% recategorization share, the printed value is compatible with counts from 3625 to 3792 out of 16857, so the percentage is checked against the printed 3772 and not used to infer it.

The alternative-background sensitivity for the odds ratios is reported above. The printed 5.8 and 6.7 match the full-background layout, and the background-minus-indicated layout gives 5.99 and 7.59. The difference is about 3 percent for the first and about 13 percent for the second, so the printed values depend on the layout.

## Falsification Checks & Alternative Explanations

For each sealed row the Methods define the denominator used in the text. The 1KGP composition (2504 individuals) is stated in the Methods. The indicated-affected counts are the Results counts. The 16,857 ClinVar variants are restricted to 80 genes by the Methods, and the 4777 DM or DM? variants are the set in the 2014 or 2016 archives listed in the Methods. No row relies on a footnote that the paper does not print.

The alternative for C01 is that the Results percentage refers to a different sample. The Methods state that 661 of the 2504 individuals are African, which reproduces the printed 26.4% at the printed precision, so the alternative is not supported by the paper's own counts.

The alternative for the odds ratios is an unstated background, discussed above. It was considered, and it changes the printed values, so the odds ratios are not sealed.

Missing data: the paper gives no missing-data count for the ancestry or recategorization denominators, and none of the sealed rows requires one. The ClinVar and HGMD archive versions are described in the Methods, so the archived totals are taken as printed.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of the printed percentages and counts in the Results and Methods, and the gene and reclassification counts in Tables 1 and 2. It does not cover the Additional files, the Dryad data record, the HGMD subscription data, the ClinVar archives, the variant-month rates behind the ancestry comparisons (their denominators are not printed), or any value read off a figure image, because none was used. The verdict does not assess the variant classification guidelines, the choice of 1KGP as a screen, or the biological interpretation of the reclassifications.
