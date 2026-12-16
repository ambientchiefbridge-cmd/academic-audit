# Forensic Audit of Garcia-Bermudez et al. (Nature 2019, PMC6405297)

## Target Work & Canonical Source Anchors

This audit examines Garcia-Bermudez et al., "Squalene accumulation in cholesterol auxotrophic lymphomas prevents oxidative cell death" (Nature 2019; DOI: 10.1038/s41586-019-0945-5; PMCID: PMC6405297; OpenAlex: W2911647752; published online 2019-02-13). All bundle sources are pinned by SHA-256 in source_snapshot.json as of 2026-12-16 01:35 CST:

- Full-text Europe PMC / NCBI JATS XML (`pmc_pmc6405297`, SHA-256 `cc94a18d4b47c8d9c7f0c3d5d14750d34900fe0c1b3d7526cc2aa964a2595a9c`).
- Open-access NIHMS manuscript PDF (`pdf_pmc6405297`, `PMC6405297.1.pdf`, 44 pages, SHA-256 `4a09da6df724313d014e32bb78b8d72b647ba98e1e8a1a94c6d4ad6d7564af5d`).
- Eight versioned NCBI RefSeq mRNA FASTA records (`NM_007393.5`, `NM_009270.3`, `NM_001101.5`, `NM_032857.5`, `NM_001002.4`, `NM_001303625.1`, `NM_003129.4`, and `NM_016371.4`) plus all 14 S3 figure files, all 5 supplementary workbooks, and `Supplementary_info.pdf`.
- Canonical OpenAlex snapshots for the target paper and key cited works (References 12, 35, and 39), alongside a pre-audit PubPeer record (`https://pubpeer.com/publications/F55B614FAF96A06E23E374D463E758`, last activity 2020-03-10).

## Audited Claims & Verbatim Quotes

In Material and Methods under "Real Time PCR assays", the manuscript specifies seven RT-qPCR primer pairs and states how expression data were normalized:

"The primers used are: hSQLE-F, tccttgctcaggctctttatg; hSQLE-R, agggttaggagacaatacagaaag; HSD17B7-F,gaccttttgagtgtggctttg; HSD17B7-R, acggaggcagaattccatatg; RPLO-F, cctctttcccttcggtgtg; RPL0-R, aatcttggcatcagggacac; NPM-F, gggccagtgcatattagtgga; ALK-R, tgtactcagggctctgcagct; hACTINB-F, ttttggctataccctactggca; hACTINB-R, ctgcacagtcgtcagcatatc; mSQLE-F, cccaaaacacaaaatcctcag; mSQLE-R, gcaatgccaagaaaagtccac; mACTINB-F, gttgtgaatgtattggctcagg; mACTINB-R, aatattgaaagcaacccaacagg. Results were normalized to RPL0 or ACTINB."

This audit also verified the disclosed ICLAC cell-line statement ("Among all the cell lines, two of them were in ICLAC as misidentified cell lines"), the 28-line pooled barcoding assay (`Supp_Table_1.xlsx`), the primary ALCL limma analysis (`Supp_Table_2.xls`, citing SRA176318 with stated FDR significance threshold 0.01), the 200-gene metabolic CRISPR screen (`Supp_Table_4.xlsx`, Fig. 3b Karpas299 vs HEL `r = 0.73`), and competing-interest disclosures (`FN2`).

## Deterministic Forensic Verification

Sequence verification against versioned NCBI RefSeq mRNA records and NCBI RefSeq RNA BLAST establishes three primer-target mismatches among the reported housekeeping controls:

- Mouse beta-actin control (`mACTINB-F` / `mACTINB-R`, 22 nt / 23 nt) yields zero matches in mouse `Actb` (`NM_007393.5`) or on mm39 chromosome 5 `Actb` genomic DNA. Instead, both oligonucleotides align with 100% identity to `Mus musculus` squalene epoxidase `Sqle` (`NM_009270.3`: forward at nt 2140 to 2161, reverse-complement at nt 2260 to 2282, 143 bp amplicon), the same gene amplified by `mSQLE` (`79 bp`, nt 697 to 776).
- Human beta-actin control (`hACTINB-F` / `hACTINB-R`, 22 nt / 21 nt) yields zero matches in human `ACTB` (`NM_001101.5`) or on hg38 chromosome 7 `ACTB` genomic DNA. Both primers align with 100% identity to mitochondrial lactamase beta `LACTB` (`NM_032857.5`: forward at nt 986 to 1007, reverse-complement at nt 1074 to 1094, 109 bp amplicon).
- Human ribosomal control (`RPLO-F` / `RPL0-R`, 19 nt / 20 nt) yields zero matches in human `RPLP0` (`NM_001002.4`, `NM_053275`, or hg38 chromosome 12) and instead aligns with 100% identity to ribosomal protein L10 `RPL10` (`NM_001303625.1`: forward at nt 312 to 330, reverse-complement at nt 431 to 450, 139 bp amplicon).

Conversely, all experimental target primers and CRISPR guides match their claimed loci: `hSQLE` (`NM_003129.4`, 146 bp), `HSD17B7` (`NM_016371.4`, 112 bp), `mSQLE` (`NM_009270.3`, 79 bp), cloning primers, `sgACSL4_3`, `sgLDLR_2` through `sgLDLR_5`, `sgFDFT1_3` through `sgFDFT1_10`, and `sgSQLE_5` all match cleanly, and `sgCTRL_1` through `sgCTRL_5` show zero near-exact human RNA BLAST hits.

Cross-checking all remaining layers produced the following clean results alongside minor secondary observations:

- Image and immunoblot checks: Automated screening across all 14 S3 figures and all 39 raster images in `Supplementary_info.pdf` found zero subpanel duplications (comparing Fig. 4d and Extended Data Fig. 6e micrographs gives SSIM 0.3876, NCC 0.3799, 3 inliers). As previously noted on PubPeer (2020-03-10), Extended Data Fig. 1h in `Supplementary_info.pdf` reproduces a biological replicate blot rather than the panel cropped in `f0005.jpg`, which the corresponding author acknowledged with both original films. In addition, `Supplementary_info.pdf` page 3 labels Extended Data Fig. 8a (`SQLE` in `f0012.jpg`) as `FDFT1`, labels Extended Data Fig. 6g (`GAPDH` in `f0010.jpg`) as `ACTINB`, and omits uncropped blots for Fig. 2a, Fig. 2e, and Fig. 3d.
- Spreadsheets and re-execution (`repro.py`): `Supp_Table_1.xlsx` (`Barcode abundance`) and `Supp_Table_4.xlsx` pass XLSX XML formula and tamper screening. Standalone execution in `repro.py` reproduces `Karpas299` vs `HEL` Pearson correlation `r = 0.7331` (matching Fig. 3b `r = 0.73`) and all five top barcode hits (`SNU-1`, `Jiyoye`, `U-937`, `Raji`, `U266B1`). Secondary workbook inspection notes duplicate 7-digit replicate floats within non-hit lines `HL-60` (`-0.3971028`) and `NCI-H889` (`-0.4338718` and `-0.2348527`) plus omission of `KMS-27` from `Barcode abundance` despite listing 29 cell lines on Sheet 1, a Pearson `r = 0.9148` in `Supp_Table_4.xlsx` `Gene Scores DEL` versus `0.89` printed in Fig. 3b left, and `Supp_Table_2.xls` `SQLE` `adj.P.Val = 0.08271` (with zero downregulated genes passing `adj.P.Val < 0.01`, where Fig. 2i instead plots nominal `P < 0.05`).
- Provenance, citations, grants, Cellosaurus, and COI: `PMC6405297.1.pdf` shows standard 2019 compilation, zero LLM prompt residue was found, all 40 reference DOIs resolve cleanly in OpenAlex with zero retractions, NIH RePORTER verifies `R01CA103866` and `R37AI47389` under D. M. Sabatini at Whitehead Institute, and Cellosaurus checks confirm no undisclosed misidentified lines.

![RT-qPCR primer alignment diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

When `mACTINB` (`NM_009270.3`, nt 2140 to 2282) is checked against the mouse transcriptome alongside `mSQLE` (`NM_009270.3`, nt 697 to 776), both assays measure the same `Sqle` transcript. In Extended Data Fig. 3i, `mSQLE` levels in mouse `Ba/F3` cells following `NPM-ALK` transduction were normalized to `"ACTINB"`, yielding ratios near 1.0 used to argue that ALK signaling does not regulate `SQLE` transcription. Normalizing target transcripts with primers matching `Sqle` itself mathematically pins the ratio near 1.0 if those sequences were used in the assay, or renders the published `Ba/F3` and human `ACTB` (`LACTB`) / `RPL0` (`RPL10`) qPCR protocols non-reproducible from the Methods primer list.

## Falsification Checks & Alternative Explanations

We checked splice-variant transcripts, antisense orientations, and genomic exons across Ensembl, NCBI RefSeq, UCSC hg38/mm39, and NCBI `blastn-short`. Zero matches occurred for the three mismatched primer pairs in their claimed genes, ruling out isoform selection or intronic priming. The most parsimonious benign origin for `hACTINB` (`ACTB` vs `LACTB`) and `RPLO` (`RPLP0` vs `RPL10`) is symbol confusion in a primer list, whereas `mACTINB` amplifying `Sqle` likely reflects a column or row transposition during primer table assembly.

Importantly, evaluating counterfactual sensitivity on the paper's main thesis shows that the headline finding does not rely on these three normalization pairs. Primary discovery and functional conclusions rest on verified human `hSQLE` (`NM_003129.4`) and `HSD17B7` (`NM_016371.4`) primers, verified sgRNAs (`sgSQLE_5`, `sgLDLR_2..5`, `sgFDFT1_3..10`, `sgACSL4_3`, non-targeting `sgCTRL_1..5`), CRISPR fitness screens, CCLE and ALCL RNA-seq profiling, SRS microscopy, metabolomics, immunoblotting, and PDX xenograft experiments.

## Limitations & Scope of Verdict

This audit inspected the JATS XML, archival PDF, 14 S3 figures, `Supplementary_info.pdf`, all five supplementary Excel files, and cited OpenAlex records, without access to raw flow-cytometry FCS files, mass-spectrometry `.raw` files, or laboratory notebooks to verify whether the sequences printed in Methods match the oligonucleotides physically synthesized for qPCR. Inline JATS XML tables were absent (`tables=0`) and excluded from JATS-table tests accordingly (`examination_inventory`). Clinical trial registry alignment, preprint version diff, and plagiarism overlap layers were not invoked because no registry IDs or preprints apply. Note that Consigliere MCP logging is inactive in this session, so local audit evidence was recorded directly in the repository log.

## Licensing & Provenance

This audit bundle was produced autonomously using `antigravity-hourly` (executed 2026-12-16 00:58:30 to 01:40 CST). Structured proof artifacts (`proof.json`, `source_snapshot.json`, `report.md`, `diagrams/mechanism.svg`, `manifest.json`) are dedicated to the public domain under CC0-1.0, and executable verification scripts (`repro.py`) are licensed under Apache-2.0. Canonical source quotations and public datasets remain subject to their originating repositories' terms.
