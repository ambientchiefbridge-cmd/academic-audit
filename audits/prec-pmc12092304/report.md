# Audit Report: prec-pmc12092304

## Target Work & Canonical Source Anchors

This audit evaluates van Olst et al. (2025), "Microglial mechanisms drive amyloid-beta clearance in immunized patients with Alzheimer's disease," published in Nature Medicine (DOI `10.1038/s41591-025-03574-1`, PMCID `PMC12092304`, OpenAlex `W4408201841`, catalog work ID `prec-pmc12092304`). Priority scoring assigned weight 28.3 (impact 19.1, detection surface 6.0, association 3.2) with no prior confirmed findings linked to the author team, handling editor Jerome Staal, or Northwestern University in `priority_profile.json`. Canonical JATS XML verification uses Europe PMC/NCBI E-utilities (`PMC12092304`, 237,335 bytes, SHA-256 `3e5335396710c3358f2e63e9fc2527d453e11204b7ca46a206282be47f42dc7c`) and the linked Author Correction JATS XML (`PMC12092273`, DOI `10.1038/s41591-025-03664-0`, 17,511 bytes, SHA-256 `539f9cc5b606ae89a6d69f384a19206a02a9e647d432a7f3f366f9c92e73db1b`). For numeric cross-checks of tables, cell counts, and regression code, we also inspected the deposited Springer Nature Source Data Excel workbooks (`MOESM2_ESM.xlsx` through `MOESM6_ESM.xlsx`), Extended Data Table images (`Tab1_ESM.jpg` through `Tab3_ESM.jpg`), main figure images (`Fig1_HTML.jpg` through `Fig5_HTML.jpg`), and `Correlation/AN1792_clinical_hallmarks.R` from the authors' GitHub repository (`gatelabNW/AD_Immunization`).

## Audited Claims & Verbatim Quotes

Five canonical claims in `PMC12092304_fullText.xml` and one erratum notice in `PMC12092273` were extracted and anchored:

1. Cortical layer III differential expression overlap (`//body//sec[title='Active Aβ immunization sustains inflammation at the Aβ niche']/p[2]`):

```text
Cortical layer III exhibited many DEGs in both iAD versus nAD and nAD versus NND comparisons. This high level of transcriptomic dysregulation led us to further examine this cortical layer. Nearly all cortical layer III DEGs were unique to iAD or nAD compared to their controls, with only 7.1% shared (Fig. 1f ).
```

2. AN1792 cohort selection (`//body//sec[title='AN1792 study cohort']/p[1]`):

```text
Notably, 3 of the 16 AD brains (cases 2, 3 and 9) were omitted due to low RNA quality scores, leaving a final cohort of 13 iAD samples.
```

3. Microglial `TREM2` and `APOE` correlations with AN1792 clinical hallmarks (`//body//sec[title='Shared microglial response drives Aβ clearance after immunization']/p[5]`):

```text
We correlated TREM2 and APOE expression with clinical data for AN1792 patients, finding a positive correlation between AN1792 antibody titer and TREM2 / APOE expression in microglia-enriched ST spots (Fig. 5v ). There was also a trend toward a negative correlation between APOE expression and Aβ plaque score assessed throughout the neocortex using a standardized method 16 .
```

4. Competing interests disclosure (`//back/notes[@id='FPar4']`):

```text
Competing interests J.A.R.N. has been a consultant/advisor relating to AD immunization programs for Elan Pharmaceuticals, GlaxoSmithKline, Novartis, Roche, Janssen, Pfizer, Biogen and Eisai. D.B. has been a consultant/advisor relating to AD immunization programs for Elan Pharmaceuticals and Biogen. D.G. has been a consultant/advisor relating to AD therapies for Merck and Novo Nordisk. They have no financial interest in relation to AD immunotherapy. The other authors declare no competing interests.
```

5. Author Correction (`PMC12092273`, `//body`):

```text
In the version of this article initially published, there were typographical errors in the heading of Fig. 5u, where “AN1792” appeared as “AN179”; in Fig. 5v, where “ P adj. <0.1” appeared as “ P adj. <0.01”; and in Extended Data Fig. 5i, top-left x -axis label, where “AN1792” appeared as “AN179.”
```

## Deterministic Forensic Verification

Executing `tools/verify_audit.py` establishes an overall verdict of `REPRODUCED_CLEAN` across five verified deterministic checks:

