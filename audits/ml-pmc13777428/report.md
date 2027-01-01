# Audit Report: Comparative analysis of mitochondrial proteomes across the tree of life.

- Work ID: `ml-pmc13777428`
- Track: `ml-compbio`
- DOI: `10.1016/j.cell.2026.08.029`
- PMCID: `PMC13777428`
- Journal: Cell

## Target Work & Canonical Source Anchors

The audited article compares experimentally defined mitochondrial proteomes from eight eukaryotes (six newly characterised and two pre-existing inventories), builds homology groups (orthogroups, OGs) across the tree of life, retrains a protein-language-model localisation classifier (DeepLoc2.0-mito) and reports ancestral reconstructions of the last eukaryotic common ancestor (LECA) mitoproteome. The text reports counts and percentages from these analyses, and the audit recomputes every count-and-percentage pair printed in the main text.

The canonical source is the PMC JATS XML for the article (`pmc_pmc13777428`, SHA-256 recorded in `source_snapshot.json`). Figure panels, the per-species inventories in Figure 1B, and the supplementary tables (Supplemental Tables 1, 2, 4 and 5) were not retrieved, so no value that appears only in a figure or supplement was read or recomputed. The paper has one printed table, a key resources table that lists software, databases and structure identifiers with no counts or statistics.

## Audited Claims & Verbatim Quotes

The Results state "of which 943 (65%) were powered to detect homologs in outgroups" for the DeepLoc2.0-mito predicted set, and the same sentence gives the denominator as "predicted 1,420 additional high confidence mitochondrial OGs". Those two printed values are the sealed discrepancy in this bundle.

The abstract states "of which 43% lack Pfam domains", and the Results give "Across all 3,199 mitochondrial OGs, 1,381 (43%) had no known Pfam domain". The Results also give "Of these 3,199 mitochondrial OGs, 68 (2%) contained an mtDNA-encoded protein" and "Most mitochondrial OGs (71%, 2,278)", followed by "a majority of these (56%, 1,265)". The Pfam-lacking set gives "384 (28%) of these", the human-containing set gives "Of the 852 OGs containing a human mitochondrial protein, 660 (77%)", and the P. knowlesi set gives "of which 4,055 (97.5%)" out of 4,158 PhROGs.

The Results also give "790 of 1,135 (~70%)", "240 (~90%) of the 266 protein-coding genes" and "205 (~77%)", and state that "The size of the mitoproteome varied over 28-fold from 59 proteins in Giardia to 1,666 proteins in Trypanosoma".

## Deterministic Forensic Verification

Fourteen count-and-percentage pairs were recomputed with the contingency kernel at the printed decimals, using exact rounding (half-up). Thirteen reproduce: 2,278 of 3,199 gives 71.2%, 1,381 of 3,199 gives 43.2%, 68 of 3,199 gives 2.1%, 1,265 of 2,278 gives 55.5%, 384 of 1,381 gives 27.8%, 480 of 852 gives 56.3%, 660 of 852 gives 77.5%, 4,055 of 4,158 gives 97.5%, 790 of 1,135 gives 69.6%, 240 of 266 gives 90.2%, 205 of 266 gives 77.1%, 125 of 299 gives 41.8% and 730 of 1,637 gives 44.6%. One does not: 943 of 1,420 gives 66.4% (exact 66.41%), but the text prints 65%.

Seven contingency checks were sealed. One is a discrepancy: 943 of 1,420 printed as 65% (the kernel reports percentage_mismatch with exact 66.41). Six reproduce and are sealed as supporting checks: 1,381 of 3,199 (43%), 68 of 3,199 (2%), 1,265 of 2,278 (56%), 384 of 1,381 (28%), 660 of 852 (77%) and 4,055 of 4,158 (97.5%). The remaining seven pairs (2,278 of 3,199, 480 of 852, 125 of 299, 730 of 1,637, and the three approximate values 790 of 1,135, 240 of 266 and 205 of 266) were recomputed here and are recorded in the examination inventory without a separate sealed check.

Counts for this bundle: count-and-percentage rows run 14; passed 13; failed 1; sealed 7 (1 discrepancy, 6 passing). Other printed values: the 28-fold range is consistent (1,666 divided by 59 is 28.2), and the text's 70% (LECA reconstruction) and the 84 to 86% complement of the 14 to 16% prior-work range are consistent arithmetic.

The 8,619 total and the per-species counts could not be recomputed because they are printed only in Figure 1B and the supplementary inventories, which were not read. The whole-proteome percentages for Monocercomonoides exilis (about 0.1%) and Skoliomonas litria (44 predicted mitochondrial proteins, about 0.4% of its proteome) have no printed proteome count, so they were not tested; the 0.4% value implies a proteome of roughly 9,800 to 12,600 proteins if rounded from 0.35 to 0.45%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the discrepant pair, the printed count of 943 gives 65% only for a denominator between 1,440 and 1,462 inclusive, which is 20 to 42 above the printed 1,420. The printed denominator of 1,420 gives 66.4%, which rounds to 66, not 65. The gap therefore points to either a different denominator or a different count, and the paper states neither.

If the denominator were 1,420, the printed 65% would reproduce for any count from 916 to 930 inclusive (916 of 1,420 is 64.5%, the lower rounding edge, and 930 of 1,420 is 65.5%, the upper edge). The text gives no other count for this set, so the counterfactual cannot be identified from the paper.

The sealed supporting checks show that the percentages in the Pfam, Figure 2 and P. knowlesi paragraphs are internally consistent with their stated denominators. No check in this bundle depends on a model, a fitted parameter or a sample-size assumption; every recomputation is a ratio of two printed integers.

## Falsification Checks & Alternative Explanations

The 943 discrepancy was tested against its alternative denominators. The sentence names 1,420 predicted OGs as the set, and a search of the full text for 943 and for 1,420 found only these occurrences, so no other denominator is stated. A rounding explanation is excluded: the gap is 1.4 percentage points against a half-unit of 0.5. A different denominator that rounds to 65% would need 1,440 to 1,462, which is 20 to 42 above the printed value, and no such count appears in the text.

The paper could also have used a truncation convention. Truncation of 66.41% gives 66%, not 65%, so truncation does not explain the printed value. Rounding to the nearest multiple of five would give 65 from 66.4, but the paper reports whole percentages elsewhere and states no such rule, so that explanation was not accepted and the check is sealed.

For the six sealed passing pairs, the only alternative denominators considered were those printed in the same sentence or in the immediately preceding sentence, as the sentences themselves define them. The approximate symbol (~) on the 70%, 90% and 77% values was allowed for; each of those values reproduces at zero decimals, so the symbol was not needed to reconcile them.

## Limitations & Scope of Verdict

The verdict rests on one percentage discrepancy in the Results of a computational study. It does not assess the biological interpretations, the classifier's accuracy, the phylogenetic reconstruction or the LECA ancestral inference, none of which can be recomputed from the printed text. The ancestral-mitoproteome comparison (1,438 proteins in 1,056 families, against 396 to 1,026 protein families in earlier reconstructions) depends on methods that are described but not reproduced here.

Figures and supplementary tables were not retrieved or read, so the per-species inventory totals (including the 8,619 total), the Figure 2 and Figure 4 panels and the S-figures are outside the scope of this verdict. No GitHub or Zenodo repository was fetched.
