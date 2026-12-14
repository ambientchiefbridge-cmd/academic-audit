## Target Work & Canonical Source Anchors

This audit examines "Loss of Extreme Long-Range Enhancers in Human Neural Crest Drives a Craniofacial Disorder." by Hannah K. Long, Joanna Wysocka, and 20 co-authors, published online in Cell Stem Cell on September 28, 2020 (print November 5, 2020, DOI 10.1016/j.stem.2020.09.001, PMCID PMC7655526, PMID 32991838, OpenAlex ID W3088385305). The study identifies human cranial neural crest cell (hCNCC) enhancer clusters EC1.45 and EC1.25 located 1.45 Mb and 1.25 Mb upstream of SOX9 inside the Pierre Robin sequence (PRS) locus, demonstrates SOX9 allelic imbalance upon CRISPR deletion in H9 human embryonic stem cells (hESCs), implicates Coordinator motifs and TWIST1 binding, and models mandibular sensitivity in Sox9 and mEC1.45 mutant mice.

All checks anchor to the canonical NCBI JATS XML record (SHA-256 `96a1dde0ef018f2500eee9eb5a6e1f100969c485f5ed800b900b66d68448b4d9`), the supplementary Excel workbook Table S5 (`mmc2.xlsx`, SHA-256 `52feda5579ec2a8b9b94d9291ae72a394a8267d7391be09cae65648ea065c34d`), and canonical Ensembl human cDNA reference sequences (`ENST00000245479` for SOX9, `ENST00000380518` for COL2A1, and `ENST00000215832` for MAPK1), alongside local inspection of Document S1 (`mmc1.pdf`, Figures S1-S7 and Tables S1-S4) and all eight main figure blobs.

## Audited Claims & Verbatim Quotes

Key Resources Table and STAR Methods cite `mmc2.xlsx` as the master sequence inventory:

> Primers for qRT-PCR, CRISPR-Cas9, LNA probes, see Table S5 This paper

> To evaluate the chondrogenic differentiation, we performed qRT-PCR for two independent experiments, and assessed the differentiation from P4 hCNCCs to Day 9 of chondrogenic differentiation.

> COL2A1 is an early marker of the chondrocyte lineage, while ACAN is a marker of overtly differentiated chondrocytes.

On enhancer deletion phenotypes and allele-specific expression, the Results state:

> In contrast, enhancer deletion was associated with a striking allelic skew in SOX9 expression, indicating that loss of EC1.45 or EC1.25 disrupted normal regulation of SOX9

In the backmatter and notes, the paper records its competing interests and publication dates:

> J.W. is a member of the CAMP4 scientific advisory board and ISSCR board of directors. J.R.H. and J.O.J.D. are founders and on the board of directors of Nucleome Theraputics.

> Published: September 28, 2020

