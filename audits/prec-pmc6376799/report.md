# Audit Report: prec-pmc6376799

## Target Work & Canonical Source Anchors

This audit examines Haage et al. (2019), "Comprehensive gene expression meta-analysis identifies signature genes that distinguish microglia from peripheral monocytes/macrophages in health and glioma," published in Acta Neuropathologica Communications (vol. 7, article 20, DOI `10.1186/s40478-019-0665-y`, `PMC6376799`, PMID `30764877`, OpenAlex `W2932856647`). The manuscript was received 2018-12-17, accepted 2019-01-22 (36 days), and published online 2019-02-14. All 15 `<contrib>` elements in JATS XML carry `contrib-type="author"`, so `work_meta.editors` is recorded as empty. A published correction (`PMC6947830`, DOI `10.1186/s40478-019-0875-3`, published 2020-01-08) updated the figure captions and republished Figs. 1, 3, and 5; specifically, it corrected Fig. 1c to state an FPKM threshold of 70 and updated Figs. 3 and 5 to state log10 fold-change axes.

Canonical source bytes anchored in `source_snapshot.json` are the NCBI PMC JATS XML for `PMC6376799` (SHA-256 `e9f07ccc3a78fea1085b5c093dff7f6c89a3bbe56fedf89c3242e8d7ecdf68fe`) and the correction JATS XML for `PMC6947830` (SHA-256 `1a58865609499ad966b606aaa071697beac958c5427b625a82f376ac811589c4`). Public NCBI GEO count and expression matrices used for sandboxed re-execution are `GSE86573_raw_counts.txt.gz` (SHA-256 `5d486c6550cb339b40065413daf677345f3a4004dc7859f5afd5750ccbce58ec`, subset `data/gse86573_subset.csv`, SHA-256 `dfdff4c9ddbe24f3b746229be3f5292e75c517aba5d917567921d8479dbca834`) and `GSE65868_GBM_gene_fpkm.tsv.gz` (SHA-256 `318800b27cef20e8bbaa4f9ef31363b0096099881919f18c2aac265229fa3a8d`, subset `data/gse65868_subset.csv`, SHA-256 `c3ed82e518fa08180aed92d1e95fab00ed5f347a6083b730c6fab8355f9b9f70`).

Cross-audit context from `priority_profile.json` links this article by shared funder (`NCI NIH HHS` / `National Cancer Institute`, grant `1U01CA160882`) to seven prior confirmed audits (`appl-pmc5358512`, `appl-pmc7850547`, `appl-pmc9140236`, `clin-pmc13157340`, `clin-pmc6656521`, `prec-pmc10954546`, and `psyc-pmc13615244`). None of those links involve shared authors, editors, or the same sign-inversion discrepancy pattern documented here.

## Audited Claims & Verbatim Quotes

Three core statements in `PMC6376799` rely on the GL261 (`GSE86573`) and RCAS (`GSE65868` and `GSE86573`) RNA-seq fold-change comparisons plotted in Fig. 5:

1. Discussion claim on `Ccr2`: "This problem is further underscored by the observation that Ccr2 was enriched in glioma-associated monocytes/macrophages in both RCAS-tumor datasets, while it was enriched in glioma-associated microglia isolated from the GL261-tumors (Fig. 5)."
2. Discussion claim on `Cd45` (`Ptprc`): "In addition, we found that Cd45 expression was enriched in glioma-associated microglia relative to glioma-associated monocytes/macrophages (Fig. 5a, c)."
3. Methods description of Fig. 5: "RNA sequencing datasets from high-grade glioma-associated microglia and monocytes/macrophages isolated from experimental RCAS or GL261 tumors were extracted from GSE86573 or directly from the published manuscript (Table 1) [5]. Log2 fold changes in glioma-associated microglia relative to monocytes/macrophages were calculated for all microglia signature (SGMic) and monocyte/macrophage signature (SGMac) genes, including conventionally used markers (Cx3cr1, Cd11b, Cd45, Ccr2), and the data plotted accordingly."

The Discussion also notes that `Cx3cr1`, `Cd11b`, and `Cd45` were all enriched in microglia in the RCAS/TVA cohort (`GSE65868`), while `Ccr2` was enriched in macrophages.

## Deterministic Forensic Verification

