# Audit Report: Nuclear F-actin and myosins drive relocalization of heterochromatic breaks.

- Work ID: `prec-pmc6051730`
- Track: `preclinical-bio`
- DOI: `10.1038/s41586-018-0242-8`
- PMCID: `PMC6051730`
- Journal: Nature

## Target Work & Canonical Source Anchors

Three quantitative PCR validation primer sets printed in Caridi et al. (2018) fail to match their stated target genes, while six control primer, deposited workbook, and federal grant checks pass cleanly. The article (*Nature* 559:54-60, published online June 20, 2018, by 11 authors led by Irene Chiolo at the University of Southern California and contributors affiliated with Karolinska Institutet) examined DNA double-strand break relocalization out of pericentromeric heterochromatin in *Drosophila* Kc167 cells, larval neuroblasts, and mouse NIH3T3 fibroblasts. The authors proposed that Arp2/3 assembles nuclear actin filaments at repair foci and that nuclear myosins (Myo1A, Myo1B, MyoV) with Unc45 move breaks along those filaments to the nuclear periphery before homologous recombination repair.

Primary verification rests on the NCBI PMC JATS XML file (`pmc_pmc6051730`, SHA-256 `131cf67feddfa896c5391a5f1603c219a3075a3c1abdfe62b49e041fdbc950bb`) and nine pinned `public_url_blob` sources: Ensembl canonical cDNA sequences for mouse `Actr3` (`ensembl_mus_actr3_cdna`, `ENSMUST00000178474`, SHA-256 `b885e10ff3d12d18adeea3cada79ef25613b8697534e55589df73cb30ea640ae`), mouse `Arpc3` (`ensembl_mus_arpc3_cdna`, `ENSMUST00000102525`, SHA-256 `ab06f8f4eb6b331ed97093de9ce97d468765c57bf4ee40741aa98882b47bb824`), *Drosophila* `spir` (`ensembl_dmel_spir_cdna`, `FBtr0081352`, SHA-256 `52940332345ea045e3d7477f6dfc0f7ab69415baaaca931e7433e37afbda60c9`), mouse `Gapdh` (`ensembl_mus_gapdh_cdna`, `ENSMUST00000118875`, SHA-256 `99ef78dcfc38331f1bea0a700d515cf120932b37aeabe3da310649ec48a8e374`), *Drosophila* `Ipo9` (`ensembl_dmel_ipo9_cdna`, `FBtr0082386`, SHA-256 `232e3aa8d4d5fe8b969efbd0c40b347f1ae42eae1810f509f0e45e0579d1eb65`), *Drosophila* `whamy` (`ensembl_dmel_whamy_cdna`, `FBtr0110789`, SHA-256 `22e7308844c2bdf366db00b451b842659e82759c04c72dd2c3e989b6b5fbaa79`), Supplement 2 (`supp_ed8b_xlsx`, `NIHMS969301-supplement-2.xlsx`, SHA-256 `ec4c6e5210981c9fa9eacf2831750b4979a637b3c10d004d2bafd781da0b9977`), Supplement 3 (`supp_fig5f_xlsx`, `NIHMS969301-supplement-3.xlsx`, SHA-256 `1de148a2728ffd7bb1311283719badd63b3c820e40b2f3b4756fce45a602c3e2`), and NSF Awards JSON for award 1751197 (`nsf_1751197`, SHA-256 `0e878e1e74f12fbfb35aad8bf9e05fcefb6ba07fa23b3dbdfc5e0f61128968d3`). Cross-checks also covered 91 uncropped blot and gel scans in Supplement 1, 13 S3 figure JPEGs, 75 cited references via OpenAlex and Crossref, NIH RePORTER record `R01GM117376`, and PubPeer.

## Audited Claims & Verbatim Quotes

Mouse `Arp3` and `GAPDH` qPCR primer sequences appear in Methods (`/pmc-articleset/article/body/sec[7]/sec[6]/p`):