![Verification architecture, SOX9 TAD reagents, Figure 6F falsification, and registry checks](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Six deterministic Gate A checks ran against SHA-256-verified canonical files and passed cleanly with zero anomalies:

1. Spreadsheet XML forensics (`mmc2.xlsx`): Inspection across all six visible sheets (`Primers`, `Mouse sgRNAs`, `Human sgRNAs`, `Capture-C probes`, `Synthesized DNA sequences`, and `PRS enhancer loci`) detected zero formula-column literal overrides, zero precision mixtures, zero calcChain order inversions, and zero cloned microdata rows. A single non-data formula (`=UPPER(B8)`) in `Mouse sgRNAs!B14` points to an empty cell (`B8`).
2. Nucleotide reagent checks (`SOX9`, `COL2A1`, `MAPK1`): Automated alignment confirmed exact primer matches in Ensembl human cDNA sequences with expected amplicons of 140 bp (`SOX9`, `ENST00000245479`), 183 bp (`COL2A1`, `ENST00000380518`), and 115 bp (`MAPK1`, `ENST00000215832`).
3. LLM prompt residue check: Scanning full JATS XML text confirmed zero conversational AI assistant artifacts outside quotes.
4. Editorial timeline check: JATS history metadata records receipt on 2020-01-31, revision on 2020-06-09, acceptance on 2020-09-02, and print publication on 2020-11-05 (215-day turnaround).

Independent cross-checks outside the automated kernel gates corroborated these results. UCSC `hg19` and `mm10` genome alignments verified `BMP2` (119 bp) and `ACAN` (107 bp) qPCR primers, plus minus-strand genomic orientation labeling for `ACTB` (111 bp) and `SOX5` (`ENST00000451604`, 91 bp). All four mouse sgRNAs, four human sgRNAs, `mEC1.45` genotyping primers (384 bp wild-type, 251 bp Founder 1, 193 bp Founder 2), both human and mouse 3' UTR ddPCR primers and LNA probes, all 14 Capture-C oligos, and `Wildtype_peak1-peak2` and `min2` inserts matched reference sequences. Queries of NCBI GEO/BioProject confirmed `GSE145327` (`Homo sapiens`, 80 samples) and `PRJNA648128` (H9 linked-read phasing). NIH RePORTER v2 confirmed all seven acknowledged NIH awards (`U01DE024430`, `R35GM131757`, `F32DE026950`, `U01DE024427`, `R01DE028599`, `S10OD018220`, `S10OD023497`). PubMed `esummary` screening of all 109 PMID-linked references and inspection of the six non-PMID software and clinical citations identified zero retractions.

## Counterfactual Mechanism & Sensitivity Analysis

To check reported clinical comparisons in `Table S4` (`mmc1.pdf`, page 19), two-sample Student's `t`-tests were recomputed from published means, standard deviations, and sample sizes. For Volk et al. (2020, n=24 per group), mandibular body length (35.3 SD 3.3 vs 39.3 SD 3.2 mm) gives `t = 4.263`, `df = 46`, `p = 9.91e-05`, consistent with `P < .001`. Ramus height (16.7 SD 1.9 vs 17.3 SD 1.6 mm) yields Student's `t = 1.183`, `p = 0.2427`, whereas Volk et al. applied both Wilcoxon rank sum and 2-sample t tests and reported `P = .346`. For Suri et al. (2010, n=34 per group), recomputed Student's `t` values for ramus height (`t = 3.483`, `df = 66`, `p = 0.000886`) and mandibular body length (`t = 10.260`, `p = 2.67e-15`) both support `P < 0.001`.

In human `ACTB` and `SOX5` qRT-PCR primer sets (`Table S5`), both genes reside on the chromosomal minus strand, and the columns labeled Forward and Reverse align with the chromosome plus strand relative to mRNA orientation. In standard random-hexamer or double-stranded cDNA PCR, amplification depends only on opposite-strand pairing, so both primer pairs still yield their 111 bp and 91 bp products.

## Falsification Checks & Alternative Explanations

Automated precheck flagged one intra-figure image pair inside `gr6.jpg` (Figure 6F, `box_a = [12, 221, 134, 375]` vs `box_b = [137, 221, 258, 375]`, precheck `ssim = 0.831952`, `highpass_ncc = 0.8138`, `ransac_inliers = 113`). Direct visual inspection of the full Figure 6 raster and scaled crop overlays ruled out data duplication. Both regions contain schematic vector cartoons illustrating the `CFW` (`Wnt1::Cre2;Sox9F/+`) and `CFD` (`Wnt1::Cre2;Sox9F/mEC1.45del`) mouse crosses, with pixel differences (`mean |diff| = 26.033`) at the `CFD` allele `D` enhancer deletion marker and genotype labels. Visual inspection of main figures (`fx1.jpg`, `gr1.jpg` to `gr7.jpg`) and `mmc1.pdf` figures (`S1-S7`) found that shared embryos in Figure S3 are labeled by footnotes pointing back to Figure 2E.

Three minor clerical discrepancies appeared in the supplementary PDF (`mmc1.pdf`), none affecting scientific conclusions. First, Table S1 lists `3` LacZ-positive `Mouse mEC1.45` E9.5 embryos while Table S2 reports `5/5` (`FNP`) and `4/5` (`FL`) at E9.5 (both satisfy the `>= 3` reproducibility rule). Second, Table S4 prints `Susarla, 2018` whereas bibliography entry `bib93` and PubMed (`PMID 28407354`) record `2017`. Third, Figure S7B labels an inset `from Figure 7A` rather than `Figure 6B`.

## Limitations & Scope of Verdict

Re-execution did not extend to processing raw FASTQ sequencing files in `GSE145327` or `PRJNA648128`, nor to regenerating Procrustes morphometric PCA plots because raw microCT coordinate matrices and R code were not bundled with `mmc2.xlsx`. Parametric NHST kernel checks were omitted from `proof.json` because figure legends report ANOVA and Hotelling `p`-values without accompanying `F`-statistics or degrees of freedom. Within these bounds, all six deterministic checks pass cleanly (`REPRODUCED_CLEAN`), with only the minor supplemental typographical notes documented above.

## Reproduction steps

```bash
python tools/verify_audit.py prec-pmc7655526 --live-fetch
```
