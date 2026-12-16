# Target Work & Canonical Source Anchors

Target article: Yanxiang Deng, Marek Bartosovic, Sai Ma, Di Zhang, ..., Goncalo Castelo-Branco, and Rong Fan, "Spatial profiling of chromatin accessibility in mouse and human tissues," Nature 609, 375-383 (2022), epub 2022-08-17, DOI `10.1038/s41586-022-05094-1`, PMCID `PMC9452302`, OpenAlex `W4292121951`.

Canonical source records anchored by cryptographic SHA-256 hashes in `source_snapshot.json`:
1. `pmc_pmc9452302`: Live JATS full-text XML from NCBI PMC E-utilities (`sha256: 37bf56fa672cf60a4932d26a67aaba5ec6405e8035ee04070dce67d876e0eae7`, 154,234 bytes).
2. `gh_tree_spatial_atac`: GitHub API git-tree JSON for `dyxmvp/Spatial_ATAC-seq` at commit `5bec5fc980db7db459fc64920eb3c51fae2f21aa` (`sha256: 4153947132adfc1607ea2253c4a6101016fdc8539a8471e5cf4e8d4458ac8bdc`), cross-checked alongside Zenodo record `10.5281/zenodo.6565118`.
3. `s3_fig1` to `s3_fig4`: Main Figures 1 through 4 hosted on `pmc-oa-opendata.s3.amazonaws.com` under `PMC9452302.1/`.
4. `s3_moesm3` to `s3_moesm7`: Supplementary Tables 1 through 5 Excel workbooks (`MOESM3_ESM.xlsx` through `MOESM7_ESM.xlsx`) on `pmc-oa-opendata.s3.amazonaws.com`.
5. `openalex_ref5`, `openalex_ref5_ret`, `openalex_ref14`, `openalex_ref14_ret`: Immutable OpenAlex metadata and retraction snapshots for Reference 5 (`10.1016/j.cell.2020.10.026`, DBiT-seq) and Reference 14 (`10.1038/s41588-021-00790-6`, ArchR).

Pre-audit scrutiny screening on 2026-12-16 CST confirmed zero retractions, zero Expressions of Concern, zero published errata in Crossref `updated-by` or JATS `<related-article>`, `is_retracted = false` in OpenAlex, and zero feedback entries in PubPeer API v3 (`feedbacks: []`).

## Audited Claims & Verbatim Quotes

Main text JATS XML contains zero `<table-wrap>` summary tables (`table_count = 0`). Quantitative gene-marker outputs, oligo sequences, cell-type assignments, and reagent lists appear in Supplementary Tables 1 through 5, and bioinformatics steps appear in Methods and Code Availability:

1. Code availability (`/pmc-articleset/article/back/notes[4]/p`): "Code for sequencing data analysis is available at GitHub (https://github.com/dyxmvp/Spatial_ATAC-seq) and archived at Zenodo (10.5281/zenodo.6565118)."
2. ArchR dimensionality reduction and UMAP (`/pmc-articleset/article/body/sec[8]/sec[10]/p[2]`): "Data normalization and dimensionality reduction was conducted using iterative latent semantic indexing (iterations = 2, resolution = 0.2, varFeatures = 25000, dimsToUse = 1:30, n.start = 10), followed by graph clustering and UMAP embedding (nNeighbors = 30, metric = cosine, minDist = 0.5)"
3. GO enrichment (`/pmc-articleset/article/body/sec[8]/sec[10]/p[3]`): "The enrichGO function in the clusterProfiler package was used for GO enrichment analysis (qvalueCutoff = 0.05)"
4. Competing interests (`/pmc-articleset/article/back/notes[5]/p`): "R.F. and Y.D. are inventors of a patent application related to this work (PCT Patent Application No. PCT/US2021/065669). R.F. is scientific founder and advisor of IsoPlexis, Singleron Biotechnologies and AtlasXomics. The interests of R.F. were reviewed and managed by Yale University Provost's Office in accordance with the University's conflict of interest policies. The other authors declare no competing interests."
5. Peer-review disclosure (`/pmc-articleset/article/back/notes[2]/sec/p`): "Nature thanks Itai Yanai and the other, anonymous, reviewer(s) for their contribution to the peer review of this work. Peer reviewer reports are available."