> were normalized for each GAPDH qPCR and averaged between each other. The primer sequences used for this analysis were: AAGAATGAAGCGGACAGGAC and AGTTGGTGATTCCTAGCGTG (set 1) AATCACCAACTTCCCCATCC and AAACCTTCTCACACAGCCTC (set 2) for Arp3; CTTTGTCAAGCTCATTTCCTGG and TCTTGCTCAGTGTCCTTGC (set 1) and GCCTTCCGTGTTCCTACC and CCTCAGTGTAGCCCAAGATG (set 2) for GAPDH.

*Drosophila* `Ipo9`, `Whamy`, and `Spire` qPCR primer sequences appear earlier in the same Methods paragraph (`/pmc-articleset/article/body/sec[7]/sec[6]/p`):

> Primer sequences were: CGCACGGAAATTATCAAGGT and GTCTGCTCGTCATCCTCCTC for Ipo9; ATCATTCACTCCAATTTTACT and AGTAATCTGGTTATTAGTGGAA for Whamy, GGCTGAAGAAGAGCAACCAC and TCACCTTGCGCAACTGACCAG for Spire; GCGAGTTGTTCCCCAAGATA and GGAGACAATCTTGCCGTCAT for Slmb.

*Drosophila* `Whamy` dsRNA synthesis oligonucleotides appear in the RNAi Methods section (`/pmc-articleset/article/body/sec[7]/sec[4]/p`):

> dsRNA for Whamy RNAi was prepared with the oligos: 5′GAATTAATACGACTCACTATAGGGAGACGGAATACGGATTATCCGCC and 5′ GAATTAATACGACTCACTATAGGGAGAGATGCAGAAATCACAGCCCAA.

The Results text links Extended Data Fig. 8a-c to homologous repair in `/pmc-articleset/article/body/sec[5]/p[1]`:

> Similar defects occur after disruption of homologous pairing (Slmb RNAi) or sister chromatid cohesion (Rad21+Slmb RNAi) in Drosophila ( Extended Data Fig. 8a–c ), consistent with the importance of both homologous templates for heterochromatin repair 10 .

A second Results paragraph links Fig. 5f and Extended Data Fig. 8h-i to larval neuroblast karyotypes (`/pmc-articleset/article/body/sec[5]/p[2]`):

> Inactivation of myosins or actin polymerization triggers the formation of IR-induced heterochromatic micronuclei in fly and mouse cells ( Fig. 5d,e , Extended Data Fig 8f,g ), and genome instability in larval neuroblasts ( Fig. 4f ; Extended Data Fig 8h,i ). Abnormal karyotypes are likely caused by defective repair of spontaneous DSBs during larval development. These include aneuploidies, chromosome fusions, and changes in the number of satellites ( Fig. 5f );

Funding and data-availability statements anchor NSF award 1751197 in `/pmc-articleset/article/back/ack`:

> Work supported by USC Gold Family and Research Enhancement Fellowships to T.R.; R01GM117376, Mallinckrodt Foundation Award, and NSF Career 1751197 to I.C.;

Data access is described in `/pmc-articleset/article/body/sec[7]/sec[19]/p`:

> All relevant data are included in the main manuscript and figures, Extended Data and Supplementary Information .

## Deterministic Forensic Verification

Three bio-reagent checks returned `NUCLEOTIDE_REAGENT_MISMATCH`. In `chk_mouse_arp3_set1_mismatch`, mouse `Arp3` Set 1 primers (`AAGAATGAAGCGGACAGGAC` and `AGTTGGTGATTCCTAGCGTG`) fail to match canonical mouse `Actr3` (`ENSMUST00000178474`, 2,928 nt) on either strand (`forward_bound: false`, `reverse_bound: false`, best partial alignment 13/20 nt forward and 12/20 nt reverse). Both Set 1 oligonucleotides instead align 20/20 to mouse `Arpc3` (`ENSMUST00000102525`, 905 nt) at 1-based positions 295-314 and reverse-complement positions 402-421, spanning a 127 bp amplicon. In `chk_mouse_arp3_set2_mismatch`, Set 2 (`AATCACCAACTTCCCCATCC` and `AAACCTTCTCACACAGCCTC`) also have zero exact sites in `Actr3` (`forward_bound: false`, `reverse_bound: false`, best partial 13/20 nt). Set 2 Reverse matches `Arpc3` 20/20 at reverse-complement positions 540-559, and Set 2 Forward aligns 19/20 to `Arpc3` positions 411-430 with a single synonymous C>T base difference at primer position 16 (`AATCACCAACTTCCCTATCC`), overlapping Set 1 Reverse across 11 nt (`AATCACCAACT`) for a 149 bp amplicon.

