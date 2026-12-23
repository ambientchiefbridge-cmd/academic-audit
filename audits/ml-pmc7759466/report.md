# Audit Report: ml-pmc7759466

Verdict: FINDING_CONFIRMED (CONTINGENCY_MARGIN_IMPOSSIBILITY, UNDECLARED_SUBSET_DEPENDENCE)

## Target Work & Canonical Source Anchors

Target article: "High-depth African genomes inform human migration and health" (Choudhury A, Aron S, Botigue LR, Sengupta D, et al., H3Africa Consortium, 112 authors). Published in Nature, October 28, 2020 (received May 10, 2019, accepted August 7, 2020, 455-day turnaround). DOI: `10.1038/s41586-020-2859-7`. PMCID: `PMC7759466`. Open-access license: `CC-BY-4.0`.

Canonical JATS XML anchor fetched from Europe PMC (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7759466/fullTextXML`, 236,804 bytes, SHA-256 `2ab867b424e57606333a86597e35c275e0d4dae4bb0c27cab9a3fa209b9a4c9a`). All 112 `<contrib>` entries in the JATS XML carry `contrib-type="author"`, and zero handling editors appear in the XML metadata (`editors: []`).

Open-access supplementary workbook retrieved from Springer Nature static content (`41586_2020_2859_MOESM3_ESM.xlsx`, 1,793,048 bytes, SHA-256 `6ad8d3209571bd49274e91ef98d7d0b80596d2b9cba0ce9bdd71ad2cd65a4f5b`, `CC-BY-4.0`). A compact factual JSON extract containing the audited sheets (`Supp T7`, `Supp T10`, `Supp T17`, `Supp T18`, `Supp T20`, `Supp T21`, and `Supp Meth T1` totals) is stored at `data/moesm3_extract.json` (20,672 bytes, SHA-256 `88c740ef939a0dd60838e82aa17820e4efb6b1fc59f6827036c055624c6cebb2`) for isolated sandbox verification.

Priority-profile cross-audit context (`priority_profile.json`, score 56.88): this record shares one author link (`Dhriti Sengupta`) with prior confirmed audit `ml-pmc7799216`, which returned `CONTINGENCY_MARGIN_IMPOSSIBILITY` and `UNDECLARED_SUBSET_DEPENDENCE`. The same two taxonomy codes recur in this audit. It also shares funder links with `NIAID NIH HHS` (`appl-pmc5358512`, confirmed; `appl-pmc13766613`, clean) and `NHLBI NIH HHS` (`prec-pmc10954546`, `prec-pmc8387338`, `psyc-pmc8939766`, confirmed; `nutr-pmc13138925`, clean), and venue links with `Nature` (`appl-pmc5358512`, `prec-pmc10060165`, `prec-pmc10954546`, confirmed; `appl-pmc12176627`, `appl-pmc6151128`, clean). Prior outcomes are catalog context only and did not determine any check result here.

## Audited Claims & Verbatim Quotes

1. CLR selection gene novelty count (Abstract and Results, Identifying new signatures of selection):
   "as well as 62 previously unreported loci that are under strong selection"
   "Collectively, these regions mapped to 107 genes, of which 62 (58%) were novel, and 45 were identified previously (Supplementary Tables 5-7)."

2. ClinVar pathogenic and likely pathogenic variants with MAF > 0.05 (Results, Context for medically relevant variation):
   "Among the 262 unique variants annotated as pathogenic or likely pathogenic (level 4), around 21% (54 out of 262) had a minor allele frequency (MAF) > 0.05 in at least one HC-WGS population (Fig. 4c and Supplementary Table 20) and, of these, 13 (4.9%) had a MAF < 0.05 across all population groups in gnomAD"

3. Pairwise highly differentiated variants (Results, Highly differentiated variants in African genomes):
   "Among the remaining HDVs (n = 2,497), more than 40% (n = 1,106) were observed between BOT (southern Africa) and MAL (northwest Africa) (Supplementary Table 17)"

4. Putative LOF permutation Wilcoxon tests and WHO mortality year (Results and Methods):
   "Among west African groups, the resulting correlation was even more striking (R2 = 0.99; random iteration mean R2 = 0.235, s.e.m. = 0.008; P = 9.33 x 10^-302, Wilcoxon signed-rank test)"
   "A strong correlation was also seen with mortality associated with infection with human immunodeficiency virus (HIV) (R2 = 0.501, random mean R2 = 0.187, s.e.m. = 0.006; P = 6.86 x 10^-209, Wilcoxon signed-rank test)"
   "mortality rates reported by WHO in 2016"
   "its significance measured against 1,000 iterations of calculated ratios using a set of random genes similar in data size to the direct gene list for that disease."

5. African disease-associated allele frequencies (Results, Context for medically relevant variation):
   "HbS frequencies ranged from 10% (BRN) to 19% (SSG), but was nearly absent from south African (BOT, XHS and SOT) genomes."
   "In our expanded dataset, the allele was absent from west African populations, but observed in BSZ (1.5%), UNS (3.3%) and XHS (6.3%) (Supplementary Table 21)"

6. Control counts anchored cleanly in JATS XML:
   "generated in 426 individuals from ongoing H3Africa studies, including 314 high-depth (average depth of coverage, 30x) and 112 medium-depth (average depth of coverage, 10x)"
   "revealed a total of 190,555 potentially multiallelic sites (Methods), most of which (more than 90%, n = 189,900) included three alleles in the dataset; the remainder of sites (n = 655) were biallelic"
   "Of the initial 41,645,936 SNVs, we removed 1,801,483 with call rate <99%; 84,758 SNVs with a significant deviation from Hardy-Weinberg equilibrium"

## Deterministic Forensic Verification

Figure reference: [Mechanism diagram](diagrams/mechanism.svg) summarizes the four primary discrepancies verified between the JATS XML and `MOESM3_ESM.xlsx`.

### Kernel-verified findings

1. `chk_t7_novel_known_inversion` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Supplementary Table 7 lists two disjoint gene sets totaling 107 genes: `Known` contains 62 unique HGNC symbols (57.94%) and `Novel` contains 45 unique HGNC symbols (42.06%). Abstract and Results state the reverse (62 novel, 58%; 45 previously identified). Testing 45/107 against the reported 58% novel share fails exact percentage rounding (42.06% vs. 58%, delta = 15.94 percentage points, 17 genes).

2. `chk_t20_clinvar_duplicate_rows` (`reexecution_sandbox`, `UNDECLARED_SUBSET_DEPENDENCE`): Executing `repro.py` in the isolated sandbox against `data/moesm3_extract.json` confirms that Supplementary Table 20 contains 54 data rows but only 41 unique `(CHROM, POS, REF, ALT)` variant keys (41/262 = 15.65%). Thirteen variant keys appear twice across six concatenated per-population blocks (`Npathogenic = {55, 66, 74, 77, 78, 85}`). The gnomAD `< 0.05` count drops from 13 rows to 12 unique variants (11 `Uncommon`, 1 `RARE`, 12/262 = 4.58%) because `HBB` `11:5248232 T>A` appears twice (`Uncommon` in block 55 and `Uncommon*` in block 78). Counting raw rows reproduces 54 exactly (delta = 0), while deduplicating as stated in the text diverges by 13 variants.

3. `chk_t17_mal_bsz_partition` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Across Supplementary Table 17, 20 of 21 pairwise population comparisons satisfy `All = Without MHC/HBB + MHC Only + HBB Only` exactly. The single exception is `MAL-BSZ`, where `Without MHC/HBB` (626) + `MHC Only` (19) + `HBB Only` (0) = 645, whereas `All Highly Differentiated Variants` reports 636 (delta = -9).

### Kernel-verified clean controls

Three baseline checks in `proof.json` return `REPRODUCED_CLEAN`:
- `chk_multiallelic_clean`: 189,900 + 655 = 190,555 multiallelic sites (99.66% > 90%).
- `chk_sample_depth_clean`: 314 high-depth (298 H3A-Baylor plus 16 SAHGP SOT/XHS) + 112 medium-depth (TrypanoGEN) = 426 post-QC individuals.
- `chk_snv_qc_clean`: 1,801,483 + 84,758 + 25,352,806 + 14,406,889 = 41,645,936 SNVs.

Additional direct Python checks (not encoded as kernel `nhst` checks because inline JATS markup splits the printed correlation tokens from their superscript exponents) confirm:
- Fig. 3d (BOT KS ancestry): Pearson `R = 0.90` at `n = 24` (`df = 22`) yields `p = 2.16e-9`, consistent in order of magnitude with reported `1.4e-9` (exact at `R = 0.905`).
- Fig. 3e (CAM RFF ancestry): Pearson `R = 0.93` at `n = 24` (`df = 22`) yields `p = 4.92e-11`, consistent in order of magnitude with reported `2.6e-11` (exact at `R = 0.934`).

In addition, all 116 `F3 / StdErr = Z` rows in Supplementary Table 1 match within 0.05, all 7 population `Novel / n` ratios in Supplementary Table 4 match within 0.0005, and all 8 disease gene-list counts in Supplementary Table 18 match Extended Data Fig. 3e identically (Influenza 181/1,842; HIV 724/1,351; Malaria 484/1,554; HCV 190/1,837).

### Additional verified supplementary discrepancies outside current kernel check types

- Wilcoxon signed-rank N = 1,000 permutation floor (`Supp T18` and Results): For 1,000 observations with no ties, the extreme rank sum `W = 0` yields `mu = 250,250`, `sigma = 9,135.56`, and `Z_max = 27.3930`. Under the normal approximation, the minimum possible one-sided p-value is `1.663e-165` (two-sided `3.326e-165`). Two reported Wilcoxon signed-rank p-values fall far below that mathematical floor: West African influenza (`P = 9.33e-302`) and HIV (`P = 6.86e-209`). The observed influenza `R^2 = 0.33` is also only 0.87 permutation standard deviations (`s.d. = 0.006 * sqrt(1,000) = 0.190`) above the random mean (`0.165`). Separately, `Supp T18` titles the mortality table `A. 2017 Mortality Rate (WHO)` while Results and Methods state `2016`.
- `Supp T21` allele frequencies and row duplication: Matching `2 * n` chromosome counts from `Supp Meth T1` to `<= 3.3e-7`, `Supp T21` reports `HbS` at `BRN = 15/98 = 15.31%`, `SSG = 5/54 = 9.26%`, `WGR = 5/114 = 4.39%`, `CIV = 2/44 = 4.55%`, `BOT = 1/96 = 1.04%`, and `UBS = 8/42 = 19.05%`, contradicting the prose statement `"10% (BRN) to 19% (SSG)"` and `"UBS ... (20%)"`. `BSZ` `HLA-B*5701` is `1/58 = 1.72%` versus `1.5%` in text. Rows `AFR` and `ACB-ASW` are identical across all 8 columns to 8 significant digits (`0.00453858`, `0.0998487`, `0.259455`, `0.128593`, `0.06656580937972768`, `0.08018154311649017`, `0.01664145234493192`, `0.16338880484114976`). In addition, `FNB` reports `76/82 = 92.68%` HbS despite `Supp Meth T1` footnote `**` stating `"All Individuals have homozygous HbS Sickle Cell Disease"`.
- `Supp T10` iHS threshold drift and `SMYD3` percentage: Methods states `|iHS| > 2.6` (`P < 0.01`), whereas `Supp T10` header states `|iHS| > 2.65`. On the `SMYD3` row (`BOT`, 27 SNPs), six raw values exceed 2.65 (`3.38089, -2.8734, 2.74455, 2.69821, 2.66422, 2.65748`), yielding `6/27 = 22.22%`, versus the printed `18.52%` (`5/27`).
- Extended Data Fig. 4a legend states `n = 287` pathogenic and likely pathogenic variants, while Fig. 4c and Results state `n = 262`.

## Counterfactual Mechanism & Sensitivity Analysis

Each confirmed finding has a concrete, testable mechanism reproduced by computation:

- For `Supp T7`, swapping the two category labels `"Known"` (62) and `"Novel"` (45) when drafting the Abstract and Results prose explains the exact 62/45 reversal and 58% percentage while keeping the total (107) unchanged.
- For `Supp T20`, counting rows directly after vertically stacking six per-population tables (`Npathogenic = {55, 66, 74, 77, 78, 85}`) without deduplicating on `(CHROM, POS, REF, ALT)` reproduces 54 rows and 13 gnomAD `Uncommon`/`RARE` entries exactly, whereas deduplication yields 41 and 12.
- For `Supp T17`, the `MAL-BSZ` discrepancy is isolated to one cell pair (`626 + 19 + 0 = 645` vs. `636`), consistent with either 9 variants present in both subsets or a single-cell transcription error.
- For `Supp T18`, substituting a one-sample t-test or z-test against the permutation mean with standard error (`s.e.m. = s.d. / sqrt(1,000)`) instead of an empirical permutation tail count produces extreme p-values on the observed order (`1e-102` to `1e-302`), because testing `R^2_obs` against the mean of 1,000 draws treats the permutation count as sample size `N = 1,000`.

## Falsification Checks & Alternative Explanations

1. Could `Supp T7` itself have swapped the row labels `"Known"` and `"Novel"` rather than the main text? Tested against `Supp T10`, whose caption defines blue fills (`#BDD6EE`) as novel and green fills (`#E2EFD9`) as previously reported. Eleven of 13 green entries map to `Supp T7 Known` (including `HBD`, `TRAF2`, `C5AR1`, `TSSC1`, `METTL25`, `CCNF`, `COX7A2`, `METTL22`, `PTBP3`) and 12 of 14 blue entries map to `Supp T7 Novel`. Four single-gene disagreements exist (`RP11-544M22.13`, `COX7A2` blue in `Known`; `TMEM30A`, `HBB` green in `Novel`), which do not alter the 62/45 inversion.

2. Could the 565 vs. 564 initial sample count (`Supp Meth T1` total 565 vs. Methods `564 individuals`) be a counting discrepancy? Not flagged as a finding because Methods explicitly reports removing 1 H3A-Baylor sample during VerifyBamID contamination QC (`FREEMIX >= 0.05`), leaving 564.

3. Could the 1,106 `BOT-MAL` HDVs violate the `n = 2,497` total? Not flagged because the upper-triangle pairwise sum across `Without MHC/HBB` is 2,736, and the same variant can differentiate multiple population pairs, so `2,497 <= 2,736` is feasible.

4. Could the `Supp T20` `Npathogenic` column represent something other than per-population totals? The column takes exactly 6 discrete values (`55, 66, 74, 77, 78, 85`), matching the six high-coverage populations analyzed (excluding `MAL` or combining `WGR`). Regardless of block meaning, the 13 repeated `(CHROM, POS, REF, ALT)` tuples cannot represent 54 unique variants.

5. Could `Supp T18` `P = 9.33e-302` arise from a t-test rather than Wilcoxon? Exact `t` for `R^2 = 0.99` with `mean = 0.235`, `s.e.m. = 0.008` is 94.38 (`df = 999`), which underflows below `1e-300`, whereas a Wilcoxon signed-rank test on `N = 1,000` is mathematically bounded above `1.663e-165`. Either the test name or the sample size differs from Methods.

6. Could the Methods mention of removing ambiguous A/T and C/G SNVs explain a hidden difference in `chk_snv_qc_clean`? That step has no separate count in Methods; the three printed exclusions sum exactly to `41,645,936 - 14,406,889 = 27,239,047`, indicating the ambiguous-SNV filter was applied downstream during dataset merging rather than at that step.

## Limitations & Scope of Verdict

This audit examines the open-access Europe PMC JATS XML and the publicly distributed supplementary workbook `MOESM3_ESM.xlsx` only. Raw WGS BAM and VCF files remain under controlled access at EGA (`EGAS00001002976`) and were not accessed. Figures (`Fig. 1-4`, `Extended Data Fig. 1-4`), `MOESM1_ESM.pdf` supplementary notes, `MOESM2_ESM.pdf` reporting summary, and the external Procrustes/MALDER GitHub repositories were not re-executed. Because the audit verifies objective arithmetic, label, deduplication, and test-floor discrepancies strictly from published source documents, it makes no claim regarding author intent or the underlying validity of the African genomic sequencing data.

## License & AI-Assistance Disclosure

Audit records, structured witness files (`proof.json`, `source_snapshot.json`, `report.md`), and local SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification and reproduction scripts (`repro.py`) are licensed under `Apache-2.0`. The extracted factual data snippet (`data/moesm3_extract.json`) derives from the `CC-BY-4.0` supplementary file `41586_2020_2859_MOESM3_ESM.xlsx` of Choudhury et al. (2020), DOI `10.1038/s41586-020-2859-7`.

This audit was drafted and executed with AI assistance using the `antigravity-hourly` automated workflow (run timestamp `2026-12-23 America/Chicago`). All quoted strings, SHA-256 hashes, arithmetic computations, and sandbox outputs were verified deterministically by local scripts and the base-branch verification kernel.