Re-execution of the 20 audited genes in `GSE86573` (`GL261_MG`: `80766_GL261_MG`, `80767_GL261_MG`, `80769_GL261_MG`; `GL261_BMDM`: `80766_GL261_BMDM`, `80767_GL261_BMDM`, `80769_GL261_BMDM`) using `log10(mean_CPM_MG / mean_CPM_MAC)` reproduces 16 of the 20 plotted bars in the republished corrected Fig. 5c (`PMC6947830`, `40478_2019_875_Fig3_HTML.jpg`) to within `0.022` log10 units (under 1 pixel at `39.75` pixels per log10 unit). The positive-control witness `repro_cx3cr1.py` verifies `Cx3cr1` at `+0.5155` versus `+0.516` measured (`delta = 0.0005`).

The remaining 4 bars in corrected Fig. 5c match the exact absolute magnitude of `log10(mean_CPM_MG / mean_CPM_MAC)` to within `0.020` log10 units, with inverted sign (`-1 x log10(MG / MAC)`):

- `Ccr2` (`repro.py`): recomputed `-1.0986` (`MG` CPM `12.027` vs. `MAC` CPM `150.939`), plotted `+1.119`, divergence `2.218`, inverted residual `0.020`.
- `Ptprc` / `Cd45` (`repro_cd45.py`): recomputed `-0.3702` (`MG` CPM `329.820` vs. `MAC` CPM `773.469`), plotted `+0.390`, divergence `0.760`, inverted residual `0.020`.
- `Itgam` / `Cd11b` (`repro_cd11b.py`): recomputed `+0.4372` (`MG` CPM `933.130` vs. `MAC` CPM `341.015`), plotted `-0.440`, divergence `0.877`, inverted residual `0.003`.
- `Mki67` (`repro_mki67.py`): recomputed `+0.1654` (`MG` CPM `121.647` vs. `MAC` CPM `83.120`), plotted `-0.164`, divergence `0.329`, inverted residual `0.001`.

The `reexecution_sandbox` kernel records these four verified sign inversions under the taxonomy code `UNDECLARED_SUBSET_DEPENDENCE` because the declared computation diverges from the plotted value while the counterfactual transformation reproduces it within tolerance. Here the verified counterfactual is a ratio/sign inversion (`log10(MAC / MG) = -log10(MG / MAC)`), not a sample subset.

![Comparison of recomputed GSE86573 GL261 log10(MG/MAC) ratios versus plotted bars in corrected Fig. 5c (PMC6947830)](diagrams/mechanism.svg)

Additional verified checks returned clean results. All 17 qRT-PCR primer pairs in Table 2 matched exact `Mus musculus` transcripts in Ensembl (7 genes: `C3`, `Emilin2`, `F10`, `F5`, `Gda`, `Gpr34`, `Mki67`) or NCBI RefSeq (10 genes: `Fcrls`, `Hp`, `Hprt`, `Olfml3`, `P2ry12`, `P2ry13`, `Sell`, `Siglech`, `Slc2a5`, `Tmem119`), with amplicons from 95 to 249 bp. All 32 Table 1 GSM accessions, all 12 `GSE65868` sample records, and all 9 Hickman 2013 SRA runs (`SRX424857`, `SRX424861`, `SRX424878` through `SRX424925`) resolved to `Mus musculus` records matching their reported tissues and cell types. The `funding_coi` check (`intra_xml_industry_funder_omission`) returned `REPRODUCED_CLEAN` because the NCI grant `1U01CA160882` is a federal research grant rather than a corporate FundRef parent (factually, `1U01CA160882` appears in JATS `<funding-group>`, PubMed, and OpenAlex, but is not mentioned in the body Funding paragraph).

## Counterfactual Mechanism & Sensitivity Analysis

Testing alternative normalizations and estimators confirms the sign inversions in GL261 are invariant to analytical choices. Across pooled CPM, mean sample CPM, and DESeq2 median-of-ratios normalization, `Ccr2` remains strongly macrophage-enriched (`-1.087`, `-1.099`, and `-3.92` log2 = `-1.180` log10), `Ptprc` remains macrophage-enriched (`-0.370`, `-0.370`, and `-1.47` log2 = `-0.443` log10), `Itgam` remains microglia-enriched (`+0.440`, `+0.437`, and `+1.22` log2 = `+0.367` log10), and `Mki67` remains microglia-enriched (`+0.172`, `+0.165`, and `+0.30` log2 = `+0.090` log10).

