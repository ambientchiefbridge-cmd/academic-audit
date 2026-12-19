# Audit Report: ml-pmc7593591 (phyloFlash)

## Target Work & Canonical Source Anchors

Target article: Harald R Gruber-Vodicka, Brandon K B Seah, and Elmar Pruesse, "phyloFlash: Rapid Small-Subunit rRNA Profiling and Targeted Assembly from Metagenomes," mSystems (Sep-Oct 2020), DOI https://doi.org/10.1128/msystems.00920-20, PMCID PMC7593591, PMID 33109753, OpenAlex https://openalex.org/W3097237112 (is_retracted = false, 418 citations on OpenAlex at audit time, 308 in priority profile). An earlier bioRxiv preprint (https://doi.org/10.1101/521922) was posted on 2019-01-17 and links directly to the published article in both the bioRxiv API and OpenAlex.

Two prior mSystems audits in this archive, ml-pmc6517691 and ml-pmc6517693, carry clean reproduction verdicts. All checks in this audit anchor to canonical public bytes verified by SHA-256:

- JATS XML (`pmc_pmc7593591`): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7593591&retmode=xml (`sha256: 7ca1e50408a0137ca1677309c782401f4fad6a91e5f2f1e5047d873c6b84bd7e`, 173,988 bytes).
- Transparent peer-review PDF (`msystems_review_history_pdf`): https://pmc-oa-opendata.s3.amazonaws.com/PMC7593591.1/mSystems.00920-20_review_history.pdf (`sha256: 0b20b8b783c930b9a139cccd3f199b9c74c41dcadcee5046a4ab59cb2c249dc8`, 14 pages, 434,045 bytes).

Additional supplemental files from PMC Open Data S3 were downloaded locally, hashed, and inspected for cross-table agreement: Table S1 (`mSystems.00920-20-st001.docx`, `sha256: 1c954330e93da21e8275792eb834ebd92d6e2402629049c051187077d1e4957e`), Table S2 (`mSystems.00920-20-st002.docx`, `sha256: e60378dded07f6ce3b6ea6d840751b6817c757f488466773b174eadf83abe159`), Data Set S1 (`mSystems.00920-20-sd001.ods.zip`, `sha256: 15c232fb53ed0e945d0f0077c88be2b0cab0fc4dd66e78027bd416ab0e360a8e`), Data Set S2 (`mSystems.00920-20-sd002.docx`, `sha256: ca88a708a88c7f5ab38fb368a91cfe96cd1b651418311c2be27fd08e37fea11a`), and Fig. S1 (`mSystems.00920-20-sf001.pdf`, `sha256: 8a17021002821982aae72c73d978c51619887328fcb3717383ea9c3da89fcd41`).

Funding metadata in JATS XML lists the Max Planck Society and FP7 People: Marie-Curie Actions (PIEF-GA-2011-301027). The handling editor is Mani Arumugam (University of Copenhagen, `contrib-type="editor"`), and the named reviewer is Shingo Kato (RIKEN BioResource Research Center, `contrib-type="reviewer"`).

## Audited Claims & Verbatim Quotes

Primary read-extraction and filtering claims were extracted directly from the JATS XML and peer-review PDF:

