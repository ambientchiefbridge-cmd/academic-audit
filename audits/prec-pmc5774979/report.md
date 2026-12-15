## Target Work & Canonical Source Anchors

This audit examines "Selective silencing of euchromatic L1s revealed by genome-wide screens for L1 regulators." by Nian Liu, Cameron H. Lee, Tomek Swigut, Edward Grow, Bo Gu, Michael Bassik, and Joanna Wysocka at Stanford University and Howard Hughes Medical Institute, published online in Nature on December 6, 2017 and in print on January 11, 2018 (DOI `10.1038/nature25179`, PMCID `PMC5774979`, PMID `29211708`, NIHMS `NIHMS923470`, OpenAlex ID `W2775351627`). Automated provenance: this audit bundle was produced by the `antigravity-hourly` pipeline and is dedicated under `CC0-1.0` with supporting code under `Apache-2.0`.

All ten deterministic Gate A kernel checks anchor to SHA-256-verified canonical public files: NCBI JATS full-text XML (`efetch.fcgi?db=pmc&id=5774979&retmode=xml`, SHA-256 `1159524d50815b82f78d39bb72a1d69ee311fd51251c19edab244122e2233b05`), open-access PMC manuscript PDF (`PMC5774979.1.pdf`, SHA-256 `65f3a43c303a022d0a2f7f66aa4d098bfd047e2e2c5c039497514c0e4b4dab4a`), Supplementary Figure uncropped blot PDF (`NIHMS923470-supplement-supp_figure.pdf`, SHA-256 `1af7b95a57d63272656e03c18c9e901f89f8ca0512f8913010c5a4c8d358b98b`), Supplementary Tables S1, S3, and S4 (`NIHMS923470-supplement-supp_table1.xlsx`, `supp_table3.xlsx`, `supp_table4.xlsx`), and NCBI RefSeq FASTA records `NM_001101.5` (`ACTB`), `NM_000777.5` (`CYP3A5`), `NM_173825.5` (`RABL3`), and `X58075.1` (`L1HS`). Local inspection also covered `NIHMS923470-supplement-supp_table2.xlsx`, `NIHMS923470-supplement-reporting_summaries.pdf`, `NIHMS923470-supplement-supp_guide.docx`, and all 14 published figure JPEGs (`nihms923470f1.jpg` to `nihms923470f14.jpg`).

## Audited Claims & Verbatim Quotes

On the genome-wide and secondary CRISPR screens in K562 and HeLa cells, the paper states:

> Using the above strategy, we identified 25 putative L1 regulators at a 10% FDR cutoff, and 150 genes at a 30% FDR cutoff

> The secondary screen library included the following, non-comprehensive sets of genes (253 genes in total, ~10 sgRNAs per gene, plus 2500 negative control sgRNAs)

On individual sgRNA validation, RNA normalization controls, Northern blot analysis, and intronic L1 deletion assays, the manuscript reports:

> To validate the genome-wide screen hits, we infected clonal Cas9/L1-GFP K562 cells with individual sgRNAs

> See Table S3 for sgRNA sequences.

> Beta-actin mRNA was used as internal control within each RNA sample

> Deleting the target intronic L1 from CYP3A5 in K562 increases CYP3A5 expression, by RT-qPCR normalized to wild-type sample.

> Briefly, 15 μg of total RNA from K562 cells or H9 ESC cells was separated on the 0.7% formaldehyde agarose gel, capillary transferred overnight in 20× SSC to the Hybond N membrane (GE Healthcare), crosslinked with a Stratalinker (Stratagene), and hybridized with 32 P-labeled single-stranded DNA probes

On data deposition, funding, and financial competing interests, the end matter records:

> All sequencing data generated in this work has been deposited at GEO under the accession number: GSE95374 .

> This work was funded by Jane Coffin Childs Memorial Fund for Medical Research (N.L.), NSF DGE-114747 (C.H.L.), NIH R01HG008150 (M.C.B.), NIH 1DP2HD084069-01 (M.C.B.), NIH R01 GM112720 and Howard Hughes Medical Institute grants (J.W.).

> The authors declare no competing financial interests.

