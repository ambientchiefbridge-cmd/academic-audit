# Audit Report: Multi-omics of the gut microbial ecosystem in inflammatory bowel diseases.

- Work ID: `nutr-pmc6650278`
- Track: `nutrition-epi`
- DOI: `10.1038/s41586-019-1237-9`
- PMCID: `PMC6650278`
- Journal: Nature

## Target Work & Canonical Source Anchors

The target is a multi-omics cohort study published in Nature on 2019-05-29 (received 2018-02-06, accepted 2019-04-16). The audit anchor is the cached JATS XML, `pmc_pmc6650278` (`jats_xml`, SHA-256 `0f08037e3ad0a7b7d20c4fdaff3e78318b66e51ec4f8146717b240b2234da139`). The abstract states that 132 subjects were followed for one year, with 2,965 stool, biopsy and blood specimens. The paper is long and mostly figure-driven. The cached XML holds 13 figure legends and one table reference, Extended Data Table 1. Only that table's caption is present in the XML, so its cell values were not available to the audit. Precheck found no retraction and no NHST or GRIM leads, and it listed 16 supplementary files, none of which were retrieved.

## Audited Claims & Verbatim Quotes

Two sets of printed statements were tested.

1. Microbiome shift counts. The Results state: "First, considering only metagenomic taxonomic profiles, we found 166 such shifts, with 39 in individuals without IBD (of 382 total possible), 44 in individuals with UC (of 381), and 83 in individuals with CD" (`.//sec[@id='Sec3']`). The Methods define a shift as "consecutive time points from the same person if the Bray-Curtis dissimilarity between their profiles was more likely to have come from a comparison between samples from different people rather than from the same person."

2. Dysbiosis proportions. The Results state: "In total, 272 dysbiotic samples were taken during 78 full periods of dysbiosis and 9 censored periods," and in the same passage "or 17.1% of all samples" (`.//sec[@id='Sec2']`). The Fig. 1 legend gives the denominator as "metagenomic species-level Bray-Curtis dissimilarities ( n = 1,595 samples from 130 subjects)" (`.//sec[@id='Sec72']`). The robustness paragraph states: "Furthermore, 43 out of 426 (10.1%) of non-IBD samples were classified as dysbiotic using the HMP1-II samples as reference" (`.//sec[@id='Sec7']`). The Methods define the threshold: "thresholded the dysbiosis score at the 90th percentile of this score for non-IBD samples. This therefore identifies samples with a feature configuration that has a less than 10% probability of occurring in a participant without IBD" (`.//sec[@id='Sec7']`).

## Deterministic Forensic Verification

Checks run: 2. Checks sealed: 2. Printed numbers tested: 10. Check `chk-1` is a `claim_consistency` flow check. It tests whether the three disease-group shift counts (39, 44 and 83) form an exhaustive partition of the printed total, 166. The unit is consecutive-time-point pairs, because the Methods define a shift as an event between two consecutive time points, and the denominators printed alongside the counts (382, 381, 650) are pair universes. Check `chk-2` is a `contingency` percentage check with two items: 272 of 1,595 at one decimal, and 43 of 426 at one decimal. Both checks returned REPRODUCED_CLEAN with no anomalies, and each numeric parameter is bound to a printed token.

Computed values: 39 + 44 + 83 = 166 (exact match). 272 / 1,595 × 100 = 17.0533 (printed 17.1). 43 / 426 × 100 = 10.0939 (printed 10.1).

Rows near a rounding edge. The 17.1 item sits 0.0033 above the 17.05 edge, so it reproduces with very little margin. The 10.1 item sits 0.0439 above the 10.05 edge. Both pass. The 1,595 denominator for the 17.1 item comes from the Fig. 1 legend. The text says "17.1% of all samples," and the audit reads "all samples" as that 1,595 count. This reading is an inference from matching numbers and is not printed in those words.

Items not counted. These are recorded here and left out of the checks.

