# Audit Report: Expanded encyclopaedias of DNA elements in the human and mouse genomes.

- Work ID: `ml-pmc7410828`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-020-2493-4`
- PMCID: `PMC7410828`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc7410828` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7410828&retmode=xml` (SHA-256: `f5c2f997c575bc19ff81883798b8238a3dbaaae89e9602f044fe2ee42bc0f070`)
- `gh_encode_ccres_classify` (`repo_code_file`): `https://raw.githubusercontent.com/weng-lab/ENCODE-cCREs/0c58e58a6ff1768aeefbbdbcaaaf94d6414f0281/Version-2/cCRE-Pipeline/Scripts/5_Classify-ccREs.sh` (SHA-256: `94d17036d5c82f4b428cd70d700f57bf5cd6268814e5214a02a42a3367761505`)
- `gh_encode_ccres_zscore` (`repo_code_file`): `https://raw.githubusercontent.com/weng-lab/ENCODE-cCREs/0c58e58a6ff1768aeefbbdbcaaaf94d6414f0281/Version-2/cCRE-Pipeline/Scripts/log.zscore.normalization.py` (SHA-256: `e4ac19ae25c153225d84967bf0490f9dfd6ce36d14a1d27ad19c41387c33c3af`)

This Nature (2020) consortium resource paper summarizes phase III of the Encyclopedia of DNA Elements (ENCODE) Project across human and mouse genomes, integrating 5,992 new experimental datasets (4,834 human and 1,158 mouse) alongside phase II ENCODE and Roadmap Epigenomics data across 503 biological cell or tissue types and more than 1,369 biosamples. Using uniform processing pipelines and log10 Z-score normalization of DNase-seq and ChIP-seq (H3K4me3, H3K27ac, CTCF) signals across 2.2 million human and 1.2 million mouse representative DNase I hypersensitive sites (rDHSs), the authors build a registry of 926,535 human and 339,815 mouse candidate cis-regulatory elements (cCREs) covering 7.9% and 3.4% of the respective genomes. JATS XML metadata show the manuscript was received on 2017-08-26, accepted on 2020-05-27, and published on 2020-07-29 (1,005 days elapsed), with a later Author Correction (`10.1038/s41586-021-04226-3`) adding two consortium authors without altering data or statistics.

## Audited Claims & Verbatim Quotes

We anchored six deterministic verification checks to verbatim text extracted from `pmc_pmc7410828`:

1. Overall production count (Abstract): `"Here we summarize these efforts, which have produced 5,992 new experimental datasets, including systematic determinations across mouse fetal development."` Main text specifies `(4,834 using human tissues or cells and 1,158 using mouse tissues or cells)` (`4,834 + 1,158 = 5,992`).
2. Human and mouse cCRE totals and percentages (`A registry of DNA elements`): `"we annotated a total of 926,535 cCREs in the human genome (Supplementary Table 10 ) and 339,815 cCREs in the mouse genome"` and `"major annotation groups: (i) active and poised enhancer-like elements (proximal and distal, 15.3% and 72.1% of human cCREs); (ii) active promoter-like elements (3.7% of human cCREs); and (iii) CTCF-only elements (6.1% of human cCREs)"` plus `"DNase-H3K4me3; 2.8% of human cCREs"`.
3. GM12878 cCRE group partition (`Extended Data Fig. 2d`) and human cCRE-dELS count (`Extended Data Fig. 4`): `"Colours of violins indicate cCRE groups (PLS, red, N = 17,119; pELS, orange, N = 29,435; dELS, yellow, N = 28,594; DNase-H3K4me3, pink, N = 7,298; CTCF-only, blue, N = 11,355; DNase-only, green, N = 9,394; low-DNase, grey, N = 823,340)."` and `"cCRE-dELSs (human: 667,599 and mouse: 209,041)"`.
4. Z-score threshold and zero-signal sentinel (`Methods`): `"A high Z -score or a max- Z value is defined as >1.64 throughout, and low otherwise."` and `"rDHSs with a raw signal of 0 were assigned a Z -score of -10."`

## Deterministic Forensic Verification

All six forensic checks in `proof.json` executed without discrepancies and returned clean reproduction verdicts:

