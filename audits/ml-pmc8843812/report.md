# Forensic Audit Report: ml-pmc8843812

Overall Verdict: FINDING_CONFIRMED (CONTINGENCY_MARGIN_IMPOSSIBILITY)

## Target Work & Canonical Source Anchors

This audit examines Zhang, Zhou, and Ma, "Multiscale and integrative single-cell Hi-C analysis with Higashi," published online in Nature Biotechnology on 2021-10-11 (DOI `10.1038/s41587-021-01034-y`, PMCID `PMC8843812`, PMID `34635838`, OpenAlex `W3207880742`). Canonical JATS contributor tags list three authors at Carnegie Mellon University (`Ruochi Zhang`, `Tianming Zhou`, and corresponding author `Jian Ma`, ROR `05x2bcf33`) with zero handling editors (`editors: []`), matching OpenAlex authorship records. Editorial dates span submission on 2021-02-12 and acceptance on 2021-07-27 (165-day turnaround).

Three live-verified sources anchor this audit: NCBI PMC JATS XML for the main article (`66c07fde7c3a30e00b67d330042e7eca63770e6ce0013d98ddfe5800cf9c5ff3`), NCBI PMC JATS XML for the 2022-03-03 Author Correction (`PMC8926921`, DOI `10.1038/s41587-022-01263-9`, SHA-256 `f9b19eccd25137f9b11f4f787e57b080f364694d82d93701966b99c9b98185d2`), and the OpenAlex canonical record (`38390511d6e7fa49d96c905c8aee8b3f0d314f4c9bdded57b67a5508e6e6631b`). Supplementary Information PDF `MOESM1` (49 pages) and the `ma-compbio/Higashi` repository were also inspected for falsification checks.

Catalog priority scoring identified zero prior confirmed or clean links for this team (`confirmed_links: []`, `clean_links: []`) and listed five un-audited related catalog records sharing authors or team overlap (`ml-pmc7809771`, `ml-pmc11839466`, `ml-pmc12627797`, `ml-pmc6838123`, `ml-pmc7652380`, tag `cluster:team(1)`). Accordingly, this report establishes an independent baseline audit rather than a recurring cross-audit pattern.

## Audited Claims & Verbatim Quotes

Figure 3g (`//fig[@id='Fig3']/caption`) evaluates CTCF binding enrichment across WTC-11 domain boundary occurrence-frequency groups (control plus quantile groups I, II, and III). For the left panel (total domain boundaries), the legend states:

> "For the left panel: n = 8,004 boundaries in total, including 1,577 in the control group, 2,137 in group I, 2,127 in group II and 2,163 in group III."

Immediately following in the same legend sentence pair, for the right panel (domain boundaries overlapping at least one reproducible CTCF ChIA-PET peak from `4DNES8MZ76GP`), the legend states:

> "For the right panel: n = 4,434 boundaries with at least one CTCF binding, including 639 in the control group, 895 in group I, 1,408 in group II and 1,592 in group III."

Additional verified captions in `//fig[@id='Fig3']/caption` cover Fig. 3b (`n = 10,146` genes partitioned into `5,071` stable and `5,075` dynamic compartment genes) and Fig. 3i (`n = 13,467` genes at Day 2 vs. Day 0 and Day 30 vs. Day 0), alongside the competing interests declaration in `//notes[@id='FPar1']` and Author Correction text in `PMC8926921` (`//body`).

## Deterministic Forensic Verification

Running `verify_contingency` on the four CTCF-positive boundary counts in Fig. 3g right (`[639, 895, 1408, 1592]`) against reported total `n = 4,434` yields `CONTINGENCY_MARGIN_IMPOSSIBILITY` (`row_total_mismatch`, actual sum `4,534` vs. reported `4,434`, difference `+100` boundaries):

| Panel and group | Control | Group I | Group II | Group III | Summed n | Reported n | Discrepancy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Fig. 3g Left (all boundaries) | 1,577 | 2,137 | 2,127 | 2,163 | 8,004 | 8,004 | 0 |
| Fig. 3g Right (with CTCF binding) | 639 | 895 | 1,408 | 1,592 | 4,534 | 4,434 | +100 |
| Fig. 3b (compartment genes) | 5,071 | 5,075 |  |  | 10,146 | 10,146 | 0 |
| Fig. 3i Day 2 (DEGs / non-DEGs) | 3,205 | 10,262 |  |  | 13,467 | 13,467 | 0 |
| Fig. 3i Day 30 (DEGs / non-DEGs) | 4,308 | 9,159 |  |  | 13,467 | 13,467 | 0 |