- In Results s2.1 (`/pmc-articleset/article/body/sec[2]/sec[1]/p[2]`): "For example, in the library with NCBI:SRA accession no. ERR315856, 32,937 reads were recovered by SortMeRNA (E-value of 10−5) before filtering, but only 17,227 after filtering. Moreover, the mean informational redundancy decreased from 0.0748 to 0.0151, indicating that fewer low-complexity sequences were extracted (Fig. 2)."
- In Results s2.2 (`/pmc-articleset/article/body/sec[2]/sec[2]/p[2]`): "both tools had a similar performance (ca. 94 to 96%, depending on settings) with 100-bp reads, and SortMeRNA performed slightly better (96 to 97%) than BBmap (93 to 96%) with 150-bp reads"
- In Results s2.3 (`/pmc-articleset/article/body/sec[2]/sec[3]/p[3]`): "The mean ratio of assembled reads extracted by BBmap to SortMeRNA is between 85.9% and 90.6% depending on the program settings being compared (Table S2), but for more than half the libraries, both BBmap and SortMeRNA have comparable performance: out of the 81 libraries with a nonzero number of assembled reads, the BBmap/SortMeRNA ratio was >90% for 47 libraries, and it was >95% for 37 libraries."
- In the Table S2 caption (`/pmc-articleset/article/body/sec[2]/sec[3]/supplementary-material[2]/p`): "Ratio of assembled reads extracted by BBmap versus SortMeRNA for different software settings from 85 Tara Oceans metagenomic libraries (four libraries yielded no assembled reads)."
- In Results s2.5 (`/pmc-articleset/article/body/sec[2]/sec[5]/p[9]`): "we applied the phyloFlash pipeline to metagenomes from six species of marine oligochaete worms of the genera Olavius and Inanidrilus."
- In Methods s3.15 (`/pmc-articleset/article/body/sec[3]/sec[15]/p`): "Publicly available metagenomic libraries from seven gutless oligochaete worm species, whose symbiotic bacteria had previously been characterized by Sanger-sequenced clone libraries of PCR-amplified SSU rRNA (Data Set S1), were processed with phyloFlash with the option -everything."
- In Methods s3.8 (`/pmc-articleset/article/body/sec[3]/sec[8]/p`): "Read mapping for this comparison was performed with an E-value cutoff of 10−5 for SortMeRNA (this is the default cutoff used by the Matam assembler) and minimum mapping identity of 70% for BBmap on 10 metagenomic libraries from the Tara Oceans project, using only the first 10 million read pairs per library (Data Set S1) (54)."
- In the peer-review PDF page 1: "Submission Date: September 14, 2020 Editorial Decision: September 16, 2020 Revision Received: October 2, 2020 Accepted: October 2, 2020 Editor: Mani Arumugam".

## Deterministic Forensic Verification

Four kernel checks ran against the pinned sources and returned clean verification outcomes, summarized in `diagrams/mechanism.svg`.

First, `chk_review_timeline` checked the JATS history dates (received 2020-09-14, accepted 2020-10-02, published 2020-10-27) alongside page 1 of `mSystems.00920-20_review_history.pdf`. The received-to-accepted span is 18 days with zero chronology inversions and zero 0-to-2-day acceptance flags.

Second, `chk_citation_stuffing` screened all 57 JATS references against handling editor Mani Arumugam and reviewer Shingo Kato. Exactly 1 of 57 references (1.75%, reference B9, Sunagawa et al., 2013) includes Arumugam among 21 authors, far below the 6-reference and 25% thresholds. Zero references include reviewer Shingo Kato. Reference B52 lists Kazutaka Katoh (MAFFT), a distinct surname and researcher.

Third, `chk_llm_residue` scanned the full JATS XML text for unedited conversational AI boilerplate or refusal text and found 0 matches.

Fourth, `chk_tables_reexec` executed `repro.py` inside the offline sandbox to verify Table S1, Table S2, Data Set S1 summary counts, and reported reductions. In Table S1, all 12 rows satisfy Non-SSU + SSU == Total exactly, and every reported Selectivity equals SSU / Total within 0.000486 (inside the 0.0005 three-decimal rounding bound). Table S2 reports 9 mean BBmap/SortMeRNA ratios from 0.859 to 0.906, matching the prose claim of 85.9% to 90.6%. In Results s2.1, ERR315856 read counts drop from 32,937 to 17,227 (-47.70%) and mean redundancy drops from 0.0748 to 0.0151 (-79.81%). In Results s2.5, Paracatenula order-level proportions sum to 97.3% (unfiltered) and 94.8% (filtered), leaving 2.7% and 5.2% in residual categories.

## Counterfactual Mechanism & Sensitivity Analysis

Solving the Table S1 sensitivity rounding intervals `sens - 0.0005 <= SSU / D <= sens + 0.0005` across all 6 rows of each simulated library yields a non-empty common integer denominator `D` for both libraries. For the 100-bp HiSeq2000 library, the 6 intervals intersect at `[20210.69, 20217.74]`, consistent with 20,211 to 20,217 true SSU reads. For the 150-bp HiSeq2500 library, the intervals intersect at `[13825.90, 13829.12]`, consistent with 13,826 to 13,829 true SSU reads. That intersection rules out row-by-row denominator drift inside Table S1.

