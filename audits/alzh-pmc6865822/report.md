# Audit Report: Single-cell transcriptomic analysis of Alzheimer’s disease

- Work ID: `alzh-pmc6865822`
- Track: `alzheimers-neuro`
- DOI: `10.1038/s41586-019-1195-2`
- PMCID: `PMC6865822`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc6865822` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6865822&retmode=xml` (SHA-256: `5efbf29381da0db32743f83079c01ff4624bceb0293634e328f5c12023e95de5`)

Mathys et al. (Nature, May 2019) profile 80,660 droplet-based single-nucleus RNA-seq (snRNA-seq) transcriptomes from prefrontal cortex (Brodmann area 10) across 48 participants in the Religious Order Study (ROSMAP) cohort: 24 AD-pathology individuals and 24 no-pathology controls, balanced by sex (12 male and 12 female per group) and matched for age (median 86.7 vs. 87.1 years) and education (median 19.5 vs. 18 years). After quality filtering, 75,060 nuclei across 17,926 protein-coding genes entered clustering, and 70,634 nuclei remained after doublet removal. Differential expression identified 1,031 unique differentially expressed genes (DEGs) across six major cell types, alongside a 505-individual ROSMAP white-matter hyperintensity (WMH) MRI analysis. The canonical primary text is anchored to the NCBI PMC JATS XML record `pmc_pmc6865822`. External nucleotide sequence checks were anchored against versioned human RefSeq records (`NM_000791.4`, `NM_001290354.2`, `NM_001290357.2`, `NR_110936.2`, `NG_023304.1`, `NM_203401.2`, `NM_001301186.2`, `NM_206915.3`, `NM_001243131.1`, `NM_018476.4`, and `NG_077258.1`).

## Audited Claims & Verbatim Quotes

In the Results section (`sec[@id='S3']`), the authors report FACS-sorted NeuN-positive RT-qPCR validation for six neuronal DEGs shown in Figure 1c:

> "by fluorescence-activated cell sorting corroborated significant differential expression for five of the six genes tested, including up- and down-regulated genes ( Fig. 1c )."

In Methods (`sec[@id='S8']`, Isolation of neuronal nuclei, cDNA synthesis and RT-qPCR analysis), the authors list seven primer pairs (six target genes plus the `RPL13` reference gene):

> "cycler (BioRad) using SsoFast EvaGreen Supermix (BioRad, 1725202) and gene-specific primers (DHFR forward, CTGGACTATGTTCCGCCCAC; DHFR reverse, CTGGACTATGTTCCGCCCAC; STMN1 forward, ATACACTGCC TGTCGCTTGT; STMN1 reverse, CTTTTGACCGAGGGCTGAGA; MTRNR2L8 forward, ATTGACCTGCCCGTGAAGAG; MTRNR2L8 reverse, AGGGCCTG TGGACTTGTTAAG; LINGO1 forward, ACCGCATCAAAACGCTCAAC; LINGO1 reverse, CTAGCGGGATGAGCTTCAGG; NGFRAP1 forward, ATGGGCCATACCCAATAGGC; NGFRAP1 reverse, AGAGAGCTCC CCCATAAGGA; BEX1 forward, CGTCACTCGTGTCTCGCTAC; BEX1 reverse, CCATTACTCCTGGGCCTATCC; RPL13 forward, CCTTTCCGCT CGGCTGTTTT; RPL13 reverse, GGCCTTACGTCTGCGGATCT)."

In Extended Data Figure 10d (`sec[@id='S35']`) and Results (`sec[@id='S7']`), the authors report the ROSMAP WMH MRI sample breakdown:

> "cohort. d. , Intracranial volume-normalized white matter hyperintensities (wmh.icv) measures for female (n=399) and male (n=106) subjects and high- (female n=252, male n=63) and low-cog (female n= 147, male n=43) groups."

## Deterministic Forensic Verification

Deterministic verification using the `bio_reagent_forensics` nucleotide kernel (`nucleotide_reagent_mismatch` mode) confirms a `NUCLEOTIDE_REAGENT_MISMATCH` for the `DHFR` primer pair. Both `DHFR forward` and `DHFR reverse` are reported in Methods as the exact same 20-nt oligonucleotide `CTGGACTATGTTCCGCCCAC`. When aligned against canonical human `DHFR` transcript variant 1 (`NM_000791.4`, 3,919 nt), `CTGGACTATGTTCCGCCCAC` has zero matches on the sense strand (`forward_bound = false`) and a single reverse-complement match (`GTGGGCGGAACATAGTCCAG`) at nt 1,798 (`reverse_bound = true`), yielding `feasible = false` and `actual_amplicon_bp = null`.