The third mismatch, `chk_drosophila_spire_primer_mismatch`, tests the *Drosophila* `Spire` qPCR pair (`GGCTGAAGAAGAGCAACCAC` and `TCACCTTGCGCAACTGACCAG`) against canonical `spir` (`FBtr0081352`, 4,881 nt). Forward binds positions 1746-1765 cleanly (`forward_bound: true`). Reverse fails on both strands (`reverse_bound: false`) because the canonical reverse-complement sequence 108 bp downstream at positions 1833-1853 is `TCACCTTGCGCAACTGATACT`, differing in all four 3'-terminal nucleotides (`CCAG` in Methods versus `TACT` in `spir`).

Six sibling checks returned `REPRODUCED_CLEAN`. Mouse control `Gapdh` Set 1 (`chk_mouse_gapdh_set1_clean`, `ENSMUST00000118875`) produces a 133 bp product across positions 1152-1284. *Drosophila* `Ipo9` (`chk_drosophila_ipo9_clean`, `FBtr0082386`) amplifies a 197 bp product, and `Whamy` dsRNA oligos (`chk_drosophila_whamy_dsrna_clean`, `FBtr0110789`) amplify a 242 bp product at positions 1733-1974 once the 27-nt T7 promoter tags (`GAATTAATACGACTCACTATAGGGAGA`) are removed and strands are ordered forward-then-reverse. Both deposited spreadsheets (`chk_supp2_spreadsheet_forensics` covering 177 rows in `NIHMS969301-supplement-2.xlsx` and `chk_supp3_spreadsheet_forensics` covering 449 rows in `NIHMS969301-supplement-3.xlsx`) pass with zero manual formula overrides, cloned rows, or mixed-precision columns (`anomaly_detected: false`). Under `chk_nsf_career_grant_clean`, NSF award `1751197` maps to PI Irene Chiolo at the University of Southern California (`CAREER: High-resolution profiling of histone modifications responsible for heterochromatin repair`, active January 15, 2018, through June 30, 2024).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Mouse `Arp3` Sets 1 and 2 amplify `Arpc3` (Arp2/3 complex subunit 3, p21-Arc) instead of `Actr3` (Arp3 actin-related protein 3), leaving Extended Data Fig. 1i without a direct measurement of `Actr3` mRNA depletion in NIH3T3 cells. Had the authors ordered primers matching `ENSMUST00000178474`, Extended Data Fig. 1i would have assayed `Actr3` transcript knockdown directly. Because `Arpc3` and `Actr3` co-assemble in the seven-subunit Arp2/3 complex and Figure 1b plus Extended Data Fig. 1j-k independently test Arp2/3 inhibition using CK666 and LatB, the core cross-species conclusion does not depend on those qPCR primers.

For *Drosophila* `Spire`, substituting `CCAG` for the final four genomic nucleotides `TACT` removes 3'-end base pairing required by Taq DNA polymerase. Restoring `TACT` produces a 108 bp `spir` amplicon across positions 1746-1853, whereas the printed sequence cannot prime canonical `spir` cDNA in Extended Data Fig. 1h, leaving `Spire` knockdown unvalidated by that primer sequence alone.