- Check `chk-l3-shared-deg-conservation` (`contingency` -> `REPRODUCED_CLEAN`): From `MOESM2_ESM.xlsx` (`l3_iAD_nAD` with `552` DEGs and `l3_nAD_NND` with `784` DEGs) and Figure 1f (`695` nAD-unique, `463` iAD-unique, `89` shared), the intersection ratio is `89 / 1,247 = 7.1371%`, rounding exactly to the printed `7.1%`.
- Check `chk-an1792-cohort-sex-contingency` (`contingency` -> `REPRODUCED_CLEAN`): Extended Data Table 1 lists `6` NND (`2F, 4M`), `6` nAD (`2F, 4M`), and `13` iAD (`7F, 6M`, comprising `6` iAD-lim and `7` iAD-ext) donors (`N = 25`). Row totals `[6, 6, 13]` and sex contingency (`chi2 = 1.0656`, `p = 0.5870`) verify demographic balance cleanly.
- Check `chk-corr-trem2-titre-nhst` (`nhst` -> `REPRODUCED_CLEAN`): Recomputing the two-tailed t-transformation on partial Spearman `r = 0.826488` with `df = 13 - 4 - 2 = 7` (from `AN1792_clinical_hallmarks.R` adjusting for sex, age, average detected genes, and genomic DNA percentage) yields `p = 0.006020`, matching `MOESM6_ESM.xlsx` (`p = 0.006020`, `BH padj = 0.006020`) with zero decision divergence.
- Check `chk-corr-apoe-plaque-nhst` (`nhst` -> `REPRODUCED_CLEAN`): Partial Spearman correlation between microglial `APOE` expression and Method 2 neocortical plaque score (`r = -0.714013`, `df = 7`) yields exact unadjusted `p = 0.030719` (`MOESM6_ESM.xlsx`: `0.030719`, `BH padj = 0.061437`), matching `"a trend toward a negative correlation"` and the Author Correction (`PMC12092273`) updating Figure 5v's dashed threshold label from `<0.01` to `<0.1`.
- Check `chk-coi-funding-clean` (`funding_coi` -> `REPRODUCED_CLEAN`): All five JATS `<funding-group>` grants trace to public and philanthropic sponsors (`NIH/NINDS`, `NIH/NIA`, `BrightFocus Foundation`, `Alzheimer's Association`, `Alzheimer Nederland`) with disclosed industry consulting roles for J.A.R.N., D.B., and D.G. and no undisclosed tobacco or food-industry corporate parent.

![Multi-omics source data conservation and Spearman NHST verification](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Beyond the five anchored kernel checks, deposited Excel source tables verify exact sample and cell conservation throughout the study: `MOESM4_ESM.xlsx` (`scRNAseq_broad_celltypes`) sums to exactly `101,371` cells across 16 regional sections (`Fig. 3g: n cells = 101,371`) and `6,792` myeloid plus T immune cells (`Fig. 3m: n cells = 6,792`), and `MOESM6_ESM.xlsx` (`Aß_clusters`) sums to exactly `31,461` plaque-associated ST spots (`Fig. 5d: n spots = 31,461`). Step-up Benjamini-Hochberg recomputation across all 12 `(TREM2, APOE)` pairs in `GM_Mg_pathological_correlations` reproduces every published adjusted p-value to at least nine decimal places, and visual inspection of cropped confocal panels `Fig. 2j` and `Fig. 2k` confirms distinct tissue fields of view despite shared donor identifier `AN1792 iAD-lim (102-19)`.

## Falsification Checks & Alternative Explanations

Before finalizing `REPRODUCED_CLEAN`, we tested three potential false-positive leads: (1) Extended Data Table 1 prints integer death ages averaging `74.83`, `79.67`, and `80.00` years versus `74.93`, `79.60`, and `79.97` years in Methods because Methods computed means from unrounded decimal ages rather than rounded table integers; (2) early Figure 5v copies printed `P adj. <0.01` for a marker (`padj = 0.0614`), which was formally resolved via `PMC12092273` (`March 28, 2025`) to `<0.1` alongside `"AN179"` typo fixes; and (3) comparative review of linked work `PMC9122025` for corresponding author David Gate (`ORCID 0000-0003-0481-9657`) showed consistent competing-interest reporting.

## Limitations & Scope of Verdict

This audit verified public JATS XML, the March 2025 Author Correction XML, deposited Excel summary tables (`MOESM2` to `MOESM6`), R correlation scripts, and published figure images without re-running upstream raw FASTQ alignment or `Seurat`/`DESeq2`/`MAST` pipeline execution from binary `.rds` or `.h5ad` objects archived on GEO (`GSE263034`, `GSE263038`, `GSE263079`, `GSE282928`).

## License & AI-Assistance Disclosure

This audit record (`report.md`, `proof.json`, `source_snapshot.json`) and diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification kernel and inspection scripts operate under `Apache-2.0`. Automated retrieval, statistical recomputation, and draft synthesis were assisted by `antigravity-hourly`, with every quoted anchor, sample total, and test statistic independently verified.
