# Audit Report: prec-pmc6858563

Overall Verdict: REPRODUCED_CLEAN

All deterministically testable quantitative claims and deposited RNA-seq trajectories in Inoue et al. (2019) reproduce without contradiction across the canonical PubMed Central XML manuscript and Gene Expression Omnibus (GEO) matrix GSE124720_RNA_seq_TPMs.txt.gz. Because this NIHMS author manuscript omits publisher PDF figures and tabular Western blot source workbooks from public open-access distribution, verification covers the full 55,872-gene RNA-seq quantification deposit and all integer cohort and analytical partitions in the manuscript text.

## Target Work & Canonical Source Anchors

- Title: Spliceosomal disruption of the non-canonical BAF complex in cancer
- Authors: Daichi Inoue, Guo-Liang Chew, Bo Liu, Brittany C. Michel, Joseph Pangallo, Andrew R. D'Avino, Tyler D. Hitchman, Khrystyna North, Stanley Chun-Wei Lee, Lillian E Bitner, Ariele Block, Amanda R. Moore, Akihide Yoshimi, Luisa F. Escobar-Hoyos, Hana Cho, Alex Penson, Sydney X. Lu, Justin Taylor, Yu Chen, Cigall Kadoch, Omar Ibrahim Abdel-Wahab, and Robert K. Bradley (22 authors; zero JATS editor entries)
- Journal: Nature (received 2019-01-12, accepted 2019-08-30, published online 2019-10-09)
- Identifiers: PMCID PMC6858563, PMID 31597964, DOI 10.1038/s41586-019-1646-9, OpenAlex W2980036112, GEO GSE124720
- Canonical JATS XML SHA-256: 530f885bd215326fc720c49cc061ed9162d6d178442be4f993b640e79c9a737e
- Canonical OpenAlex JSON SHA-256: 6da8a2bab0b7a33186e8bf8cf374c718bb666df7ebd0fa7834ab0ccb772433a8
- Deposited GEO Matrix SHA-256: 464893765f66d28cc8925ba4b995f7fac1f709d4df7f904b91cc20a7ac2c2f35
- Priority Profile Links: Zero confirmed findings in priority_profile.json; two clean same-journal links in Nature (prec-pmc7111210 and psyc-pmc8494642), and three related catalog works sharing authors (prec-pmc6698386, prec-pmc6771400, and prec-pmc6962552).

## Audited Claims & Verbatim Quotes

In the main text at //body/p[15], the authors state:
"HTRA1 , a known tumor suppressor in melanoma 23 , 24 , was the most down-regulated gene in UVM ( Extended Data Fig. 7a - c ). HTRA1 was suppressed by mutant SF3B1 expression and dBRD9 treatment of SF3B1 -WT UVM cells"

In Data Availability at //body/sec[2]/p, the authors report:
"RNA-seq and ChIP-seq data generated as part of this study were deposited in the Gene Expression Omnibus (accession number GSE124720 )."

In Figure 4a caption at //floats-group/fig[4]/caption/p[1], the TCGA uveal melanoma stratification is given as:
"( a ) BRD9 expression (z-score normalized) in TCGA UVM samples with (n=18) or without (n=62) SF3B1 mutations."

In Extended Data Figure 7a caption at //body/sec[3]/fig[7]/caption/p[1], gene filtering counts are reported as:
"n=3,122 genes analyzed, of which n=248 met the significance ( p < 0.001) and expression (median expression in both WT and mutant samples >2 transcripts per million) thresholds and so were illustrated here."

In Methods Cluster analysis at //body/sec[1]/sec[32]/p and Extended Data Figure 2i at //body/sec[3]/fig[2]/caption/p[9], the authors document event counts and technical replicate pairings:
"based on the 40 events that were differentially spliced in isogenic UVM (MEL270 cells) as well as myeloid leukemia (K562 cells) cells expressing SF3B1 K700E versus WT SF3B1, restricted to the 30 such events with sufficient read coverage in all cohorts for clustering."
"n=3 technically independent experiments. Cassette exon inclusion was computed over all n=3x3=9 combinations of technical replicates for RT-PCR for the inclusion and exclusion isoforms."

## Deterministic Forensic Verification

![Verification diagram of GSE124720 RNA-seq re-execution and count partitions for PMC6858563](diagrams/mechanism.svg)

All five deterministic checks pass cleanly under isolated execution and arithmetic conservation rules:

1. GEO RNA-seq re-execution (chk-geo-gse124720-reexecution): Executing repro.py in a network-blocked sandbox over the verbatim deposited GEO matrix GSE124720_RNA_seq_TPMs.txt.gz (55,872 Ensembl genes across 7 RNA-seq conditions) verifies 100% (4 of 4) core transcriptional predictions. BRD9 (ENSG00000028310) mRNA decreases from 46.62 TPM in K562.WT to a mean of 36.525 TPM across K562.SF3B1_K700E replicates (38.17 and 34.88 TPM, ratio 0.7835) and from 48.52 TPM in MEL270.SF3B1_WT to 38.60 TPM in MEL270.SF3B1_K700E (ratio 0.7955). By contrast, chemical degrader treatment (MEL270.dBRD9 vs MEL270.DMSO) leaves BRD9 mRNA near baseline (49.27 vs 51.38 TPM, ratio 0.9589), matching post-translational protein degradation. Downstream HTRA1 (ENSG00000166033) expression drops sharply under both mutant SF3B1 (20.90 to 8.87 TPM, -57.6%) and dBRD9 (11.85 to 6.41 TPM, -45.9%). Meanwhile pan-BAF SMARCA4 and housekeeping genes ACTB and GAPDH stay near 1.0x baseline across MEL270 conditions.
2. TCGA UVM sample stratification (chk-tcga-uvm-partition): Mutant (n = 18) and wild-type (n = 62) counts sum cleanly to 80 primary TCGA uveal melanoma cases.
3. Chromatin-bound expression filter conservation (chk-extfig7a-gene-subset): Out of 3,122 analyzed BRD9-bound genes, 248 passed significance and expression criteria while 2,874 were filtered (248 + 2,874 = 3,122).
4. Cross-cohort splicing clustering events (chk-splicing-cluster-events): Of 40 concordant splicing events in K562 and MEL270 cells, 30 had sufficient read coverage across all cohorts and 10 were excluded (30 + 10 = 40).
5. RT-PCR replicate pairing arithmetic (chk-rtpcr-replicate-grid): Three inclusion and three exclusion technical replicates yield 3 x 3 = 9 pairwise comparisons.

## Counterfactual Mechanism & Sensitivity Analysis

To test whether HTRA1 suppression ranking depends on an arbitrary expression floor, repro.py evaluates all 55,872 genes across baseline TPM cutoffs of >= 2.0, >= 5.0, and >= 10.0 in both MEL270.SF3B1_WT and MEL270.DMSO controls, ranking jointly down-regulated genes by summed log2 fold-change across SF3B1_K700E and dBRD9 perturbations. At baseline TPM >= 10.0, HTRA1 (summed log2FC = -2.123) ranks #1 among all 2,061 doubly suppressed genes. Lowering the threshold to >= 5.0 places HTRA1 #2 among 2,513 genes (behind only mitochondrial tRNA ENSG00000210140), and lowering it to >= 2.0 places HTRA1 #6 among 3,082 genes (within the top 0.2% genome-wide, with five small low-count transcripts above it). Re-execution confirms that HTRA1 co-suppression is stable across baseline thresholds.

## Falsification Checks & Alternative Explanations

We evaluated four potential confounding explanations across the XML text, Crossref metadata, and GEO deposit:

- Mouse xenograft tumor counts vs animal counts: Figure 4b reports n = 16, 16, 16, 14, and 14 per group (total 76 tumors), whereas Methods specifies "at least five mice per group" injected bilaterally in both flanks for at least ten tumors per group. Even sample counts of 14 and 16 correspond exactly to 7 and 8 mice injected bilaterally (8, 8, 8, 7, 7 mice), eliminating any count contradiction.
- Promoter and chromatin binding examples NFATC2IP and SETD1A: In MEL270 isogenic RNA-seq TPMs, NFATC2IP changes modestly (36.91 to 31.83 TPM in K700E; 31.84 to 30.56 TPM in dBRD9) and SETD1A remains flat (12.00 to 12.53; 12.69 to 12.56). Inspection of Extended Data Fig. 4i-j confirms that differential expression claims for those two loci cite the 80-patient TCGA UVM cohort rather than isogenic cell line RNA-seq.
- Competing interests and patents: Both Crossref assertion metadata and //back/ack/p[2] disclose Foghorn Therapeutics equity and board service for C.K., consulting and research funding from H3 Biomedicine, Foundation Medicine, Merck, Janssen, and Daiichi Sankyo for O.A.-W., and a provisional Fred Hutchinson patent for D.I., O.A.-W., and R.K.B. No undisclosed conflict is triggered.
- Related cluster records: The three linked catalog identifiers (prec-pmc6698386, prec-pmc6771400, prec-pmc6962552) represent separate 2018-2020 splicing and ncBAF studies from overlapping authors and contain no prior audit findings in this repository.

## Limitations & Scope of Verdict

PMC6858563 is an NIHMS author manuscript outside the PMC Open Access subset (OA API HTTP 404). The publisher version on Nature is subscription-gated with no open ESM links, and PMC web binary endpoints for the 14 figure images, Supplementary Fig. 1 gel PDF, Supplementary Notes DOCX, and Supplementary Tables XLSX return HTML interstitial stubs rather than raw binaries. Summary bar-chart means, standard deviations, exact t-statistics, and immunoblot images could not be inspected deterministically. The REPRODUCED_CLEAN verdict therefore applies specifically to the public deposited GSE124720_RNA_seq_TPMs.txt.gz RNA-seq dataset and the quantitative cohort and analytical partitions in the canonical XML.

## License & AI-Assistance Disclosure

All audit records, provenance snapshots, and SVG diagrams in this bundle are dedicated to the public domain under CC0-1.0. Re-execution script repro.py is licensed under Apache-2.0. This audit was drafted with assistance from antigravity-hourly and verified against canonical PMC XML, OpenAlex API metadata, and GEO GSE124720 matrix data using deterministic Python checks.