Table S1 runtime ratios (SortMeRNA / BBmap) vary by read length: 3.28x, 3.92x, and 5.01x (mean 4.07x) for 100-bp reads, and 9.37x to 9.93x for 150-bp reads. The Results s2.2 heading phrasing of "fivefold faster" therefore sits near the upper end of the 100-bp range and understates the 150-bp speedup.

Data Set S1 sheets A, B, and C match the text: Sheet A lists 10 RefSeq genomes totaling 25 SSU rRNA genes, Sheet B lists 25 Bacteroides genomes totaling 25 SSU rRNA genes across 4 named groups (1 B. clarus, 4 B. eggerthii, 2 Bacteroides sp., 18 B. stercoris), and Sheet C lists 16 genomes spanning 10 species with 3 unrelated SSU rRNA genes in GCA_003458755.1 and 1 in GCA_003435895.1.

## Falsification Checks & Alternative Explanations

The 18-day journal turnaround is explained by prior peer review documented on page 2 of `mSystems.00920-20_review_history.pdf`. The authors thank reviewers for comments on earlier submission `mSystems00206-20`, showing that the 2020-09-14 submission was a resubmission to the Methods and Protocols track with the same three reviewers, followed by minor revision and acceptance on 2020-10-02.

Visual inspection of Fig. 5 (`mSystems.00920-20-f0005.jpg`) confirms compressed nonlinear y-axis ticks (10, 20, 40, 60 in panel a, and 0, 500, 1000 in panel b count histograms), consistent with square-root scaling rather than axis truncation. Visual inspection of Fig. 6 (`mSystems.00920-20-f0006.jpg`) confirms exactly 6 columns (`SRR5248183`, `SRR5414324`, `SRR5418742`, `SRR5420142`, `SRR5420603`, `SRR6232151`).

Three minor non-headline labeling discrepancies were found during supplemental inspection. First, Methods s3.15 writes "seven gutless oligochaete worm species," whereas Results s2.5, the Fig. 6 caption, Fig. 6 itself, Data Set S1 Sheet E, and Data Set S2 all report 6 species. Second, Methods s3.8 writes "10 metagenomic libraries from the Tara Oceans project" (and the Fig. S1 BBmap panel displays 10 points), whereas Data Set S1 Sheet D column 3 ("Database filtering and read extraction example") marks 12 rows with `+` (`ERR315856` to `ERR315860` and `ERR594353` to `ERR594359`). Third, Data Set S2 (`mSystems.00920-20-sd002.docx`) lists `SRR5413717` (ENA: Olavius crassitunicatus.1, PRJNA365777) rather than `SRR5414324` (ENA: Olavius crassitunicatus.2, PRJNA365778) shown in Sheet E and Fig. 6, and commented line 22 repeats `-read2 $READF` instead of `-read2 $READR`. None of these alter the benchmark tables or headline findings.

External repository metadata for Table 1 (as of 2026-12-19) matches `bonsai-team/matam` (release `v1.6.0` on 2019-10-09, AGPL-3.0) and Zenodo `1327399` (`HRGV/phyloFlash`, `pf3.3b1r`). `csmiller/EMIRGE` retains tag `v0.61.1` (GitHub API reports no detected license file), `ChengYuan/REAGO` has 0 GitHub releases or tags (last push 2015-09-08), and `homonecloco/RAMBL` returns HTTP 404.

## Limitations & Scope of Verdict

This audit verifies published summary tables, JATS editorial metadata, peer-review PDF chronology, reference counts, and supplemental spreadsheets. Raw FASTQ reads, simulated ART outputs, and full Zenodo benchmark archives (3909379, 3909385, 3909388, 3909396, 3909402, 4063152) were not re-executed. Because `verify_quote_anchor` parses XML, text, and PDF sources rather than `.docx` or zipped `.ods` files, Table S1 and Table S2 arithmetic checks execute via `repro.py` on transcribed summary values rather than automated XML bindings. OpenAlex returned HTTP 429 during reference-list retraction screening, so the 57 cited DOIs were not screened for downstream retractions. The target article itself was verified as non-retracted (`W3097237112`).

Audit metadata: bundle license CC0-1.0, tooling license Apache-2.0, agent antigravity-hourly.
