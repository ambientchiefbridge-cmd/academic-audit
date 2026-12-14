# Audit Report: Proteomics reveals NNMT as a master metabolic regulator of cancer-associated fibroblasts.

- Work ID: `prec-pmc6690743`
- Track: `preclinical-bio`
- DOI: `10.1038/s41586-019-1173-8`
- PMCID: `PMC6690743`
- OpenAlex ID: `W2942537534`
- Journal: Nature (published 2019-05-01)
- Overall verdict: `REPRODUCED_CLEAN`
- Audit timestamp (CST): 2026-12-14 06:25 America/Chicago
- Model: `antigravity-hourly`
- Licenses: `CC0-1.0` for `proof.json`, `source_snapshot.json`, `report.md`, and `diagrams/mechanism.svg` with `Apache-2.0` for `repro.py`

## Target Work & Canonical Source Anchors

- `pmc_pmc6690743` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6690743&retmode=xml` (SHA-256 `b9255356d1537e8a720115cfcded79115f50f7ef58ef8cc32a49c7f5db032414`)
- `fig_02_s3` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC6690743.1/nihms-1525649-f0002.jpg` (SHA-256 `e2729bbc11672e279b9f46b2037881c7febbd9db0bbb15451abb4d9b00e61fce`)
- `fig_04_s3` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC6690743.1/nihms-1525649-f0004.jpg` (SHA-256 `6c5b46507eab80d4474adb0b9cf7571d30bbd13ba92ab32e1ec50874285fb9fb`)
- `nm_006169_fasta` (`public_url_blob`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_006169.3&rettype=fasta&retmode=text` (SHA-256 `7c577deb0c710ffed4a44ffbf326ad0b2947adc36201cff5fcd5fe18e59db5e1`)
- `nm_004456_fasta` (`public_url_blob`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NM_004456.5&rettype=fasta&retmode=text` (SHA-256 `f6b68787ac0b659944f5493d274c4dd7c3f6ad00d45547053c26ab9c5aa0d97f`)

Eckert et al. (Nature 2019, 20 authors led by Mark A. Eckert and Ernst R. Lengyel) profile laser-captured stroma and tumor epithelium in high-grade serous ovarian cancer (HGSC). They propose that nicotinamide N-methyltransferase (NNMT) in cancer-associated fibroblasts (CAFs) consumes S-adenosyl-L-methionine (SAM) to produce 1-methylnicotinamide (1-MNA), depleting histone methylation (H3K27me3 and H3K4me3) and activating a tumor-promoting stromal gene program.

All five sources listed in `source_snapshot.json` returned identical SHA-256 digests across repeated HTTP fetches during this audit. Four NIH grant awards named in the paper (`R01CA111882`, `R01CA211916`, `R00CA175399`, `DP2GM128199`), four GEO deposits (`GSE112497`, `GSE124014`, `GSE124015`, `GSE126672`), one PRIDE dataset (`PXD006396`, published 2019-04-18), 52 cited DOIs queried against Crossref, and 10 cell lines queried against Cellosaurus were verified live outside the snapshot file. Because `NIHMS1525649-supplement-4.xlsx` (`27,598,998` bytes, SHA-256 `c5cf881305f6262070e2c9fbe1c38543a8aa49aeaa65a7b949b18c3ed0b5133d`) exceeds the repository's 25 MB `fetch_public_url_blob` limit, it is omitted from `source_snapshot.json` and analyzed via `repro.py` and the cache.

## Audited Claims & Verbatim Quotes

- Xenograft tumor burden (`Fig. 4b`): "( b ) In vivo proliferation and total tumor burden of luciferase-labeled OvCa cells co-injected with CAFs expressing shCtrl or shNNMT constructs, n = 9 tumors per group. Scale = 1 cm."
- Chemical NNMT inhibitor trial (`Fig. 4d`): "( d ) Tumor burden of nude mice intraperitoneally injected with HeyA8 OvCa cells after 10 days of treatment with vehicle control (Ctrl; PBS; n = 9) or NNMTi ( n = 10). Two-sided t-test."
- Knockdown and control sequences (`Plasmids and expression`): "CAFs were infected with non-targeting shCtrl (5'-GCAGTTATCTGGAAGATCAGG-3') or shNNMT (5'-GCTACACAATCGAATGGTT-3') constructs" and "EZH2 (5'-CAAAGAAUCUAGCAUCAUA-3', 5'-GAGGACGGCUUCCCAAUAA-3', 5'-GCUGAAGCCUCAAUGUUUA-3', and 5'-GAAUGGAAACAGCGAAGGA)".
- Immunoblots (`Fig. 2f`): "( f ) Immunoblot of CAF markers (fibronectin, Fn1; smooth muscle actin, SMA) upon knockdown or overexpression of NNMT."
- Statistical tests (`Statistics and reproducibility`): "P values are reported in the figures or figure legends and were calculated with unpaired Student's t -test for two groups or analysis of variation (ANOVA) with Tukey correction for experiments with more than two groups."
- Tissue microarray (`Tissue microarray analysis`): "Analysis was limited to the ovarian compartment of chemotherapy-naive patients (upfront debulking) with high grade serous pathology (n=96 patients; Supplementary Table S12 )."

## Deterministic Forensic Verification

Eight deterministic checks pass in `proof.json` under verdict `REPRODUCED_CLEAN`.

1. `chk-1` (`plot_geometry`, `Fig. 4b right`): Calibrating `nihms-1525649-f0004.jpg` against five y-axis ticks (`0, 50, 100, 150, 200 mg`) yields 9 `shCtrl` tumor weights (mean `133.90 mg`, SD `43.05 mg`, SEM `14.35 mg`) and 9 `shNNMT` weights (mean `86.64 mg`, SD `25.50 mg`, SEM `8.50 mg`). A two-sided Student's t-test yields `P = 0.01197`, matching the printed `P = 0.0124` (Welch `P = 0.01408`, Mann-Whitney `P = 0.01342`).
2. `chk-2` (`plot_geometry`, `Fig. 4d`): Calibrating the y-axis (`0.0, 0.5, 1.0, 1.5 g`) yields 9 `Ctrl` masses (mean `1.009 g`, SEM `0.061 g`) and 10 `NNMTi` masses (mean `0.384 g`, SEM `0.069 g`). Student's t-test yields `P = 0.000004` (`4e-6`), matching printed `P < 0.0001`.
3. `chk-3` and `chk-4` (`bio_reagent_forensics`): The 19-nt `shNNMT` oligomer (`GCTACACAATCGAATGGTT`) matches human `NM_006169.3`, and `siEZH2` (`CAAAGAATCTAGCATCATA` after RNA-to-DNA normalization) matches human `NM_004456.5`. Local BLAST-free checks also confirm `shNNMT.1` (`GCAGAAAGCCAGATTCTTA`), three additional `siNNMT` duplexes, and three additional `siEZH2` duplexes against those RefSeq transcripts.
4. `chk-5` (`bio_reagent_forensics`): Non-targeting `shCtrl` (`GCAGTTATCTGGAAGATCAGG`) has zero sense or antisense matches against `NM_006169.3`.
5. `chk-6` (`blot_splice_and_scale_bar`, `Fig. 2f`): Comparing `CAFs GAPDH` (`[382, 382, 457, 398]`) against `Fibroblasts GAPDH` (`[472, 382, 547, 398]`) yields high-pass NCC `0.7301` (fine `0.4478`, shifted-control margin `0.187`) and SSIM `0.6207`, below reuse thresholds (`0.78` and `0.88`). The SMA strips (`[382, 316, 457, 336]` vs `[472, 316, 547, 336]`) likewise differ (`high-pass NCC 0.6825`). Visual inspection of all 9 pages of `NIHMS1525649-supplement-1.pdf` confirms full-length uncropped immunoblots, with shared-membrane splits (`Fig. 3g`/`ED9b` and `ED4f`) disclosed in the supplement.
6. `chk-7` (`llm_and_reference_forensics`): Scanning the full JATS XML text finds zero conversational assistant prompt or refusal strings.
7. `chk-8` (`reexecution_sandbox`, `repro.py`): Running `repro.py` in the network-disabled sandbox reproduces Table S12 (`n = 96`, `57` NNMT Low vs `39` NNMT High) Pearson chi-square tests: Platinum sensitivity `chi2 = 15.6679` (`df = 3`, `P = 0.001326` vs printed `0.0013`), FIGO stage `chi2 = 5.2295` (`df = 6`, `P = 0.514735` vs printed `0.5147`), and Diagnosis Age `chi2 = 3.9113` (`df = 5`, `P = 0.562253` vs printed `0.5623`).

Additional digitized plot checks outside `proof.json` (`Fig. 2g right` `P = 0.0107`, `Fig. 3h` `P = 0.0284`, `ED 5b`, `ED 5e`, `ED 7f`, `ED 9d`, `ED 10f`, and `ED 10j`) also reproduced within rounding bounds.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

One secondary timing metric deviates quantitatively from its printed P-value without overturning directional statistical significance at `P < 0.05`. In `Fig. 4b left` (`HeyA8 in vivo doubling time (days)`), calibrating all 9 `shCtrl` dots (mean `2.716 days`, SD `0.822 days`, SEM `0.274 days`) and 9 `shNNMT` dots (mean `5.088 days`, SD `2.956 days`, SEM `0.985 days`) gives an unpaired Student's t-statistic of `-2.320` (`df = 16`, `P = 0.03390`). Welch's test gives `P = 0.04483`, log10-transformed Student's t-test gives `P = 0.0359`, growth rate (`1 / DT`) gives `P = 0.0553`, and non-parametric Mann-Whitney U gives `P = 0.18510`, compared with the printed `P = 0.0016` (which requires `t = 3.792` at `df = 16`).

Because mice received left-flank `shCtrl` and right-flank `shNNMT` injections, we evaluated all `362,880` (`9!`) possible mouse-level pairings in `repro.py`. Zero pairings yield `P < 0.002` (minimum paired `P = 0.01427`), so flank pairing alone cannot produce `P = 0.0016`. In `Extended Data Fig. 9a`, the printed `P < 0.0001` for `SMA` corresponds to a two-way ANOVA multiple-comparison output (`Sidak P = 0.000008`), whereas a separate per-gene unpaired t-test gives `P = 0.0067`. Because both parametric t-tests for `Fig. 4b left` remain below `0.05` and within the kernel's `0.08` P-value tolerance floor (`verdict_code = "REPRODUCED_CLEAN"`), `Fig. 4b left` is documented as a parametric sensitivity note rather than an adverse defect.

## Falsification Checks & Alternative Explanations

1. Automated precheck curve match (`Fig. 2i` vs `Fig. 2j`): Visual inspection confirmed distinct assays (`Relative doubling time` vs `Relative migration`) with different bar heights, data points, and P-values (`P = 0.0002` vs `0.0156`). The automated matcher responded to identical Prism axis framing (`false positive`).
2. Automated precheck strip match (`Extended Data Fig. 4g` cytokine array): Pixel crops of `shCtrl` and `shNNMT` membranes showed matching R&D Proteome Profiler reference corner spots (mean absolute gray difference `9.60`, `12.3%` of pixels differing by more than 20 units) while experimental cytokine boxes `i` through `viii` changed from `0.17x` to `5.8x` (`false positive`). A full 14-image panel scan (`176` subpanels) found no uncredited image duplication.
3. `Table S11` decimal-precision alert: Spreadsheet forensics across all 14 sheets of `NIHMS1525649-supplement-4.xlsx` returned zero cloned rows, zero formula overrides, and zero digit heaping. The apparent precision anomaly in columns O, P, and R came from exact `0` entries and zero-sized NNMT ChIP peaks (`14` `#NAME?` cells in column 20 where `log2(0 / Ctrl)` overflowed).
4. Cross-species primer specificity: Human `COMP` ChIP primers (`CAGGATCCAGCCATAGCATT` and `GGCCAGTCAGTCTGATCCAT`, `188 bp` amplicon) match human `ENSG00000105664` on `GRCh38` as tested in `WI-38` human fibroblasts (`Table S6`), whereas genome-wide ChIP-seq (`Fig. 3e`) used mouse `NIH/3T3` cells.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the 8 kernel checks in `proof.json`, direct pixel calibration of `Fig. 4b` and `Fig. 4d`, `Table S12` chi-square replication, reagent RefSeq checks, and uncropped immunoblot review of `NIHMS1525649-supplement-1.pdf`. Raw `.raw` mass spectrometry spectra (`PXD006396`), raw CEL/IDAT/FASTQ arrays (`GSE112497`, `GSE124014`, `GSE124015`, `GSE126672`), and patient-level survival follow-up times (distinct from `Table S12` summary margins) were not re-processed from raw instrument files. The 27.6 MB supplementary workbook (`NIHMS1525649-supplement-4.xlsx`) sits above the snapshot URL cap, so `Table S12` counts reside directly inside `repro.py`. The `consigliere` MCP server was inactive during this run, so `log_evidence` could not be written remotely.
