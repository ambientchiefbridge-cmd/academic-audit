# Audit Report: Sex differences and hormonal effects on gut microbiota composition in mice.

- Work ID: `appl-pmc4988450`
- Track: `applied-econ` (scaffold track label; the paper is a mouse microbiome study)
- DOI: `10.1080/19490976.2016.1203502`
- PMCID: `PMC4988450`
- Journal: Gut microbes (2016)

## Target Work & Canonical Source Anchors

The paper reports 16S rRNA sequencing of cecal samples from 689 mice of 89 inbred strains (341 and 348 of the two sexes, per the Results), a sex-by-diet follow-up in three strains on chow and high-fat/high-sucrose diets, and a gonadectomy and hormone-replacement experiment in the same three strains. Statistical methods named in the text include PERMANOVA on Bray-Curtis and UniFrac distances, Procrustes analysis, LEfSe, MaAsLin, MANOVA and Benjamini-Hochberg adjustment.

Canonical source: `pmc_pmc4988450` (`jats_xml`), the PubMed Central full-text record for PMC4988450. The supplementary tables and figures (S1 to S5) were not retrieved, so none of their values are examined here. All values below are printed in the article text, the Table 1 body or the Figure 1 legend.

## Audited Claims & Verbatim Quotes

Primary location of the sample count, Results: "To test whether sex differences exist in microbiota composition we compared 341 female and 348 male mice from 89 matched strains (Table S1)."

The same count in the Methods: "Samples were obtained from the cecum of 689 mice from 89 strains, with an average of 6 mice per strain (341 males and 348 females) (Table S1)."

Figure 1 legend: "Columns represent the average relative abundance of microbial phyla within 89 matched strains of male (n = 348) and female (n = 341) mice arranged in the same order."

Sequencing totals in the Methods: "The total number of sequencing reads was 15,010,979 (an average of 19,571 reads per sample)."

Table 1 (20 strain-by-taxon rows, mean relative abundance with SEM for each sex, and Benjamini-Hochberg adjusted p values) is the only table in the article body. Its p values depend on per-row sample sizes and a test that the text does not print per row, so they are listed as untested below.

## Deterministic Forensic Verification

Two matched-value comparisons (claim_consistency, mode matched) were run, one on the male count and one on the female count. The Results and the Methods print both. The Results give 348 males; the Methods give 341 males. The two-sided tolerance for integer counts is 1 (0.5 per side). The gap is 7, so the check fails and is sealed as CLAIM_CONSISTENCY_MISMATCH. The Figure 1 legend (male n = 348, female n = 341) agrees with the Results. The female count (341 in the Results, 348 in the Methods) fails by the same gap and is sealed as a second check. The two checks are two halves of one label swap, not two separate errors.

Arithmetic on the printed totals, computed here: 341 + 348 = 689, which matches the total in every location. Dividing the 689 mice by the 89 strains gives 7.74 mice per strain, not the printed average of 6. Dividing the 15,010,979 reads by the 689 mice gives 21,787 reads per sample, not the printed 19,571; the printed average would correspond to 767 samples. No kernel mode divides one printed total by another printed count, so these two averages were not sealed. Both are listed in the inventory as untested.

Table 1: 20 rows were read. Each row gives a female mean, a male mean and the SEM for one of them, and an adjusted p value. The per-row sample sizes, the unadjusted test and the size of the BH family are not printed. The adjusted p values therefore cannot be recomputed, and the Holm and BH kernel needs the raw family of p values. All 20 rows are recorded as untested.

Gonadectomy values in the Results (for example Ruminococcaceae 9.7 % with SEM 1.2 against 5.7 % with SEM 0.09, FDR below 0.01) were read. The Methods give 4 mice per group. The Results pool three strains without stating the pooled number, and the test and FDR family for these values are not stated, so they cannot be recomputed.

Multivariate statistics (PERMANOVA, Procrustes M2 = 0.89, MANOVA) were read. The underlying distance matrices are not printed, so they cannot be recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed check has two printed values, 348 and 341, for the same quantity. If the Results and the figure legend are correct, the Methods sex labels are reversed. If the Methods are correct, the Results sentence and the figure legend both differ. Two of the three locations agree with each other, and the total of 689 is the same in all three. On the printed text alone, the reversed-label reading fits every location after one change, and the other reading requires two locations to be wrong. Neither reading changes any analysed value, because the taxon-level results are reported without the sex counts attached.

The two unsealed averages would change a different statement: the average sequencing depth and the average group size. With 689 mice across 89 strains, the printed mean of 6 mice per strain is not reachable from the counts, and the printed mean of 19,571 reads per sample does not match the printed total. A corrected total or mean would need a printed sample count that the paper does not give, so neither is reproduced here.

## Falsification Checks & Alternative Explanations

For the sealed male and female count checks, the main alternative is that the Methods list the two sexes in a different order from the sex labels. The sentence labels each count explicitly, so the order reading does not remove the conflict. A second alternative is that the Results sentence, rather than the Methods, is the error. The Figure 1 legend agrees with the Results, so this alternative would require two independent locations to be wrong. The alternative that a supplementary table gives different sexes is not tested, because Table S1 was not retrieved.

For the average of 6 mice per strain, an alternative is that the average refers to a median or to the 15 strains with six or more mice in both sexes. The text does not state either, so it is recorded as not sealed. For the average of 19,571 reads, an alternative is that the total excludes some samples. The Methods do not state a sample count for the reads, so this is also recorded as not sealed.

For Table 1, the adjusted p values may be correct under a family or test that the paper does not name. That possibility is the reason the rows are recorded as untested rather than as findings.

## Limitations & Scope of Verdict

The verdict covers one label discrepancy, sealed as two matched-count checks (male and female), and it is limited to the printed text, the Figure 1 legend and the article's Table 1 body. Supplementary Tables S1 to S5 and Figures S1 to S4 were not retrieved, so per-strain counts, per-row tests and bile-acid values were not examined. Table 1 p values and the gonadectomy summaries cannot be recomputed from the printed means and SEM. The two unsealed averages cannot be reproduced, because no kernel mode takes a ratio of two printed counts. The verdict concerns the reporting of counts and does not evaluate the biological conclusions of the paper.