Six additional deterministic checks on the same paper reproduced cleanly (`REPRODUCED_CLEAN`):
- `chk_stmn1_primer_clean`: `STMN1` primers bind `NM_203401.2` at nt 224 (sense) and nt 324 (antisense), yielding a 120 bp amplicon.
- `chk_lingo1_primer_clean`: `LINGO1` primers bind `NM_001301186.2` at nt 738 (sense) and nt 886 (antisense), yielding a 168 bp amplicon.
- `chk_ngfrap1_primer_clean`: `NGFRAP1` (HGNC `BEX3`) primers bind `NM_206915.3` at nt 327 (sense) and nt 458 (antisense), yielding a 151 bp amplicon.
- `chk_rpl13_primer_clean`: `RPL13` primers bind transcript variant 4 (`NM_001243131.1`) at nt 24 (sense) and nt 170 (antisense), yielding a 166 bp amplicon.
- `chk_wmh_cohort_contingency`: The 2x2 ROSMAP MRI table `[[252, 147], [63, 43]]` sums to row totals `[399, 106]` and grand total `505` with zero margin errors.
- `chk_llm_prompt_residue`: Scanning the JATS XML body outside quotation marks found zero LLM prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exponential PCR amplification of double-stranded cDNA requires two oppositely oriented primers: a sense-strand forward primer upstream (5') of an antisense-strand reverse primer on the target transcript. Because the reported `DHFR` forward and reverse entries repeat the identical antisense sequence `CTGGACTATGTTCCGCCCAC`, the pair supplies no sense-strand forward primer and cannot amplify `DHFR` exponentially; at best, linear single-primer extension from nt 1,798 occurs without geometric doubling. Under a minimal counterfactual correction, replacing `DHFR forward` with a distinct 20-nt sense-strand sequence positioned 70 to 200 bp upstream of nt 1,798 on `NM_000791.4` (for example, within nt 1,598-1,728) would restore convergent primer geometry (`forward_bound = true`, `reverse_bound = true`) and yield a standard qPCR amplicon. Notably, Figure 1c shows that `DHFR` is the only one of the six RT-qPCR genes that failed to reach statistical significance (`ns`, `P > 0.05`) despite showing strong positive snRNA-seq differential expression (`z > 10` in Ex and In, Fig. 1c-d).

## Falsification Checks & Alternative Explanations

Before confirming `NUCLEOTIDE_REAGENT_MISMATCH`, we tested alternative biological and annotation explanations:
- **Alternative isoforms and non-coding transcripts**: Alignment against all human `DHFR` RefSeq transcripts (`NM_000791.4`, `NM_001290354.2`, `NM_001290357.2`, and non-coding `NR_110936.2`) showed the same pattern: zero sense matches and a single reverse-complement hit at nt 1,798, 1,748, 1,682, and 1,621, respectively.
- **Genomic DNA or intronic binding**: Alignment against the complete 35,756 bp `DHFR` RefSeqGene genomic sequence (`NG_023304.1`) likewise returned zero sense matches and one reverse-complement match at nt 31,635.
- **Typographical copy-paste vs. laboratory assay defect**: A typographical duplication of the reverse sequence into the Methods forward-primer slot during manuscript preparation is indistinguishable from using an identical primer tube in the wet-lab assay using text alone; however, Figure 1c independently records that `DHFR` was the sole non-significant assay (`ns`) among the six tested genes.
- **Contrast checks on remaining primers**: For the remaining two Methods genes (`MTRNR2L8` and `BEX1`), `MTRNR2L8` primers match the RefSeqGene `NG_077258.1` locus in convergent orientation (nt 1,095 sense, nt 1,178 antisense, 104 bp amplicon), and `BEX1` forward shares an exact 16-nt 3' match at the `NM_018476.4` transcription start site (`ACTCGTGTCTCGCTAC`, nt 0) with a 4-nt 5' overhang upstream and convergent reverse binding at nt 154. Neither was flagged.

## Limitations & Scope of Verdict

This audit inspected the canonical JATS XML full text (`PMC6865822`), the ten cached article figure images (`nihms-1049060-f0001.jpg` through `f0010.jpg`), and NCBI RefSeq sequences for the seven RT-qPCR primer pairs listed in Methods. Ten external supplementary files (two PDFs and eight Excel workbooks listed in the PMC media manifest) and the Synapse snRNA-seq count matrices (`syn18485175`) were not downloaded or re-executed. Consequently, this verdict is strictly scoped to the verified `DHFR` primer-sequence contradiction in Methods (alongside Figure 1c's `ns` outcome) and the six clean primer and cohort-count checks; it does not evaluate raw sequencing matrices or make any inference about how the duplicated sequence entered the manuscript.