In the `GSE65868` RCAS cohort (`S1` through `S4` tumor microglia vs. `S5` through `S8` tumor macrophages, interleaved in the GEO file header), `Ptprc` (`Cd45`) is also lower in microglia in 4 of 4 paired tumors (mean FPKM `94.40` vs. `108.46`, `log2(MG/MAC) = -0.200`, paired `t = -3.648`, `p = 0.03555`), contrary to the prose statement and plotted Fig. 5a bar (`+0.316`). Similarly, in the `GSE86573` RCAS cohort (Fig. 5b), `Ptprc` is `-0.297` log10 and `Mki67` is `+0.133` log10.

## Falsification Checks & Alternative Explanations

Four falsification checks were evaluated before confirming the discrepancy:

1. Duplicate gene rows: Neither `GSE86573_raw_counts.txt.gz` nor `GSE65868_GBM_gene_fpkm.tsv.gz` contains duplicate entries for any of the 20 audited genes.
2. Sample-label transposition: In `GSE86573` GL261, all 16 other genes (`SGmic`, 7 of 8 `SGmac`, and `Cx3cr1`) match the plotted sign and magnitude within `0.022` log10 units, excluding a global swap of the MG and BMDM groups. Per-sample raw counts show the true direction in all 3 of 3 matched tumors for `Ccr2` (`98 vs 4738`, `142 vs 1732`, `488 vs 2723`), `Ptprc` (`8466 vs 20533`, `7246 vs 15581`, `3422 vs 10247`), `Itgam` (`27314 vs 5402`, `19568 vs 10033`, `7218 vs 4856`), and `Mki67` (`2573 vs 2088`, `1905 vs 1610`, `2728 vs 1308`).
3. Correction coverage: `PMC6947830` updated axis labels to `log10` and republished Fig. 5 (`40478_2019_875_Fig3_HTML.jpg`), retaining all four sign inversions in Panel c. Note that `Fcrls` in Bowman et al. RCAS (`+0.05` log2 vs. naive `Brain_MG`) reproduces the exact sole exception described in the prose for Additional file 4, confirming column alignment.
4. Upstream metadata check: Bowman et al. (2016, `PMC5450644`) describes `Cd45` strictly as a FACS surface gating marker (`Cd45low` microglia, `Cd45high` BMDM), consistent with macrophage-higher `Ptprc` mRNA.

## Limitations & Scope of Verdict

This audit establishes an objective, reproducible sign discrepancy between four plotted bars in corrected Fig. 5c (`PMC6947830`) and the deposited `GSE86573` count matrix, affecting the Discussion's prose interpretation of `Ccr2` and `Cd45` in GL261 tumors. It also notes the `Ptprc` direction mismatch in `GSE65868` and the axis-label discrepancy in corrected Fig. 5a (where values span `-4.75` to `+3.86` under a `log10` label). Pixel digitization of the republished JPEG carries roughly `+-0.025` log10 uncertainty, which is over an order of magnitude smaller than the observed sign-flip residuals (`0.329` to `2.218`). These findings document computational and reporting discrepancies only and do not address author intent or invalidate the broader `SGmic`/`SGmac` signature panels, for which all 8 `SGmic` and 7 of 8 `SGmac` bars in Fig. 5c reproduce cleanly.

Note also two secondary contextual observations outside the core `FINDING_CONFIRMED` checks: Table 1 includes both technical re-processings (Aroma and Expression Console) and RNA-seq runs of shared biological samples (`S6-1114545` and `S3-1114542`) from Pong et al. (2013, `GSE46686`/`GSE46688`/`GSE46690`), and the Fig. 3a caption contains a parenthetical typographical error (`CD45low` following `CD45high` for spleen monocytes).

## License & AI-Assistance Disclosure

Audit records, structured witness files, report prose, and diagrams in this bundle are released under `CC0-1.0`. Verification scripts (`repro.py`, `repro_cd45.py`, `repro_cd11b.py`, `repro_mki67.py`, and `repro_cx3cr1.py`) are released under `Apache-2.0`. This audit was produced with AI assistance (`antigravity-hourly`) and verified deterministically against canonical NCBI PMC JATS XML and pinned NCBI GEO datasets.