- `chk_code_classify_thresholds` (`paper_code_drift`, mode `parameter_or_logic_contradiction`): Against pinned `weng-lab/ENCODE-cCREs` script `Version-2/cCRE-Pipeline/Scripts/5_Classify-ccREs.sh` (lines 24 to 40), the code enforces `awk '{if ($2 > 1.64) print $0}'`, checks `-200 <= distance <= 200` for TSS-overlapping elements, checks `distance < -2000 || distance > 2000` for distal elements, and selects `GENCODE24` and `GENCODEM18` TSS files, matching Methods with zero drift.
- `chk_code_zscore_norm` (`paper_code_drift`, mode `parameter_or_logic_contradiction`): Against pinned `Version-2/cCRE-Pipeline/Scripts/log.zscore.normalization.py` (lines 10 to 28), the script computes `math.log(float(line[4]), 10)` across non-zero rDHSs, standardizes with `(entry - lmean) / lstd`, and assigns `-10` when `float(line[4]) == 0`, matching Methods verbatim.
- `chk_contingency_ccre_partition` (`contingency`): The seven mutually exclusive GM12878 cCRE groups (`17,119 + 29,435 + 28,594 + 7,298 + 11,355 + 9,394 + 823,340`) sum to `926,535`, matching the total human cCRE count with `0` discrepancy, and `667,599 / 926,535 = 72.0533%`, matching `72.1%` at one decimal place.
- `chk_reexecution_xml_conservation` (`reexecution_sandbox`): Sandboxed execution of `repro.py` over `PMC7410828_fullText.xml` confirmed exact arithmetic conservation for GM12878 (`926,535`), human group percentage sum (`15.3 + 72.1 + 3.7 + 6.1 + 2.8 = 100.0%`), Table 1 non-control experiment sum (`4,922` across 23 assay rows), phase III total (`4,834 + 1,158 = 5,992`), mouse transgenic segments (`51 + 50 + 50 = 151`; `67 / 151 = 0.443709`), and assay-specific totals (`ATAC-seq: 66 + 15 + 48 = 129`; `WGBS: 48 + 84 = 132`; `Repli-chip + Repli-seq: 36 + 14 = 50`).
- `chk_editorial_timeline` (`editorial_and_cartel_forensics`): JATS editorial dates (`2017-08-26` to `2020-05-27`, published `2020-07-29`, 1,005 days) show normal chronological ordering with no inversions or ultra-short turnaround flags.
- `chk_llm_residue` (`llm_and_reference_forensics`): Full-text screening across `PMC7410828_fullText.xml` yielded 0 unquoted assistant prompt or refusal matches.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No numerical or code discrepancy was detected; instead, sensitivity checks confirm the mathematical tightness of each reported parameter. Under a standard normal distribution, the exact 95th percentile is $\Phi^{-1}(0.95) = 1.644854$, which rounds to `1.64` at two decimals (`Phi(1.64) = 0.949497`, a tail mass of `5.05%` rather than `5.00%`). Both the Methods text and `5_Classify-ccREs.sh` consistently apply the truncated `> 1.64` threshold throughout, eliminating any paper-versus-code discrepancy. In Table 1, the 23 non-control assay rows sum to `4,922` experiments compared with `5,992` total new datasets (`4,834 + 1,158`); the `1,070`-dataset difference is explicitly accounted for by the Table 1 footnote stating that control experiments were excluded from Table 1 and placed in Extended Data Table 1. Similarly, the `667,599` human cCRE-dELS count implies `72.0533%`, which uniquely rounds to `72.1%` at one decimal place (`[667,137, 668,063]` range for `72.1%`).

## Falsification Checks & Alternative Explanations

We cross-checked supplementary spreadsheets from PMC Open Data (`Supplementary Table 15` in `41586_2020_2493_MOESM17_ESM.xlsx` and `Supplementary Table 23a` in `41586_2020_2493_MOESM25_ESM.xlsx`) to test whether any biosample partition or GWAS count diverged from main-text claims. Across all 25 human biosamples with full four-assay coverage in Supplementary Table 15, every row sums to exactly `926,535`, column means sum to `926,535.00`, and sample standard deviations (`n - 1` denominator) match the reported values to eight significant digits. Supplementary Table 23a contains `3,751` GWAS rows, matching the `3,751` GWASs stated in Box 2. Finally, the 2022 Author Correction (`10.1038/s41586-021-04226-3`) only adds two omitted consortium authors to the author list and introduces no numerical revisions.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation across reported tables, text, and figure captions, full-text editorial and prose integrity, and alignment between published cCRE classification methods and the pinned `Version-2` scripts in `weng-lab/ENCODE-cCREs`. Because raw sequencing FASTQ/bigWig files and the full 2.2-million-row rDHS signal matrices reside outside the local bundle, this audit does not re-execute peak calling, `bigWigAverageOverBed` signal aggregation, or t-SNE clustering from raw genomic tracks. Within the audited scope of canonical JATS XML, supplementary summary tables, and linked classification source code, all examined claims are consistent and reproducible.
