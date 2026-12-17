# Audit Report: prec-pmc5360989

## Target Work & Canonical Source Anchors

This audit evaluates Rachel L. Wolfson, Lynne Chantranupong, Gregory A. Wyant, Xin Gu, Jose M. Orozco, Kuang Shen, Kendall J. Condon, Sabrina Petri, Jibril Kedir, Sonia M. Scaria, Monther Abu-Remaileh, Wayne N. Frankel, and David M. Sabatini, "KICSTOR recruits GATOR1 to the lysosome and is necessary for nutrients to regulate mTORC1," published in Nature (DOI `10.1038/nature21423`, PMCID `PMC5360989`, OpenAlex `W2588212553`, published 2017-02-15). The study identifies a four-protein lysosomal complex (KPTN, ITFG2, C12orf66, and SZT2, named KICSTOR) that tethers GATOR1 (`DEPDC5`, `NPRL2`, `NPRL3`) to regulate amino-acid and glucose signaling through mTORC1 in HEK-293T and HeLa cells and in `Szt2` gene-trap mice.

Primary verification uses the canonical PMC JATS XML (`PMC5360989`, SHA-256 `ea0376d2e28866da4dac07d51cbacb043d68f90130800df353a2bebda5260c40`) paired with nine canonical NCBI RefSeq human transcript records fetched via E-utilities: `KPTN` (`NM_007059.4`), `MIOS` (`NM_019005.4`), `ITFG2` (`NM_018463.4`), `WDR24` (`NM_032259.4`), `WDR59` (`NM_030581.4`), `NPRL3` (`NM_001077350.3`), `C12orf66` (`NM_152440.5`), `SZT2` (`NM_001365999.1`), and `DEPDC5` (`NM_001242896.3`). Supporting validation used Ensembl GRCh38 `+/- 10 kb` genomic regions, mouse RefSeq orthologs (`NM_133727.2`, `NM_133927.1`, `NM_001402828.1`), all 13 PMC figure images, and the 22-page supplementary immunoblot archive (`NIHMS846972-supplement-supp_fig1.pdf`).

Precheck metadata noted zero `confirmed_links` in `priority_profile.json` at claim time and flagged an external two-comment PubPeer thread dated `2020-01-31` (`https://pubpeer.com/publications/CEAC567CB1410243289FA69C35BBDB`), which could not be retrieved in this headless browser session. Separately, repository audit `prec-pmc6405297` involving the same senior author (`David M. Sabatini`) previously recorded confirmed `NUCLEOTIDE_REAGENT_MISMATCH` findings across three RT-qPCR normalization primers in Methods with intact headline conclusions.

