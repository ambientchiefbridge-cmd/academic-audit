# Forensic Audit Report: ml-pmc11182611

## Target Work & Canonical Source Anchors

This audit evaluates Marizeth Groenewald, Chris Todd Hittinger, Konstanze Bensch, Dana A. Opulente, Antonis Rokas, and coauthors (2023), "A genome-informed higher rank classification of the biotechnologically important fungal subphylum Saccharomycotina," Studies in Mycology (DOI: 10.3114/sim.2023.105.01; PMCID: PMC11182611). The canonical JATS XML is anchored by SHA-256 hash 801f933a3b0cc897ba6f6f9b7587b39726a6747d38650b72557c80417a1caafe. OpenAlex snapshots for DOIs 10.1186/s12934-021-01712-1 and 10.3390/jof8101046 are anchored by hashes a019b8ce94daadaefac8ee6d0e05cfe956013ab2020324de514f3d85d6a26a2d and ec9700db304b8894cd34dee8416c18e8f263752cf64dc12a365de6a30630db83.

Cross-audit profiling recorded two links with previously audited work ml-pmc13012505: shared first author M. Groenewald and shared team M. Groenewald and C. T. Hittinger (where ml-pmc13012505 had a contingency-margin finding alongside clean controls). Those links set audit priority only.

## Audited Claims & Verbatim Quotes

Table 1 lists diagnostic orthologous gene groups (OGs) with 98 to 100% specificity across the 12 newly proposed orders and 7 classes, printing two subtotal rows:

- Table 1 row 13: "Total number of OGs 325"
- Table 1 row 21: "Total number of OGs 260"

In Materials and Methods (Genome-scale phylogeny of the kingdom Fungi), the phylogenomic matrix reads: "on a data matrix of 1 672 taxa (1 644 fungi and 28 outgroups) and 290 BUSCO genes". References 2 and 3 cite Abeln and Chuck (2021) and Belvoncikova et al. (2022) with canonical DOIs.

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All five deterministic checks returned clean results. Summing the 12 order rows in Table 1 (18, 2, 2, 20, 2, 23, 2, 163, 33, 3, 2, and 55) yields exactly 325 OGs, matching row 13 and the Methods text. Summing the 7 class rows (2, 1, 163, 33, 4, 2, and 55) yields exactly 260 OGs, matching row 21 and the Methods text.

In the phylogenomic matrix check, 1,644 fungi plus 28 outgroups equals 1,672 taxa. In RED analyses, the 22 under-classified Saccharomycotina categories decompose cleanly into 1 order, 5 families, and 16 genera (1 + 5 + 16 = 22). All 50 sampled DOI references verified against OpenAlex cleanly (Jaccard 1.00 on references 2 and 3).

## Counterfactual Mechanism & Sensitivity Analysis

Perturbing any single order-level or class-level OG count in Table 1 by one unit breaks exact reconciliation with the published totals of 325 and 260 and with the Methods and Results prose. The phylogenomic taxon sum is likewise exact under integer addition.

## Falsification Checks & Alternative Explanations

No table-margin errors, statistical inconsistencies, or citation mismatches were found. Two minor editorial items were examined and excluded as defects: Dipodascales lists 3 order-specific OGs while its monotypic class Dipodascomycetes lists 4 class-specific OGs because specificity filtering compares against different rank-level outgroups, and the prose phrase "nearly 40 % (22 of 49 categories)" approximates 44.9% qualitatively rather than as a tabular cell. Antonis Rokas's consulting role with LifeMine Therapeutics, Inc. is disclosed alongside Wellcome Trust, NSF, USDA, and DOE funding.

## Limitations & Scope of Verdict

This audit verified internal count sums, taxonomic totals, disclosures, and 50 of 137 DOI-bearing references from the canonical JATS XML. Supplementary Tables S1 through S3, OrthoFinder clustering outputs across 332 yeast genomes, and PhyloRank RED tree files were external to the XML and not re-executed.

Bundle text and diagrams are released under CC0-1.0, verification code under Apache-2.0, compiled with contributor model antigravity-batch50.
