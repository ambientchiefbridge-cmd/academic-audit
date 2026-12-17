# Audit Report: eccDNAs are apoptotic products with high innate immunostimulatory activity

- Work ID: `prec-pmc9295135`
- Track: `preclinical-bio`
- DOI: `10.1038/s41586-021-04009-w`
- PMCID: `PMC9295135`
- Journal: `Nature`

## Target Work & Canonical Source Anchors

Wang et al. (2021) isolate extrachromosomal circular DNA (eccDNA) via a three-step alkaline-lysis, PacI/exonuclease digestion, and silica-bead procedure, map eccDNAs across the mouse genome using Nanopore rolling-circle amplification (RCA) and Illumina sequencing, implicate DNase gamma and Lig3 during apoptosis, and show Sting-dependent innate immune stimulation in mouse dendritic cells (BMDCs) and macrophages (BMDMs). Crossref metadata records receipt on February 16, 2021, acceptance on September 7, 2021 (203 days), and online publication on October 20, 2021.

Five immutable public canonical sources anchor this audit:

- `pmc_pmc9295135` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9295135&retmode=xml` (SHA-256: `7e14926fe8a31cd140ecb1946bbc13aa3f2be3216d6725595265af8671f81769`)
- `supp_t3` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC9295135.1/NIHMS1815429-supplement-Supplemental_Table_3.xls` (SHA-256: `2b92892efd2c618f917dc8e7e3ae5a35f7ad3bbd34d5c200be5771899016879e`)
- `supp_t4` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC9295135.1/NIHMS1815429-supplement-Supplemental_Table_4.xlsx` (SHA-256: `1a997057bdd0eafcff2c3dfef7d51f6974e2591662935f81ba14e5d264c81edc`)
- `supp_t5` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC9295135.1/NIHMS1815429-supplement-Supplemental_Table_5.xlsx` (SHA-256: `71602aae214a2b8a39628f6a522a41824a693aa9518a59cc0813e889988f869a`)
- `supp_t6` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC9295135.1/NIHMS1815429-supplement-Supplemental_Table_6.xlsx` (SHA-256: `cfad12b248b5211aed80efe363a99fdaa90e713014f29f39398680046d88e5d0`)

## Audited Claims & Verbatim Quotes

Eight deterministic checks verify RNA-seq differential expression counts, fold-change and adjusted p-value cutoffs, cross-table FPKM conservation, synthetic DNA circle primer geometry, cell-line identity, review chronology, and text integrity. Key verbatim anchors from the canonical JATS XML read as follows:

> "significantly increased the expression of 290 genes [FC (fold change) ≥ 5, p-value < 0.001], including 34 cytokines and chemokines ( Fig. 5a , Supplemental table 4 ), under our experimental conditions" (`pmc_pmc9295135`, Results)

> "Scatter plot showing 380 genes (left panel, red dots) that are significantly induced (FC ≥ 5, adjusted p-value < 0.001; FC and p-value were generated using DESeq2" (`pmc_pmc9295135`, Extended Data Fig. 9d legend)

> "To determine the transfection efficiency of linear DNA and circular DNA, a set of primers (sequence see Supplemental Table 2 ) that contained 5 Phosphorothioate bonds at their 5’end was used to prepare ends protected linear DNA by PCR." (`pmc_pmc9295135`, Methods)

> "HeLa S3 cells were grown in Dulbecco’s modified Eagle’s medium (DMEM) with 10% FBS and 100 U/ml PS." (`pmc_pmc9295135`, Methods)

## Deterministic Forensic Verification

All eight registered checks returned `REPRODUCED_CLEAN`. Inside the network-isolated sandbox (`repro.py`, check `chk_01_reexecution_rnaseq_circles`), direct parsing of `PMC9295135_fullText.xml` alongside all four SHA-256-verified supplemental workbooks confirms exact internal agreement. In Supplemental Table 4 (BMDCs), the four worksheets contain `365` upregulated and `79` downregulated genes against mock transfection (matching Figure 5f), plus `290` upregulated and `67` downregulated genes against linear DNA (matching Figure 5a and Results). In Supplemental Table 5 (BMDMs), the four worksheets contain `506` upregulated and `110` downregulated genes against mock, plus `380` upregulated and `76` downregulated genes against linear DNA (matching Extended Data Fig. 9d). Every gene row in Tables 4 and 5 satisfies both `|log2FoldChange| >= log2(5)` (`min = 2.3220`) and `adjusted_pvalue < 0.001` (`max = 9.360e-4`).

Cross-table reconciliation confirms that Supplemental Table 6 (`Sting-/-` and `Myd88-/-` FPKM workbook) contains the exact same `365` upregulated and `79` downregulated gene lists as Table 4 and matches all `2,190` shared wild-type mock and eccDNA FPKM replicate entries with zero numerical discrepancy. Checks `chk_02_spreadsheet_t4_forensics`, `chk_03_spreadsheet_t5_forensics`, and `chk_04_spreadsheet_t6_forensics` pass full workbook screening with zero flagged anomalies. Check `chk_05_bio_reagent_c2_qpcr` confirms that primers `qR2-Fw` (`CGTACGGGTCCCATATAAACCTGT`) and `qR2-Rv` (`GTAGTTCATCGGGTCAGGCCT`) from Supplemental Table 3 amplify an exact `117 bp` segment from the `200 bp` synthetic `Circle2` LAMA template, matching the Extended Data Fig. 7d diagram. Checks `chk_06_bio_reagent_hela` (`HeLa S3`), `chk_07_editorial_timeline` (`203` days), and `chk_08_llm_prompt_residue` (`0` hits) pass cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under DESeq2 filtering, switching `|log2FoldChange|` from `2.3219` (`5x` fold change) to raw FPKM means tests whether shrinkage altered DEG classification; across `331` upregulated BMDC genes with mock mean FPKM above `0.1`, median `|log2FoldChange - log2(mean_ecc / mean_mock)|` equals `0.400`, with every row preserving fold direction and exceeding `5x` in model estimates. In sequencing summary tables embedded inside Extended Data Figs. 2b and 3a, all eight reported percentages reproduce exact integer divisions to two decimal places: `4,020,393 / 4,046,970 = 99.343%` (`99.34%`), `2,443,525 / 4,046,970 = 60.379%` (`60.38%`), `1,927,361 / 4,046,970 = 47.625%` (`47.62%`), `1,646,531 / 4,046,970 = 40.686%` (`40.69%`), and `104,162,136 / 104,182,680 = 99.980%` (`99.98%`). Multi-read eccDNA classes with `>= 4` events in Fig. 2c sum to `1.28%`, matching the text bound of less than `1.5%`. The `26` deposited GEO records under `GSE165919` equal the `15` BMDC RNA-seq, `9` BMDM RNA-seq, and `2` mESC sequencing libraries described in Methods.

## Falsification Checks & Alternative Explanations

Four automated or external signals were tested and ruled out:

1. Precheck and 15-figure RootSIFT subpanel screening (`plot_curve` and `texture` channels): Precheck flagged four `plot_curve` pairs across Figures 4, 5, and Extended Data Fig. 5, and our full 15-figure scan flagged pairs in Extended Data Figs. 8 and 9 (`nihms-1815429-f0013.jpg` and `f0014.jpg`). Visual inspection of all 15 PMC S3 figures ruled out image reuse: Figures 4 and 5 pairs match shared axis frames and dashed `FC = 5` lines across distinct cytokines and gene-expression scatterplots, while Extended Data Figs. 8 and 9 share R `smoothScatter` density boxes (`0` to `15`) across BMDC vs. BMDM RNA-seq replicates while displaying distinct peripheral outlier points (crop pixel mean absolute difference `6.90` to `13.42`, max `215` to `255` gray levels) backed by separate GEO sample subsets and DEG tables. Gels, blots (Figure 3e, Extended Data Fig. 10b), flow-cytometry plots (Extended Data Figs. 5a, 6a), and AFM fields (Figure 1c, 1e) show distinct features across conditions.

2. Cross-paper lab sweep and reference checks: A senior-author sweep on `Yi Zhang` (`OpenAlex A5100393074`) across `35` open-access PMC papers (`39` S3 figures, `335` subpanels, `131` plots) found `0` confirmed cross-paper duplications. All `53/53` cited DOIs resolved in OpenAlex with `0` retractions.

3. GitHub code inspection: At commit `3f4b1ddab645d39f8966d29274748f48e5e92423` of `YiZhang-lab/eccDNA_RCA_nanopore` (SHA-256 `deaadb8062d3dae4445d17edef30cbf12a616f4ffb8672d58d3a71e64e5b6d5e` for `eccDNA_RCA_nanopore.py`), CLI defaults `--maxOffset 20`, `--minMapQual 30`, `--minDP 4`, and `--minAF 0.75`, as well as `mapping/Snakefile` parameters (`FLO-MIN106`, `SQK-LSK109`, `porechop`, `minimap2`), match the Methods section verbatim.

4. External scrutiny notice: Precheck noted a `2022-06-17` PubPeer URL (`B8DCE434A08F5E716B95629A0CFE4C`). Neither Crossref (`update-to: null`) nor OpenAlex (`is_retracted: false`) lists any correction, expression of concern, or retraction, and a competing Boston Children's Medical Center patent filing is explicitly disclosed in Competing Interests.

## Limitations & Scope of Verdict

This audit verified the JATS XML manuscript, all 15 PMC S3 figure rasters, all 6 supplemental `.xls`/`.xlsx` tables, GEO `GSE165919` metadata, OpenAlex references, and the pinned GitHub repository via `gh api`. Raw FAST5 Nanopore reads, Illumina FASTQ/BAM files, DESeq2 count matrices, FlowJo `.fcs` files, uncropped gel originals, and RT-qPCR Ct spreadsheets were not included in the PMC supplement, and the external PubPeer webpage could not load in headless inspection without an attached browser window (`raw.githubusercontent.com` also closed TLS sockets directly in local `urllib`, so code inspection relied on `gh api` rather than an immutable `repo_code_file` snapshot entry). Consigliere MCP governance was unavailable in this runtime. All findings are bounded to verified public artifacts.

## License & AI-Assistance Disclosure

Prose, tables, and structured audit files are released under `CC0-1.0`, and executable scripts (`repro.py`) are released under `Apache-2.0`. An AI auditing agent (`antigravity-hourly`) prepared and ran the deterministic forensic verification, spreadsheet auditing, image inspections, and bundle checks.