## Deterministic Forensic Verification

Fourteen automated checks executed against canonical snapshots and verified source blobs with zero failures:

| Check ID | Forensic Kernel | Target | Outcome |
| --- | --- | --- | --- |
| `chk_code_repo_tree` | `paper_code_drift` | `dyxmvp/Spatial_ATAC-seq@5bec5fc` | `REPRODUCED_CLEAN` (15 scripts matched) |
| `chk_fig1_vs_fig2` | `subpanel_duplication` | Main Fig 1 vs Main Fig 2 | `REPRODUCED_CLEAN` (0 candidate pairs) |
| `chk_fig3_vs_fig4` | `subpanel_duplication` | Main Fig 3 vs Main Fig 4 | `REPRODUCED_CLEAN` (0 candidate pairs) |
| `chk_moesm3_microdata` | `spreadsheet_forensics` | `MOESM3_ESM.xlsx` (`microdata`) | `REPRODUCED_CLEAN` (0 microdata alerts) |
| `chk_moesm4_full` | `spreadsheet_forensics` | `MOESM4_ESM.xlsx` (`full`) | `REPRODUCED_CLEAN` (0 XML/array alerts) |
| `chk_moesm5_full` | `spreadsheet_forensics` | `MOESM5_ESM.xlsx` (`full`) | `REPRODUCED_CLEAN` (0 XML/array alerts) |
| `chk_moesm6_full` | `spreadsheet_forensics` | `MOESM6_ESM.xlsx` (`full`) | `REPRODUCED_CLEAN` (0 XML/array alerts) |
| `chk_moesm7_full` | `spreadsheet_forensics` | `MOESM7_ESM.xlsx` (`full`) | `REPRODUCED_CLEAN` (0 XML/array alerts) |
| `chk_coi_intra_xml` | `funding_coi` | JATS XML FundRef & COI | `REPRODUCED_CLEAN` (0 omitted industry funders) |
| `chk_review_timeline` | `editorial_and_cartel_forensics` | 2021-08-05 to 2022-07-08 | `REPRODUCED_CLEAN` (337 days) |
| `chk_llm_residue` | `llm_and_reference_forensics` | Full JATS XML body | `REPRODUCED_CLEAN` (0 residue hits) |
| `chk_ref5_dbit_authorship` | `citation_forensics` | Ref 5 (`10.1016/j.cell.2020.10.026`) | `REPRODUCED_CLEAN` (Jaccard = 1.0) |
| `chk_ref5_retraction` | `citation_claim_integrity` | Ref 5 retraction status | `REPRODUCED_CLEAN` (`is_retracted = false`) |
| `chk_ref14_archr_retraction` | `citation_claim_integrity` | Ref 14 (`10.1038/s41588-021-00790-6`) | `REPRODUCED_CLEAN` (`is_retracted = false`) |

Supplementary manual verification on cached files extended figure coverage to all 14 published raster figures (Main Figures 1-4 and Extended Data Figures 5-14, all zero matches), checked all 72 OpenAlex referenced works (zero retracted citations), confirmed all 7 cited NIH grants in NIH RePORTER (`U54AG076043`, `UG3CA257393`, `R01CA245313`, `RF1MH128876`, `U01CA260507`, `UH3TR002151`, `U54DK106857`) map to co-author institutions (`Yale University` and `Columbia University`), confirmed GEO `GSE171943` contains the matching 10 GSM samples across `Homo sapiens` and `Mus musculus`, and verified every reported `Data_visualization/archR.R`, `GO_enrichment_analysis.R`, `integrative_data_analysis.R`, and `Data_preprocessing/Snakefile` parameter (5 kb bins, `iterations = 2`, `resolution = c(0.2)`, `varFeatures = 25000`, `dimsToUse = 1:30`, `nNeighbors = 30`, `minDist = 0.5`, `metric = "cosine"`, `FDR <= 0.05`, `Log2FC >= 0.25` and `>= 0.1`, `qvalueCutoff = 0.05`, linker reverse-complements matching `MOESM5_ESM.xlsx`) against the Methods section.