- The 272 total is not tested as a partition into CD (178), UC (51) and non-IBD (43). The 43 non-IBD samples come from the HMP1-II reference robustness analysis, and the paper does not say that this is the main-analysis classification. The sum 178 + 51 + 43 = 272 matches exactly, and this is noted as an observation only.
- The CD (178, 24.3%) and UC (51, 11.6%) percentages cannot be reproduced because their denominators are not printed. Computed from the printed percentages, the implied CD denominators are 732 to 734 and the implied UC denominators are 438 to 441. The paper does not state either range, so the rows were not tested.
- The sentence "28 and 23 shifts marked entries and exits in IBD ... accounting for 40% of shifts in IBD" was computed by the audit as 51 / (44 + 83) = 51 / 127 = 40.16%, which rounds to 40 and is consistent with the printed value. It was not sealed because its denominator is a derived sum of two printed counts and is not itself printed.
- The total-possible denominators 382, 381 and 650 sum to 1,413 (computed). No total is printed, so this sum was not tested.
- Test statistics and P values (Wald, F-test, Wilcoxon, Fisher's combined probability, FDR-adjusted P values, PERMANOVA R-squared) were not recomputed. The text does not print the degrees of freedom, group sizes or cell counts a recomputation would need.

Sibling rows. The three shift denominators (382, 381 and 650) were not tested, because they do not partition any printed total. No subgroup-mean conservation check was run, because the paper prints no raw subgroup means.

Discrepancies seen but not counted. None of the tested printed values disagreed with its recomputed value. The untested items listed above are the only open rows.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Source classes. The shift counts and dysbiosis counts are printed in the Results text. The denominators 1,595 and 426 are printed in the Fig. 1 legend and the robustness paragraph. The percentages 17.1 and 10.1 are printed. The ratios, rounding windows, margins and alternative denominators are computed by the audit. No value in the checks was read from a figure image.

Sensitivity of the percentage item. A printed percentage at one decimal has a window of plus or minus 0.05 points around its value. For 272 / 1,595 the exact value is 17.0533. The audit computed that 9 integer denominators reproduce the printed 17.1 for a count of 272, namely 1,587 through 1,595. Denominators 1,596 and above fall outside, giving 17.0426 at 1,596. For 43 / 426 the exact value is 10.0939. The audit computed that the printed 10.1 is reproduced by denominators 424 through 427, which include the printed 426. A denominator of 428 gives 10.0467, outside the window. A count of 44 over 426 gives 10.3286, also outside. Both items therefore depend on the printed denominators and would be flagged under small changes to them.

Sensitivity of the flow item. Each shift count is an integer. Changing any single disease-group count by one would break the exhaustive sum against the printed total of 166. The flow check therefore tests the printed partition directly, with no tolerance.

Counterfactual values. No printed value is contradicted. The printed 17.1 and 10.1 percentages are each reproduced by the printed count and denominator, and by no other integer denominator outside the ranges stated above.

## Falsification Checks & Alternative Explanations

Methods support. The shift definition in the Methods, as quoted above, supports reading 166 as a total of disjoint shifts across the three groups, which the flow check requires.

Benign alternatives for chk-2. The 17.1 item would differ if "all samples" meant a denominator other than 1,595. The paper prints 1,595 as the metagenomic species sample count used for dysbiosis classification in Fig. 1, which is the most direct reading. The 10.1 item would differ if the HMP1-II reference set had a different non-IBD count, but the paper prints 426 and 43 in the same sentence. Neither item needed an alternative denominator to reproduce.

Alternative explanation for chk-1. Shifts are defined between consecutive time points. Counts per group could in principle include or exclude pairs with missing data. The paper prints the total possible pairs per group (382, 381 and 650), which fixes the pair universe, but the text does not state how pairs with missing data were handled. The flow check tests the printed partition only.

Model assumptions. The dysbiosis threshold is the 90th percentile of non-IBD scores, so about 10 percent of non-IBD samples are expected to be flagged. The printed 10.1 percent is consistent with that definition. This property of the definition does not change the arithmetic of either item.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers two checks on ten printed numbers: the four-value shift partition and the two dysbiosis percentage items. It does not assess the multi-omics analyses, the statistical models, the linkage analyses, the figures, or the 36 supplementary tables. The Extended Data Table 1 cell values were unavailable in the cached XML, and the supplementary files were not retrieved. The 17.1 item depends on reading "all samples" as the 1,595 metagenomic samples. The 10.1 item rests on the robustness sentence alone. The flow check is classed as substantive because it is a count-sum reconciliation of printed counts, and the orchestrator should review that judgment.