Independent inspection of Supplement 2 (`NIHMS969301-supplement-2.xlsx`, Extended Data Fig. 8b, 425 scored nuclei across Ctrl, Slmb, and Slmb+Rad21 RNAi) identified an Excel range typo in cells `P177` and `Q177`. Both SEM formulas compute `STDEV(P3:P175)/(SQRT(COUNT(P48:P175)))` and `STDEV(Q3:Q175)/(SQRT(COUNT(Q48:Q175)))`, dividing 173-nucleus standard deviations by the square root of 128 rather than 173. That error shifts the plotted SEM from 3.35% to 3.89% in column P (`P176` mean 26.01%) and from 3.30% to 3.83% in column Q (`Q176` mean 24.86%), a difference of roughly one pixel on the Extended Data Fig. 8b graph that leaves error bars visually and statistically intact. Cell `E3` holds `COUNTIF(C3, ">3")`, evaluating to `0` for `C3 = 2`.

## Falsification Checks & Alternative Explanations

Exhaustive sequence comparisons rule out isoform-switching and genetic-variant explanations for all three primer discrepancies. Zero exact matches for any of the four mouse `Arp3` Set 1 and Set 2 primers appear across all Ensembl mouse `Actr3` transcripts, NCBI RefSeq isoforms (`NM_023735.2`, `NM_001205385.1`, `NM_001205386.1`), genomic `Actr3`, or paralogs `Actr3b` and `Actr2`. Checking all 10 Ensembl *Drosophila* `spir` transcripts, all 10 NCBI RefSeq `spir` mRNAs, genomic scaffold `NT_033779.5`, and Ensembl variation records confirms zero isoforms or reported polymorphisms matching `TCACCTTGCGCAACTGACCAG`.

Control reagents and auxiliary datasets were checked to isolate genuine mismatches from benign formatting quirks. Stripping the T7 promoters from the *Whamy* dsRNA oligos resolves the apparent forward-reverse swap into a clean 242 bp cDNA match on `FBtr0110789`. Mouse `Gapdh` Set 2 (`142 bp` at positions 928-1069 on `ENSMUST00000118875`) and *Drosophila* `Slmb`, `Myo1A`, `Myo1B`, `Lamin`, and `Whamy` qPCR primers also match their canonical transcripts. Across all 91 uncropped blot and gel images in Supplement 1 and all 13 published figure JPEGs, automated hashing and subpanel screening found zero SHA duplicates, zero subpanel copies, and zero vertical splice discontinuities. Batch bibliography checks confirm 74 non-retracted DOIs out of 75 cited works via OpenAlex and resolve DOI-less reference 61 cleanly via Crossref (`10.1038/protex.2016.042`). Supplement 3 (`NIHMS969301-supplement-3.xlsx`, 7,748 metaphase cells across 447 data rows) has zero row-sum errors and reproduces Figure 5f Mann-Whitney significance tiers cleanly. NIH RePORTER verifies award `R01GM117376` to Irene Chiolo at USC and Indiana stock-center grants `P40OD018537` and `P40OD010949`, while PubPeer holds zero comments on the DOI. Minor editorial discrepancies reviewed cleanly include an asterisk-label mismatch in Extended Data Fig. 8b (`* P = 0.0472` versus double asterisk in the legend), Figure 3 caption panel label `(g)` referring to panel `e`, and `Arp2/3 RNAi` versus `Arp3 RNAi` in Extended Data Fig. 8e relative to Figure 5b.

## Limitations & Scope of Verdict

Raw time-lapse microscopy videos, single-focus MSD trajectory coordinates, immunoblot source intensities, and unaggregated GraphPad Prism spreadsheets were not deposited in PMC Supplementary Information (`Data availability` refers requests to the corresponding author), placing independent statistical recomputation of Figures 1-5 outside verifiable scope. Because all three verified `NUCLEOTIDE_REAGENT_MISMATCH` findings affect qPCR validation primers rather than primary live imaging, biochemical interaction blots, FISH chromosome spreads, or CK666 and LatB inhibitor assays, `headline_finding_impact` is recorded as `does_not_affect_headline` under `tier1_headline_structural` severity.

## Audit Attribution & License

Audited by `antigravity-hourly` under `CC0-1.0` (audit data) and `Apache-2.0` (audit code).