![CRISPR oligonucleotide RefSeq and GRCh38 mapping summary for prec-pmc5360989](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Three CRISPR reagent claims in Methods Section S7 ("Generation of cells with loss of function mutations in GATOR2, GATOR1, or KICSTOR components") and Section S8 ("Generation of cells expressing endogenously FLAG-tagged WDR59 or DEPDC5") fail canonical sequence verification, while six control reagent and cell-line checks pass cleanly:

1. Claimed `KPTN` pX330 sgRNA (`//sec[@id='S7']`): "sgKPTN_1S: caccgATCACATCAGTAAACATGAG sgKPTN_1AS: aaacCTCATGTTTACTGATGTGATc" stated under the pX330 cloning list targeting KPTN.

2. Claimed `ITFG2` pX330 sgRNA (`//sec[@id='S7']`): "sgITFG2_1S: caccgACCCAGGGCTGTGGTCACAC sgITFG2_1AS: aaacGTGTGACCACAGCCCTGGGTc" stated under the pX330 cloning list targeting ITFG2.

3. Claimed `WDR59` HDR sgRNA (`//sec[@id='S8']`): "WDR59 sense: caccgCGGGGAGATGGCGGCGCGA WDR59 antisense: aaacTCGCGCCGCCATGTCCCCCGc DEPDC5 sense: caccgTGCAAGATGAGAACAACAA DEPDC5 antisense: aaacTTGTTGTTCTCATCTTGCAc".

4. Control pX330 sgRNAs (`//sec[@id='S7']`): "sgNprl3_1S: caccGGCTTTCAGGCTCCGTTCGA sgNprl3_1AS: aaacTCGAACGGAGCCTGAAAGCC", "sgC12orf66_3S: caccgGGCTAAGGACAATGTGGAGA sgC12orf66_3AS: aaacTCTCCACATTGTCCTTAGCCc", and "sgSZT2_2S: caccgGTGGCAGCCAGATGAACCAG sgSTZ2_2AS: aaacCTGGTTCATCTGGCTGCCACc".

5. Cell-line origin declarations (`//sec[@id='S3']`): "HEK-293T, HEK-293E, and HeLa cells were cultured in DMEM 10% IFS (inactivated fetal bovine serum) supplemented with 2 mM glutamine."

## Deterministic Forensic Verification

Canonical NCBI RefSeq transcript matching (`bio_reagent_forensics`, mode `nucleotide_reagent_mismatch`) and cell-line screening (`misidentified_cell_line`) yield three confirmed oligonucleotide mismatches and six clean checks:

1. `chk_reagent_sgkptn1_hits_mios` (`NUCLEOTIDE_REAGENT_MISMATCH`): The 20-nucleotide spacer `ATCACATCAGTAAACATGAG` in `sgKPTN_1S`/`sgKPTN_1AS` (`pX330`) has zero match on either strand of human `KPTN` (`NM_007059.4`) and instead matches 20/20 nucleotides on the sense strand of human `MIOS` (`NM_019005.4`), encoding a GATOR2 complex component used across the study.

2. `chk_reagent_sgitfg2_1_hits_wdr24` (`NUCLEOTIDE_REAGENT_MISMATCH`): The 20-nucleotide spacer `ACCCAGGGCTGTGGTCACAC` in `sgITFG2_1S`/`sgITFG2_1AS` (`pX330`) has zero match on either strand of human `ITFG2` (`NM_018463.4`) and instead matches 20/20 nucleotides of human `WDR24` (`NM_032259.4`), another GATOR2 subunit. The identical sequence also appears three lines earlier in Methods as `sgWDR24_1S`.

3. `chk_reagent_wdr59_hdr_sgrna_mismatch` (`NUCLEOTIDE_REAGENT_MISMATCH`): The 20-nucleotide sequence on `WDR59 antisense` (`TCGCGCCGCCATGTCCCCCG`, reverse complement `CGGGGGACATGGCGGCGCGA`) has zero match on either strand of human `WDR59` (`NM_030581.4`). Canonical exon 1 at the human `WDR59` start codon is `CGGGGGAGATGGCGGCGCGA` (`TGG` PAM), matching the paper's own `WDR59` HDR donor sequence except for a single `T` to `G` (`AGAT` to `ACAT`) substitution in `WDR59 antisense` and a missing fifth `G` in `WDR59 sense` (`caccgCGGGGAGATGGCGGCGCGA`).

4. Clean reagent and cell-line checks (`REPRODUCED_CLEAN`): pX330 guides `sgNprl3_1S` (`NPRL3`, `NM_001077350.3`), `sgC12orf66_3S` (`C12orf66`, `NM_152440.5`), and `sgSZT2_2S` (`SZT2`, `NM_001365999.1`), as well as `DEPDC5 sense` (`DEPDC5`, `NM_001242896.3`, `min_match_nt = 19`), align identically to their stated human RefSeq transcripts. Both `HEK-293T` and `HeLa` pass misidentified cell-line screening with open disclosure.

## Counterfactual Mechanism & Sensitivity Analysis

Mapping all 27 published CRISPR and genotyping oligonucleotides against Ensembl GRCh38 genomic loci explains both the sequence-entry errors and why the published biological phenotypes did not suffer from an off-target GATOR2 depletion:

1. Transcription errors in the Methods cloning lists: Comparing `pX330` oligos (`//sec[@id='S7']`) against the later `pLenti` oligos reveals that all four lentiviral `KPTN` guides (`sgKPTN_1S` `GCGCAACGGACAAGGCCCCG`, `sgKPTN_2S`, `sgKPTN_3S`, `sgKPTN_6S`) and all three lentiviral `ITFG2` guides (`sgITFG2_1S`, `sgITFG2_2S`, `sgITFG2_3S`) align 100% to `KPTN` and `ITFG2` in GRCh38. In contrast, the `pX330` list substituted a `MIOS` guide into `sgKPTN_1S/1AS`, copied `sgWDR24_1S` into `sgITFG2_1S/1AS`, pasted `sgSZT2_1S` verbatim into `sgSTZ2_1AS` without reverse complementation, and paired two separate `WDR24` exon guides (`sgWDR24_1S` `ACCCAGGGCTGTGGTCACAC` and `sgWDR24_1AS` `ACCTCTGCGAGTACTCCTGA`) that cannot anneal into a duplex. Notably, Methods Section S7 explicitly remarks that the clonal `WDR24` line retained trace undetectable protein levels.

2. Why the headline findings stand (`does_not_affect_headline`): Extended Data Figure 1e immunoblots of the clonal knockout cell lines show specific depletion of `KPTN` in `sgKPTN` cells without loss of `Mios`, and specific depletion of `ITFG2` in `sgITFG2` cells without loss of `WDR24` (whereas `sgWDR24` depletes `WDR24` alone). Endogenously tagged `3X FLAG-WDR59` immunoprecipitates also show the expected molecular-weight shift and GATOR2/GATOR1 co-immunoprecipitation in Extended Data Figure 1b. Thus, functional KICSTOR depletion and knock-in tagging succeeded experimentally via working reagents, while the manuscript recorded mis-entered or mislabeled pX330 sequences.

## Falsification Checks & Alternative Explanations

Every sequence mismatch was tested against biological and annotation alternatives before classification:

1. Expanded genomic boundaries and introns: Promoter or 5'-UTR sgRNAs could miss mRNA transcripts yet cut genomic DNA. Searching `+/- 10 kb` expanded GRCh38 sequences around `KPTN` (`chr19:47465141-47494265`), `ITFG2` (`chr12:2802622-2862889`), and `WDR59` (`chr16:74852165-75010173`) still returned zero matches for `ATCACATCAGTAAACATGAG`, `ACCCAGGGCTGTGGTCACAC`, and `CGGGGGACATGGCGGCGCGA`, whereas `MIOS` (`chr7`, `CGG` PAM), `WDR24` (`chr16`, `GGG` PAM), and canonical `WDR59` (`CGGGGGAGATGGCGGCGCGA`, `TGG` PAM) aligned identically with canonical `NGG` PAMs.

2. Murine ortholog alternative: Although Sections S7 and S8 specify human HEK-293T and HeLa cells, checks across mouse `Kptn` (`NM_133727.2`), `Itfg2` (`NM_133927.1`), and `Wdr59` (`NM_001402828.1`) also returned zero hits.

3. U6 `G`-prefix overhang rule (`DEPDC5` vs. `WDR59`): `DEPDC5 sense` (`caccgTGCAAGATGAGAACAACAA`, 19 nt post-`g`) matches `DEPDC5` cleanly because the 20th upstream genomic nucleotide preceding `AGG` is `G`, so the `caccg` cloning prefix reconstitutes the intact 20-nucleotide protospacer `GTGCAAGATGAGAACAACAA`. Applying the same test to `WDR59 sense` (`caccgCGGGGAGATGGCGGCGCGA`) fails because the 20th genomic base preceding `TGG` in `WDR59` is `C` (`CGGGGGAGATGGCGGCGCGA`), and `WDR59 antisense` independently carries a middle base substitution (`ATGT` vs. `ATCT`).

4. Whole-paper figure, reference, and cell-line sweeps: Scanning all 13 PMC figures (141 segmented subpanels, 17 plot panels) detected zero subpanel duplications; cross-paper `lab-sweep` across 38 Sabatini lab figures (478 subpanels) returned zero cross-paper duplications; and screening all 28 cited DOIs returned zero retracted references.

## Limitations & Scope of Verdict

No plasmid sequencing traces, raw flow-cytometry gating files, or quantitative immunoblot densitometry spreadsheets accompany PMC5360989. Mass spectrometry peptide counts (Fig. 1a) and phylogenetic assignments (Fig. 1b) are embedded in raster images without machine-readable source tables, and Supplementary Data SD1 contains only 22 pages of uncropped blot scans. Comments from the referenced `2020-01-31` PubPeer thread were inaccessible in this headless session and remain external context only. Verdict assertions rest exclusively on exact sequence comparisons between published Methods text in PMC5360989 and canonical NCBI RefSeq / Ensembl GRCh38 records.

## License & AI-Assistance Disclosure

Structured verification records in `proof.json` and `manifest.json` are dedicated to the public domain under CC0-1.0. Narrative documentation in `report.md` and figure assets in `diagrams/mechanism.svg` are licensed under Apache-2.0. This audit was generated with automated assistance from `antigravity-hourly` and verified deterministically against canonical public sequence databases via the repository verification suite.
