# Audit Report: A network-based integrated framework for predicting virus-prokaryote interactions.

- Work ID: `ml-pmc7324143`
- Track: `ml-compbio`
- DOI: `10.1093/nargab/lqaa044`
- PMCID: `PMC7324143`
- Journal: NAR genomics and bioinformatics

## Target Work & Canonical Source Anchors

- `pmc_pmc7324143` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7324143&retmode=xml` (SHA-256: `9a5246aee0924b32299afbcfdb6f34caa4e3a453780a822ef03cbcfa5666ffc6`). This is the full-text JATS XML used for every quote and every printed number below.

The article is a methods paper (2020) that describes a network-based Markov random field framework for predicting which prokaryotic host a virus infects. Its printed design has three parts. First, a positive set of 826 known virus-host pairs and the same number of random negative pairs was used to fit the model. Second, the trained model was tested on 1462 viruses against 62 493 candidate hosts, with accuracy reported by taxonomic level. Third, the model was applied to several external datasets: a set of 1811 marine environmental viral genomes, a set of metagenomic viral contigs from Paez-Espino et al. (125 842 putative contigs, of which 101 343 were not predicted in that study), and 558 marine viral contigs. Supplementary Files 1 to 13 are cited in the text and were not retrieved. Software hosted on a public code repository was not retrieved or executed.

## Audited Claims & Verbatim Quotes

Table 2 reports, for 5105 metagenomic viral contigs, the proportion of predictions that agree with the earlier study at five taxonomic ranks. The full printed block, with its three footnotes, is quoted as: "Overall a 82% 86% 90% 90% 96% Extensive predictions only b 75% 78% 82% 82% 93% Excluding extensive predictions c 86% 91% 95% 95% 97% a Calculated based on all 5105 metagenomic viral contigs. b Calculated based on 3203 metagenomic viral contigs whose predictions were previously inferred indirectly from group membership instead of direct evidence. c Calculated based on 1902 metagenomic viral contigs whose previous predictions were inferred directly by CRISPR spacer matches or tRNA matches."

The Results text on the same analysis states that the predictions matched "at an even higher rate (97% at the phylum level) for 62.7% of viruses whose hosts were previously inferred based on direct evidence of CRISPR spacer matches or tRNA matches to the hosts." The Paez-Espino reanalysis paragraph states: "The analysis predicted hosts for 9992 (7.7%) viral contigs." The same paragraph states: "Paez-Espino et al. (38) analyzed over 3000 geographically diverse metagenomic samples and identified 125 842 putative metagenomic viral contigs of median length 11 kb."

## Deterministic Forensic Verification

Each row of Table 2 was tested with the weighted-mean conservation mode of the table kernel. Every column was run, as the sibling variables of that table: Genus, Family, Order, Class and Phylum. The arm sizes (3203 and 1902) and total (5105) are those printed in the footnotes, which sum exactly to the footnote total. All five columns fail. The gap between the printed overall value and the weighted mean of the two printed arm values is 2.90 points (Genus), 3.16 (Family), 3.16 (Order), 3.16 (Class) and 1.51 (Phylum). The kernel tolerance for whole-number percentages is 1.00 point. Those five checks are sealed as FINDING_CONFIRMED.

The text percentage "9992 (7.7%)" was recomputed by hand from the printed count 9992 and the printed denominator 125 842. Dividing gives 7.94%, which rounds to 7.9%, not 7.7%. The contingency kernel could not bind the denominator, because the printed form "125 842" is space-separated and no two printed counts sum to it, so this row is not sealed. It is listed here as an unsealed discrepancy with both printed values.

Rows run in total: 11. Rows that fail and are sealed: 5 (the 5 Table 2 conservation checks). Rows that fail and are not sealed: 1 (the 9992 text percentage, unbindable denominator). Rows that pass and are not sealed: 5 of 5 (618/826 = 74.8%, printed 75%; 607/1462 = 41.5%, printed 42%; 172/233 = 73.8%, printed 74%; 156/203 = 76.8%, printed 77%; 27 680/101 343 = 27.3%, printed 27%). The five passing rows are recorded here and were not sealed as separate checks.

Table 1 prints regression coefficients and p values for the host-prediction features. It prints no standard errors, t values or confidence intervals, so no coefficient p value can be recomputed. Those rows were not sealed; regression_consistency without a standard error or t value tests only containment and is not substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 2 rows, the printed overall values are reproduced exactly when the two arm sizes are exchanged. With 1902 contigs at the extensive-only percentage and 3203 contigs at the excluding-extensive percentage, the weighted means are 81.90% (Genus, printed 82), 86.16% (Family, printed 86), 90.16% (Order, printed 90), 90.16% (Class, printed 90) and 95.51% (Phylum, printed 96). Each of these rounds to the printed value. Under the footnote assignment the printed arm sizes are 3203 for extensive-only and 1902 for excluding-extensive, and the five overall values do not reproduce. The text's statement that 62.7% of viruses had direct evidence is 3203/5105 = 62.74% (derived). Under footnote c, direct evidence covers 1902 contigs, which is 37.26% (derived). The footnote assignment and the text therefore disagree on which group is the larger one, and the printed overall values follow the text's assignment.

The Table 2 checks were therefore not cleared as a benign alternative. Exchanging labels is not one of the non-findings listed for this audit, and the printed footnotes state the opposite assignment. They are sealed as printed. The counterfactual shows what the overall row would require: with the printed arm percentages held fixed, the Genus overall value of 82 needs about 3249 contigs in the excluding-extensive arm (derived), not 1902.

For the 9992 percentage, the counterfactual denominator needed to print 7.7% lies between 128 929 and 130 614 (derived at the half-unit bounds of 7.65% and 7.75%). The printed paper contains no count that places the denominator in that range. Adding the 2536 isolated contigs from the same paragraph gives 128 378 and 7.78% (derived), which still fails.

## Falsification Checks & Alternative Explanations

The Table 2 checks were tested against the benign explanations the paper leaves open. Missing data: the paper states no missing-data rule for Table 2, and the three footnotes define a complete partition of the 5105 contigs (3203 plus 1902). A subgroup denominator explained by a footnote is a genuine non-finding, but here the footnotes explain the denominators and the sum is exact, so the footnotes do not account for the gap. Rounding: the gap exceeds twice the half-unit tolerance in every column. Exchanged labels: as described above, the overall row matches the exchange in all five columns, so the discrepancy is between the footnote assignment and the printed overall row. The paper does not say which assignment is correct. Each check records the printed assignment.

The text sentence that places 62.7% under direct evidence was compared with the footnotes. It is a text-to-footnote labelling difference and does not by itself test a printed number against a kernel. It is listed here and was not sealed as a separate check.

The accessibility note in the reanalysis section ("note not all of the contigs from Paez-Espino et al. are accessible at IMG/VR") is attached to the 101 343 remaining contigs. It does not qualify the count of 9992 predicted contigs out of 125 842, so it is not offered as a benign explanation for the 7.7% check.

Several text statements could not be tested. The abstract gives improvements of 16 to 27% and 6 to 10% over earlier methods, while the Discussion gives 16% and 6%; the earlier-method accuracies behind these differences are printed only in figures, so no check applies. The claim of 2.7-fold more predictions rests on 27 680 and 9992; their ratio is 2.77 (derived), which rounds to 2.8 and is not a kernel check because no interval is printed. The Pearson correlation of 0.85 has no printed sample size for that correlation, so its p value cannot be bound. Accuracies shown only in Figures 3 to 7 were not read from the images.

## Limitations & Scope of Verdict

The verdict covers the printed Table 2 block, the 9992 text percentage, and the printed values used to check them. It rests on the cached full-text JATS XML only. Supplementary Files 1 to 13, the figures as images, and the software were not retrieved or run. The verdict does not address whether the overall rows were computed by a method other than a weighted average, because the paper does not state the computation beyond the footnotes. The sealed checks have headline_finding_impact set to does_not_affect_headline: the benchmark accuracies in the abstract (59% genus, 86% phylum) and the count of predictions for marine and metagenomic contigs do not depend on the values that fail here.

The 9992 row rests on the printed denominator 125 842, which could not be bound to a kernel input; it is therefore not part of the sealed verdict. The paper does not state whether that denominator is restricted to contigs that were accessible. The Table 2 checks rest on the printed footnote sizes. Each check records its printed inputs, its derived values, and its half-unit bounds.