![Verification architecture and falsification flow](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For spatial-ATAC-seq, counterfactual breakdown of the computational claim would occur if the published code tree omitted the clustering or GO scripts described in Methods, if ArchR marker-gene tables in `MOESM3_ESM.xlsx` violated the declared significance and fold-change filters, or if foundationally cited protocols (DBiT-seq and ArchR) were retracted or misattributed. Every tested layer agreed cleanly: code parameters match the manuscript text identically, COI disclosures match contemporaneous publications sharing ORCID `0000-0001-7805-8059` (such as `PMC7612972` and `PMC7736559`) and PCT application `PCT/US2021/065669`, and the expansion from 12 authors in the June 2021 bioRxiv preprint (`10.1101/2021.06.06.447244`) to 19 authors in Nature corresponds directly to added P21 mouse brain and human tissue datasets documented in the 55-page peer-review file (`MOESM8_ESM.pdf`).

## Falsification Checks & Alternative Explanations

Running `spreadsheet_forensics` in `full` mode on `MOESM3_ESM.xlsx` initially tripped `precision_anomalies` inside `inspect_source_data_arrays`. Direct row-by-row inspection across all 6,723 marker entries (E13 Mouse embryo: 2,961 rows; E11 Mouse embryo: 2,290 rows; P21 mouse brain: 1,395 rows; Tonsil: 77 rows) falsified that alert as an integer-decimal artifact: the script formatted sub-picoscale `FDR` values (for example `4.22e-21`, `1.13e-27`, and `9.51e-26`) using `:.12f`, producing `"0."` (`0` decimal digits) for genuine non-zero probabilities smaller than `1e-12`. Zero rows contained Excel formula overrides, zero rows violated `FDR < 0.05`, and zero rows violated `Log2FC >= 0.25` (E11/E13) or `>= 0.1` (P21/Tonsil). Evaluating `MOESM3_ESM.xlsx` in `microdata` mode confirmed zero cloning or digit-heaping anomalies (`REPRODUCED_CLEAN`). Separate Statistics and Reproducibility metadata in `MOESM1_ESM.pdf` and `MOESM2_ESM.pdf` confirm tissue-cohort sample sizes and reagent provenance.

## Limitations & Scope of Verdict

This audit establishes textual, structural, code-parameter, figure-uniqueness, supplementary-workbook, citation, grant, and disclosure consistency across publicly archived canonical sources, and supports `REPRODUCED_CLEAN` within that scope. It did not re-run sequencing alignments or raw `.fastq`/fragment matrices from GEO `GSE171943` inside the proof bundle due to large raw sequencing file size, nor did it independently re-assay physical tissue slides. `MOESM2_ESM.pdf` (Reporting Summary) is a flattened/image-rendered PDF whose checkbox state was inspected visually rather than via extractable XML text. In addition, the `consigliere` MCP server was inactive in this runtime environment, so `get_life_context`, `check_authority`, and `log_evidence` could not be invoked during execution.

## Audit Metadata & Open Licenses

- Work ID: `ml-pmc9452302` (`ml-compbio`, `stratified_random`)
- Audit Claimed: `2026-12-16 06:01:35 CST` (`America/Chicago`), GitHub Issue #3451
- Report Compiled: `2026-12-16 06:20:00 CST` (`America/Chicago`)
- Verifier Model: `antigravity-hourly`
- Data and Documentation License: `CC0-1.0`
- Verification Software License: `Apache-2.0`
