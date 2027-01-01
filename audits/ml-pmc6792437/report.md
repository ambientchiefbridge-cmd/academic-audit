# Audit Report: Nitrogen-fixing populations of Planctomycetes and Proteobacteria are abundant in surface ocean metagenomes.

- Work ID: `ml-pmc6792437`
- Track: `ml-compbio`
- DOI: `10.1038/s41564-018-0176-9`
- PMCID: `PMC6792437`
- Journal: Nature microbiology

## Target Work & Canonical Source Anchors

- `pmc_pmc6792437` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6792437&retmode=xml` (SHA-256: `8a56870b62c2d0f0697fb8d1837d0b892ab35942d16fb36478af81058f39134e`)

The target is a 2018 metagenomics study of 93 TARA Oceans metagenomes (61 surface samples and 32 deep chlorophyll maximum samples). The authors co-assembled reads into 12 metagenomic sets, binned them, and report 957 non-redundant metagenome-assembled genomes (MAGs) with 2,288,202 genes. The paper identifies nine nitrogen-fixing populations (HBD-01 to HBD-09), seven Proteobacteria and two Planctomycetes, and reports their relative abundance across ocean regions. The canonical source is the JATS XML retrieved from PubMed Central. The supplementary files (14 files listed in the cache) were not downloaded, and the figure images were not read. Crossref lists a published correction dated 2018-07-24; the correction text was not retrieved.

## Audited Claims & Verbatim Quotes

The audit covers the count statements in the Results section that can be recomputed from printed values, and it compares two printed lists with the totals they relate to.

The first list is the taxonomic breakdown of the MAGs. The text states that the MAGs belong to the domains Bacteria ( n = 820), Eukarya ( n = 72) and Archaea ( n = 65). It then states that the bacterial and archaeal MAGs "resolved to the phyla Proteobacteria ( n = 432), Bacteroidetes ( n = 113), Euryarchaeota ( n = 65), Verrucomicrobia ( n = 65), Planctomycetes ( n = 43), Actinobacteria ( n = 37), Chloroflexi ( n = 34), Candidatus Marinimicrobia ( n = 27)", followed by "Acidobacteria ( n = 6), Cyanobacteria ( n = 6), Spirochaetes ( n = 5), Firmicutes ( n = 2), Ignavibacteriae ( n = 1) and diverse members of the Candidate Phyla Radiation ( n = 4)". The bacterial phylum counts in this list sum to 775, against a printed bacterial total of 820.

The second list is the gene count. The text states that "A total of 42,193,607 genes were identified in scaffolds longer than 1,000 nucleotides", that the 957 MAGs contain "2,288,202 genes", and that the "remaining ‘orphan’ scaffolds" contain "39,510,139 genes". The parts sum to 41,798,341, against a printed total of 42,193,607.

Other statements were compared with the tables and with their own denominators. The text states that the non-redundant collection "encompassed only 5.42% of the genes in our metagenomic assembly outputs", and that "We could assign only 6.33% of the bacterial and archaeal MAGs to described genera". It also states that "2.11 billion quality controlled reads (6.84% of the data set)" were recruited. Table 1 (genomic features of the nine HBDs and their redundant replicates) was compared with the text for lengths, GC range, region counts, completion values and replicate lengths.

## Deterministic Forensic Verification

Fifteen statements were compared. Thirteen reproduce. The other two are lists that fall short of a total without the paper saying that they are complete; they are not sealed, for the reasons given below.

- Domain total: 820 + 72 + 65 = 957, equal to the printed non-redundant MAG count. Reproduces; sealed as chk-1 (`supplement_conservation`).
- Bacterial phylum list: the 13 bacterial phylum counts sum to 775 against the printed bacterial total of 820. Shortfall 45 MAGs, which is 5.5% of the printed total. Unsealed: the paper does not state that every bacterial MAG was placed in a phylum.
- Archaeal phylum count: Euryarchaeota (n = 65) equals the printed archaeal total (n = 65). Reproduces.
- Gene counts: 2,288,202 + 39,510,139 = 41,798,341 against the printed total of 42,193,607. Shortfall 395,266 genes, which is 0.937% of the printed total. Unsealed: a third group of scaffolds, the 120 redundant MAGs, is described but its gene count is not printed.
- Non-redundant share: 2,288,202 / 42,193,607 = 5.423%, printed as 5.42%. Reproduces; sealed as chk-2 (`contingency`).
- Archaea-and-bacteria denominator: 56 / 885 = 6.328%, printed as 6.33%, which reproduces only if the denominator is 885 (820 + 65). The count 56 is not printed; it is inferred from the percentage. A denominator of 820 alone does not reproduce the printed value for any integer count.
- Reads share: 2.11 billion / 30.9 billion = 6.83%. The printed value is 6.84%. Using the rounding bounds (2.105 to 2.115 over 30.85 to 30.95), the ratio lies between 6.80% and 6.86%, which contains the printed value. Reproduces within rounding.
- Ocean assignment of the nine HBDs from Table 1: six Pacific (HBD-01, -02, -04, -05, -08, -09), two Atlantic (HBD-06, -07) and one Indian (HBD-03). The text states six, two and one. Reproduces.
- HBD-06 replicate lengths in the text (5.49 Mbp, and 5.56, 5.33 and 5.29 Mbp for PON, PSW and PSE) match Table 1. Reproduces.
- HBD-08 completion, 33.5%, matches Table 1. Reproduces.
- Length and GC: the text states up to 6 Mbp and GC from 50% to 58.7%. Table 1 gives a maximum of 6.00 Mbp and GC from 49.98% to 58.72%, which round to those values. Reproduces within rounding.
- Redundant MAG count: 957 non-redundant plus 120 redundant gives 1,077, which matches the Supplementary Table 5 description in the text. Reproduces.
- Metagenome count: 61 surface plus 32 deep chlorophyll maximum gives 93. Reproduces.
- Nitrogen-fixing MAG count in the Figure 2 caption: nine HBDs, five redundant replicates and one Candidatus Atelocyanobacterium MAG give 15. Reproduces.
- Proteobacterial and Planctomycetes HBDs: seven and two, as stated in the text and Figure 3 caption. Reproduces.

Kernel run summary: 2 checks were run and sealed, and both reproduce. The Table 1 values cited in the text were compared; the other Table 1 values (completion and redundancy, GC and contig counts) were not recomputed because no printed total ties them to a sum.

Not checkable from the cached text: the Welch's test P values, the 81.4% share of 17.8 million reads in the Pacific Ocean, the per-metagenome relative abundances, and the unknown-function percentages, because those values are in supplementary tables or figure images that were not downloaded.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The phylum list covers 94.5% of the printed bacterial total (775 / 820). It would close if 45 bacterial MAGs (derived) had no phylum assignment, or belonged to phyla the text does not list. Both printed values are integer counts, so the gap is not a rounding effect.

The gene counts would close if the excluded redundant MAGs held 395,266 genes (derived). Divided over 120 redundant MAGs, that is about 3,294 genes each (derived). The 957 retained MAGs average about 2,391 genes each (2,288,202 / 957, derived), and the five redundant replicates in Table 1 are 3.14 to 5.68 Mbp long, which is larger than the printed bacterial average of 2.26 Mbp. A gap of this size is therefore what one would expect if the genes of the redundant MAGs are in neither printed count.

Sensitivity of the headline result: neither count is used in the relative-abundance calculations, which use read recruitment against the MAG collection. The orphan gene count sets the scope of the secondary nifH search.

If a sealed value changed, the checks would respond as follows. Changing any one domain count by 1 breaks the sum to 957. The printed 5.42% holds for MAG gene counts from about 2,284,784 to 2,289,003 against the printed total (derived).

## Falsification Checks & Alternative Explanations

The phylum list was first considered as a discrepancy. The text says that the MAGs "resolved to the phyla" in the list, which can be read as covering all of them, and it does not mention unassigned MAGs. However, it does not say that the list is complete, and the same paragraph says that only 6.33% of the bacterial and archaeal MAGs could be assigned to described genera, so incomplete assignment is part of the paper's own account. The curated taxonomy of each MAG is in Supplementary Table 4, which was not downloaded. A list that is not declared to be complete cannot be tested as a partition.

The gene counts were also first considered as a discrepancy. The Results state that the "initial binning results included 120 redundant MAGs" that "are not present in our final collection of 957 non-redundant MAGs". Scaffolds in those bins are not among the 957 MAGs, and they are not clearly among the "remaining ‘orphan’ scaffolds" either, since they had been binned. The total then has three parts, of which two are printed, so the sum of two cannot be held against it.

The 6.84% reads share reproduces within rounding, and the 5.42% and 6.33% shares reproduce at printed precision. Two readings of the 6.33% denominator were tried; only 885 (Bacteria plus Archaea, as the sentence says) gives the printed value.

## Limitations & Scope of Verdict

This audit covers the cached JATS XML for PMC6792437. The 14 supplementary files were not downloaded, the figure images were not read, and Supplementary Tables 2, 3, 5 and 10 were not opened. The Crossref correction dated 2018-07-24 was noted but its text was not retrieved, so this audit does not say whether that correction touches these counts.

The verdict is limited to the two sealed count checks and the other printed comparisons listed above. The audit does not assess the phylogenomic trees, the functional network, the nifH phylogeny, the ddPCR assays, or the read-recruitment abundance model, because those outputs are not reproducible from the printed text alone.

A reader who wants to settle the two unsealed gaps would need Supplementary Table 4 for the phylum assignments and the gene counts of the redundant MAGs.

The headline abundance result is not reopened by this verdict, and the audit makes no statement about whether the paper's conclusions are correct.
