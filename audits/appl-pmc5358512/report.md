# Audit of Fourgeaud et al. (2016): TAM Receptors Regulate Multiple Features of Microglial Physiology

Track: applied-econ
Target Work: appl-pmc5358512 (DOI: 10.1038/nature17630, PMCID: PMC5358512, Nature, 2016; published online 2016-04-06)
Overall Verdict: FINDING_CONFIRMED (NUCLEOTIDE_REAGENT_MISMATCH)
Verifier Model: antigravity-hourly
Audit Date: 2026-12-12 23:30 CST (America/Chicago)
Bundled Data License: CC0-1.0
Bundled Code License: Apache-2.0

In Extended Data Table 2 of Fourgeaud et al. (2016), the mouse NOS2 (iNOS) reverse RT-qPCR primer (`CTGAACTTGAGCGAGGAGCAG`) fails to bind the antisense strand of mouse Nos2 cDNA or genomic DNA because it was printed in the same sense orientation as the forward primer (`GCAAGCACCTTGGAAGAGGA`). Both sequences match the positive coding strand of Ensembl `ENSMUST00000018610` and NCBI RefSeq `NM_010927` (`1,578` nucleotides apart across exons 15 and 26), whereas the required reverse complement (`CTGCTCCTCGCTCAAGTTCAG`) has zero exact matches and at least `8` of `21` mismatches anywhere in mouse Nos2 mRNA. Eight remaining primer pairs in Extended Data Table 2, source-data Western blot PDF screening, olfactory bulb density statistics, editorial metadata, and prose screening reproduced cleanly.

## Target Work & Canonical Source Anchors

All checks used public archival records and canonical bioinformatics databases. Primary records include NCBI PMC JATS full-text XML (`PMC5358512`), PMC S3 supplement `NIHMS765141-supplement-supp_dataset.docx` (Extended Data Table 2 RT-qPCR primers), PMC S3 source-data PDF `NIHMS765141-supplement-supp_sourcedata.pdf` (`11` embedded blot PNGs), plain-text *Mus musculus* cDNA reference sequences fetched from Ensembl REST (`ENSMUST00000018610` for *Nos2* alongside the eight remaining target genes), and OpenAlex canonical and retraction records (`10.1038/nature17630`, marked not retracted).

JATS XML lists `11` authors (`Lawrence Fourgeaud` first; `Greg Lemke` last), zero handling-editor `<contrib>` entries, no manuscript received or accepted dates, and an online publication date of `2016-04-06`. In the academic-audit priority index, `appl-pmc5358512` shares NIH/HHMI funder links with prior confirmed findings (`clin-pmc12803734`, `clin-pmc9714926`, `ml-pmc7799216`, `educ-pmc2830162`, and `nutr-pmc12343919`) and same-author catalog entries (`prec-pmc13578243` and `prec-pmc8102389`). None of those prior statistical or trial-registry verdicts share the nucleotide reagent mechanism identified here, and they reflect catalog funder metadata only. The `consigliere` MCP server was inactive during this run.

## Audited Claims & Verbatim Quotes

Check `chk_nos2_primer_mismatch` anchors Materials and methods section `/pmc-articleset/article/body/sec[1]/sec[9]`:

"Quantitative PCR was run in a 384-well plate format on a ViiA 7 Real-Time PCR System (Applied Biosystems) with 2× SYBR Green PCR Master Mix (Applied Biosystems). Primers are in Extended Data Table 2."

Figure 4a and Extended Data Figure 8c report RT-qPCR inflammatory marker expression including `iNOS` across spinal cord, spleen, and brain (`//fig[@id='F4']/caption`):

"Comparison of the mean expression (± SEM) of the indicated inflammatory mediator/marker mRNAs in the spinal cords of 3 WT and 3 Thy1-Syn hA53Ttg ( Syn hA53Ttg ) mice at 8-10 months."

Extended Data Table 2 (`NIHMS765141-supplement-supp_dataset.docx`, row 3) states the `NOS2` primer pair as forward `GCAAGCACCTTGGAAGAGGA` and reverse `CTGAACTTGAGCGAGGAGCAG`, normalized to `CyclophilinA`. Clean control checks anchor the same RT-qPCR methods passage, Figure 4 caption, and Statistical analyses / full-text JATS XML.

## Deterministic Forensic Verification

![NOS2 primer orientation defect in PMC5358512](diagrams/mechanism.svg)