![L1 silencing mechanism and forensic verification architecture](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Ten Gate A kernel checks executed cleanly against canonical sources and passed with zero confirmed anomalies:

1. Spreadsheet forensics across `supp_table1.xlsx` (20,489 K562 rows and 20,515 HeLa rows), `supp_table3.xlsx` (70 sgRNA rows), and `supp_table4.xlsx` (38 oligonucleotide rows) detected zero formula-column literal overrides, zero precision mixtures, zero calcChain inversions, and zero duplicated row vectors.
2. Nucleotide reagent alignment verified the Table S4 `ACTB` qRT-PCR primer pair against `NM_001101.5` (59 bp amplicon), `CYP3A5` qRT-PCR primers against `NM_000777.5` (56 bp), `RABL3` qRT-PCR primers against `NM_173825.5` (50 bp), and `L1HS` Taqman primers against `X58075.1` (63 bp).
3. PDF provenance verification on both the 36-page PMC manuscript PDF (`Antenna House PDF Output Library 6.3.752`, Linux64) and the 1-page uncropped blot supplement (`Adobe PDF library 10.01`) confirmed valid font release history and zero hidden text or modern assistant traces.
4. Full-text LLM prompt-residue scanning across the PMC5774979 JATS XML text found zero conversational assistant artifacts.

External cross-checks corroborated these results. Recomputing correlation coefficients from `Table S2` reproduced the signed confidence-score `R^2` in Extended Data Fig. 2a (`0.6648` vs `0.66`) and Extended Data Fig. 2c (`0.2857` vs `0.29`). Log-odds confidence intervals in Extended Data Fig. 9a passed symmetry checks (`OR = 26.23 [23.66, 29.10]`, asymmetry `z = 0.0068`; `21.70 [19.75, 23.83]`, `z = 0.0055`; `122.53 [109.21, 137.43]`, `z = 0.0028`). Screening all 41 PMIDs in PubMed and all 41 DOIs in OpenAlex returned zero retractions, while reference 39 matched the standard Otsu (1979) thresholding paper. NCBI GEO confirmed `GSE95374` (`104` samples, `Mus musculus; Homo sapiens`), and ENA confirmed `PRJEB8620` plus `SRR2043329` and `SRR2043330` (`Homo sapiens`, `PRJNA285195`). Within the priority-profile cohort, three same-funder links carried confirmed findings elsewhere (`appl-pmc4348538` phantom citations, `appl-pmc5358512` nucleotide reagent mismatch, and `educ-pmc2830162` bounded distribution infeasibility), whereas sibling Wysocka and Swigut audit `prec-pmc7655526` also reproduced cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

To verify whether reported locus-specific transcriptional de-repression depended on antisense, off-target, or mismatched oligonucleotides, we aligned all Table S3 sgRNAs and Table S4 primers against GRCh38 genomic loci (`NC_000007.14`, `NC_000003.12`, `NC_000016.10`) and RefSeq transcripts (`XM_011545886.2`, `NM_001410893.1`, `NM_001796.5`). Because `CYP3A5`, `RABL3`, `DNAH3`, and `CDH8` sit on the chromosomal minus strand, chromosomal-plus-strand column labels reverse the sense/antisense column names for `CDH8` (235 bp) and `DNAH3` (162 bp); both pairs still amplify their intended double-stranded cDNA targets identically in random-hexamer qRT-PCR. Intronic deletion geometry on `CYP3A5` predicts an 8,213 bp wild-type amplicon and 1,718 bp deletion band, while `RABL3` predicts an 8,573 bp wild-type amplicon and a 392 bp deletion band matching the ~400 bp gel marker in Extended Data Fig. 10c. BLAST-short checks on all three `Neg_Ctrl` sgRNAs returned at most 16/19 nt identity against human RefSeq RNA. Cell lines `K562`, `HeLa`, and `H9` showed zero ICLAC misidentification conflicts.

## Falsification Checks & Alternative Explanations

Four automated or inspection flags required direct adversarial falsification before assigning a verdict:

1. Precheck figure clone alerts (`fig_clones=3`): Direct inspection of `nihms923470f12.jpg` (Fig. 2b), `nihms923470f4.jpg` (Ext Data Fig. 4d), `nihms923470f13.jpg` (Fig. 3e), and `nihms923470f10.jpg` (Ext Data Fig. 10b) ruled out improper reuse. The Fig. 2b vs Ext Data Fig. 4d matches are explicitly cross-referenced in the caption ("See also panel e and Fig. 2b"), showing DAPI+L1-GFP channels versus an ACTB+L1-GFP overlay of the same smFISH fields. The Fig. 3e vs Ext Data Fig. 10b pair reflects an intentionally reused `Ctrl MPP8` ChIP reference heatmap sorted identically (`n = 3,415`).
2. Uncropped blot scans and lab sweep: Visual inspection of all 29 embedded raster panels in `NIHMS923470-supplement-supp_figure.pdf`, including K562 and hESC `ACTB` and Northern `actin` controls (`p1_3_xref22` vs `p1_28_xref47`, `p1_8_xref27` vs `p1_9_xref28`, `p1_19_xref38` vs `p1_21_xref40`), confirmed distinct band contours, background grain, and handwritten ladder ticks. An automated lab sweep across 35 Wysocka PMC articles (80 figures, 627 subpanels) found zero cross-paper matches.
3. Spreadsheet row-pair matches in `supp_table2.xlsx`: Automated screening flagged exact 10-column numeric matches between `ERCC5` and `NPPB` in K562 and across zero-score subsets (`CXCL11`, `MORC1`, `NPPB`, `ZMYND11`; `DNMT3A`, `GNAQ`, `MORC4`, `NBN`, `PABPC1L`, `PURB`) in `(opt)-L1-G418R`. Direct cell inspection proved these are discrete CasTLE output grid ties (10 recovered elements, effect 0, score 0, identical 0.1-step 95% credible bounds) rather than duplicated records.
4. Federal grant attribution for `R01HG008150`: NIH RePORTER v2 returned Stephen Montgomery at Stanford University as contact PI rather than M.C.B.; PubMed publication links under `R01HG008150` (`PMID 27798611`) confirmed active Stanford Genetics collaboration between Montgomery and Bassik, while `DP2HD084069` (Bassik) and `R01GM112720` (Wysocka) matched directly. Note that main text rounds the secondary screen target count to 150 + 100 while Methods lists 253 total library genes (252 data rows in `Table S2`), and `Fig. 4d` annotates its lower `1 Kb Plus` crop boundary near `300` despite a 1,718 bp predicted `CYP3A5` deletion amplicon just below the upper `2,000`/`1,650` ladder bands.

## Limitations & Scope of Verdict

Re-execution did not process raw FASTQ files deposited in `GSE95374` (`104` samples), `PRJEB8620`, or `SRR2043329`/`SRR2043330`, nor were primary flow-cytometry FCS files or CasTLE alignment count tables bundled in the supplement. Publisher JATS XML (`NIHMS923470`) omits manuscript received and accepted dates (`review_timeline` retains only the December 6, 2017 online publication date), and the 10-page Nature reporting summary PDF was checked locally without public live-fetch bundling because S3 PDFs suffice for Gate A provenance. Within these documented boundaries, all ten kernel checks and external verifications reproduced cleanly.

## Reproduction steps

```bash
python tools/verify_audit.py prec-pmc5774979 --live-fetch
```
