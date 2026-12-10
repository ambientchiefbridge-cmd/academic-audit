# Audit Report: ml-pmc8476155

## Target Work & Canonical Source Anchors

This audit examines Li et al. (2021), "Rooting the Animal Tree of Life," in Molecular Biology and Evolution (DOI 10.1093/molbev/msab170, PMCID PMC8476155). Verification used the cached PMC JATS XML (SHA-256 prefix da9e26f2b3e0) and OpenAlex canonical records for all 33 DOI-bearing references in the 35-item bibliography.

Cross-audit metadata links Antonis Rokas and Xing-Xing Shen (as a team and via Xing-Xing Shen individually) to ml-pmc13012505 (contingency margin finding). That linkage informed triage only; every check below rests independently on PMC8476155.

## Audited Claims & Verbatim Quotes

Methods section 4.4.1 describes subsampling Simion2017 (1,719 genes in Table 1): "For Simion2017 matrix, we only included the most complete 25% of genes (genes that were present in less than 79 taxa were removed; 428 genes were kept)." Introduction paragraph 2 partitions Table 1's 15 synthesized studies: "Among these 15 studies, 3 studies (Pisani et al. 2015; Whelan and Halanych 2016; Feuda et al. 2017) are based entirely on previously published data, and gene-partition data are not available from one study (Pick et al. 2010)."

Four anchored DOI references accompany full bibliography screening: Reference 1 (Boeckmann et al. 2003, 10.1093/nar/gkg095), Reference 2 (Buchfink et al. 2015, 10.1038/nmeth.3176), Reference 4 (Darriba et al. 2018, 10.1093/molbev/msy014), and Reference 5 (Dunn et al. 2008, 10.1038/nature06614).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All deterministic checks in PMC8476155 reproduced cleanly. First, 428 of 1,719 Simion2017 genes equals 24.898%, rounding cleanly to the stated 25% completeness threshold. Second, the partition of 11 primary matrices plus 3 reuse-only studies plus 1 study lacking gene partitions sums exactly to 15 studies, matching Table 1 and Figure 2 ("Only 11 matrices were shown here"). Third, citation forensics across all 33 DOI-bearing references found zero mismatches, with all four anchored references matching at title Jaccard 1.0.

In Results section 2.4, gene-level Ctenophora-sister proportions for Whelan2017_full (212 genes) of 57.5% (122/212 = 57.547%) under Holozoa outgroups and 35.4% (75/212 = 35.377%) under Choanozoa outgroups also match exact integer counts.

## Counterfactual Mechanism & Sensitivity Analysis

No arithmetic or bibliographic discrepancy required reconciliation. For Simion2017, any integer count from 422 to 438 out of 1,719 rounds to 25% at integer precision, placing 428 centrally within the feasible interval. Table 1's gene, site, and taxon counts contain no summary-statistic contradictions, and no NHST or regression-interval anomalies occur in the XML.

## Falsification Checks & Alternative Explanations

Full-text inspection confirmed PMC8476155 reports phylogenetic matrix summaries, posterior probabilities, ultrafast bootstrap supports, and supplementary cross-validation plots rather than inline parametric NHST tables, explaining the absence of main-text F/t/chi-square checks. Open code and tree archives (GitHub and Figshare DOI 10.6084/m9.figshare.13122881) are disclosed in Methods, and funding records match metadata.

## Limitations & Scope of Verdict

This clean verdict covers the published JATS XML, Table 1 counts, and all 33 DOI-bearing references. External supplementary tables and raw PhyloBayes or IQ-TREE runs (exceeding one million CPU hours) were not re-executed.

License and provenance: report text released under CC0-1.0, verification code under Apache-2.0, generated in antigravity-batch50.