| Audited Target | Published Specification | Recomputed Result | Verdict / Status |
| --- | --- | --- | --- |
| NOS2 (Nos2) Primers | F: GCAAGCACCTTGGAAGAGGA / R: CTGAACTTGAGCGAGGAGCAG | rc(R) absent (min 8/21 mm); R is + strand at +1,578 nt | NUCLEOTIDE_REAGENT_MISMATCH |
| Other 8 qPCR Pairs | CD11b, CD11c, C1Qa, IL1beta, TNFalpha, IL6, IL10, CyclophilinA | 8 of 8 bind opposite strands (75 to 186 bp) | REPRODUCED_CLEAN (in repro.py) |
| Source Data PDF (11 PNGs) | Fig. 4c and Ext. Data Fig. 8d raw blots | 0 cloned XObjects; 0 white masks; 0 splice discontinuities | REPRODUCED_CLEAN |
| OB Cellular Density | WT 87.7 +/- 2.2 vs DKO 99.8 +/- 2.4 (n=6), p = 0.004 | Student t = 3.7165, df = 10, two-sided p = 0.003998 | REPRODUCED_CLEAN (in repro.py) |
| Editorial & Text Controls | Published 2016-04-06; no LLM boilerplate | 0 timeline defects; 0 residue hits | REPRODUCED_CLEAN |

Running the `bio_reagent_forensics` verifier against canonical *Mus musculus* `Nos2` cDNA (`ENSMUST00000018610`, `4,192` nt) confirms `forward_bound = true` (`GCAAGCACCTTGGAAGAGGA` at cDNA position `1965` in exon 15) and `reverse_bound = false`, yielding verdict `NUCLEOTIDE_REAGENT_MISMATCH`. Inside the network-isolated `repro.py` sandbox, automated parsing of `NIHMS765141-supplement-supp_dataset.docx` confirms `8` of `9` primer pairs (`Itgam` `75` bp, `Itgax` `154` bp, `C1qa` `134` bp, `Il1b` `177` bp, `Tnf` `186` bp, `Il6` `146` bp, `Il10` `82` bp, `Ppia` `167` bp) bind canonical coding and antisense strands cleanly, while `NOS2` uniquely fails.

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting the raw reverse sequence string (`CTGAACTTGAGCGAGGAGCAG`) reveals why `NOS2` failed antisense alignment: the published `21`-nucleotide reverse oligo is a literal substring of the coding (`+`) sense strand at cDNA nucleotides `3543` to `3563` inside exon 26 (`11,664` genomic base pairs downstream of exon 15 on chromosome 11). If the user omitted reverse-complementation when copying the reverse primer from exon 26 (whose correct antisense primer is `5'-CTGCTCCTCGCTCAAGTTCAG-3'`), the synthesized oligonucleotide aligns in parallel with the forward primer (`+` / `+` orientation) rather than converging (`+` / `-`), preventing exponential PCR amplification.

## Falsification Checks & Alternative Explanations

All three Ensembl *Mus musculus* `Nos2` transcripts (`ENSMUST00000018610`, `ENSMUST00000214397`, and `ENSMUST00000208783`), NCBI RefSeq `NM_010927.4` (`4,164` nt, showing identical sense coordinates `1965` and `3543`), the full `39,468`-bp *Nos2* genomic locus (`ENSMUSG00000020826`), rat *Nos2*, and human *NOS2* were checked; none contains an exact antisense target for `CTGAACTTGAGCGAGGAGCAG`. Across `ENSMUST00000018610`, the closest antisense Hamming match requires `8` mismatches out of `21` nucleotides (`pos 2666`). Visual and programmatic checks on Figure 4d and Extended Data Figure 8e confirm that their shared green Iba1 channel is explicitly disclosed in the Extended Data Figure 8e caption ("in these same cells"), while Figure 2b (`n = 6` vs `n = 6`, Mann-Whitney `p = 0.002`) matches the exact two-tailed non-overlapping rank minimum (`2 / 924 = 0.00216`).

## Limitations & Scope of Verdict

This audit establishes a documented sequence-reporting error in the published Extended Data Table 2 `NOS2` reverse primer, which renders the published primer specification non-functional for amplifying mouse `Nos2`. Whether wet-lab experiments used a corrected antisense oligo (`CTGCTCCTCGCTCAAGTTCAG` or a shorter amplicon) that was mis-transcribed when compiling the supplement cannot be determined from public records alone, because raw qPCR Ct/melt-curve files and confocal stacks are not deposited.