As shown above, all six control checks pass as `REPRODUCED_CLEAN`. Every other partition in Figure 3 (Fig. 3g left `8,004`, Fig. 3b `10,146`, Fig. 3i Day 2 `13,467`, and Fig. 3i Day 30 `13,467`) satisfies exact integer conservation. Author Correction `PMC8926921` verifies clean summation of the amended Fig. 3b counts (`5,071 + 5,075 = 10,146`), and `verify_undisclosed_coi` confirms zero corporate FundRef omissions alongside NIH awards `U54DK107965`, `UM1HG011593`, and `R01HG007352` plus the Guggenheim Fellowship.

## Counterfactual Mechanism & Sensitivity Analysis

![Fig. 3g CTCF boundary summation mismatch](diagrams/mechanism.svg)

In Fig. 3g right, the four group counts (`639`, `895`, `1,408`, and `1,592`) represent boundaries containing at least one CTCF binding peak across four mutually exclusive boundary occurrence-frequency strata drawn from the `8,004` total boundaries in the left panel (`1,577`, `2,137`, `2,127`, `2,163`). Sandbox execution of `repro.py` against `data/fig3_partitions.csv` confirms zero discrepancy on every other Fig. 3 partition and isolates an exact 100-boundary gap in Fig. 3g right (`4,534` summed vs. `4,434` reported). Under `n = 4,434`, CTCF-bound boundaries represent `55.40%` of the `8,004` left-panel boundaries (`4,434 / 8,004`); under `n = 4,534`, they represent `56.65%` (`4,534 / 8,004`). Because the arithmetic difference equals `100` cleanly, the two simplest sources are a single-digit typographical substitution in the hundreds place of `4,434` (printing `4,434` for `4,534`) or a 100-unit error in one of the four subgroup counts. Neither hypothesis alters the qualitative trend that CTCF-positive boundary share rises from control (`40.52%`) through group I (`41.88%`), group II (`66.20%`), and group III (`73.60%`).

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested against the main JATS XML, Author Correction `PMC8926921`, Supplementary Information `MOESM1`, and the `ma-compbio/Higashi` repository.

First, overlapping group membership cannot reconcile `4,434` vs. `4,534`. Supplementary Note A.13 and Fig. 3g classify shared boundaries by quantile into mutually exclusive occurrence-frequency strata (group I, II, III plus matched random control), and the left panel sums identically (`1,577 + 2,137 + 2,127 + 2,163 = 8,004`).

Second, individual ChIA-PET replicate filtering does not explain the mismatch. Supplementary Fig. 18 (`MOESM1`, page 38) reports the exact same non-reproducible CTCF analysis across four individual replicates and runs, and all four replicate totals match their subgroup sums identically: Replicate 1 Run 1 (`604 + 873 + 1,326 + 1,517 = 4,320`), Replicate 1 Run 2 (`953 + 1,378 + 1,802 + 1,899 = 6,032`), Replicate 2 Run 1 (`643 + 932 + 1,420 + 1,621 = 4,616`), and Replicate 2 Run 2 (`952 + 1,354 + 1,764 + 1,889 = 5,959`).

Third, a prior erratum does not cover this discrepancy. Crossref `updated-by` metadata and `PMC8926921` (`2022-03-03`) document that the online article and Supplementary Information were corrected solely to swap reversed values in Fig. 3b and Supplementary Fig. 15a,e,h, leaving Fig. 3g right unamended in the current canonical JATS XML.

Fourth, all four dataset cell-count tables in Supplementary Table 1 (`MOESM1`, page 16: `620`, `6,388`, `1,171`, `4,238`) also sum identically to their reported cohort totals.

## Limitations & Scope of Verdict

This verdict applies strictly to the integer summation mismatch (`4,434` vs. `4,534`) in the Fig. 3g right-panel legend. It does not affect the hypergraph neural network architecture, scHi-C embedding benchmarks, contact-map imputation comparisons, or the qualitative biological trend of CTCF enrichment at conserved TAD-like boundaries. Elsewhere in the text, Fig. 3i reports group means of gene-level insulation standard deviations (`2.83e-2` vs. `2.74e-2`) without cross-gene standard deviations of that metric, preventing parametric reconstruction of the one-sided t-test P values from summary text alone. Similarly, Results reports SULF1 L6 boundary presence at `93.2%` vs. `65.3%` in other excitatory neurons without printing subgroup cell counts in that sentence; while Supplementary Table 1 lists `86` L6 cells (`80/86 = 93.02%`, `81/86 = 94.19%`), QC or mitotic exclusion cannot be ruled out from published summaries and is not flagged.

## License & AI-Assistance Disclosure

Audit records, source snapshots, and the verification diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification and reproduction scripts (`repro.py`) are licensed under `Apache-2.0`. Automated evidence extraction, deterministic checks, and report drafting were assisted by `antigravity-hourly` under human-auditor review, with every numeric verification executed directly against live-verified NCBI PMC JATS XML and Supplementary Information records.
