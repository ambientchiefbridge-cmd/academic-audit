# Independent Audit Report: ml-pmc13623378 (PMC13623378)

Audit verdict: `FINDING_CONFIRMED` (`does_not_affect_headline`, `tier2_table_arithmetic`).
Prepared by `antigravity-hourly` on `2026-12-19`. Report text and SVG diagram are released under `CC0-1.0`. Verification scripts (`repro.py`) are released under `Apache-2.0`.

![Comparison of published Methods and caption claims against verified XML, code, and notebook evidence](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

- Title: Single-cell spatial mapping reveals reproducible cell type organization and spatially dependent gene expression in gastruloids.
- Journal: eLife, vol. 15, published `2026-09-29`, ISSN `2050-084X`.
- Identifiers: DOI `10.7554/eLife.109268` (version `10.7554/elife.109268.3`), PMCID `PMC13623378`, PMID `42808695`, OpenAlex `W7214771770`. Preprint DOI `10.1101/2025.07.14.664617` (`bioRxiv` v1 `2025-07-14`, v2 `2025-07-31`, v3 `2026-05-13`).
- Authors: Catherine Triandafillou (ORCID `0000-0002-6715-3795`), Pranav Sompalle, Yael Heyman, Arjun Raj (ORCID `0000-0002-2915-6960`). University of Pennsylvania.
- Editors listed in JATS XML: Rio Sugimura (reviewing editor), Aleksandra M Walczak (senior editor).
- Canonical snapshot anchor (`source_snapshot.json`): `pmc_pmc13623378` (`jats_xml`, NCBI E-utilities `efetch`, SHA-256 `5d4a7811d0a99b2bbbe4a55901fee8e8e2bd543bd8bf6f41e6d90f8fb6cdedbc`).
- Companion deposited archives inspected externally (not pinned in `source_snapshot.json` because `raw.githubusercontent.com` closed connections in this environment):
  - Software Heritage-pinned `arjunrajlaboratory/l-metric` commit `249ee0f2862d3fe48310b33c31f107da2c17472e` (`2025-01-10`, `l_metric_calculator/l_metric_calculator.py`, SHA-256 `ce0ce32e7dadd779d65423e9a580de79fea92c6a6ef33772676a246e242a6fdf`) and unmerged branch `update-l-metric-calculator` commit `1840dd49615227456745022e97f510fdd1ebb7fd` (`2026-05-10`).
  - Software Heritage-pinned `arjunrajlaboratory/SGanalysis` commit `3410f4c89a7931bbd1f82ae22b96d01e72cd68b5` (`2025-03-03`).
  - Zenodo DOI `10.5281/zenodo.22233771`: `extractionScripts.zip` (`289,282` bytes, MD5 `e2018532087db054d8aad7c5e55e7d3f`, SHA-256 `ed55ffe727d8c3ec59a1f94a11721292d5ae0890a7a76995be399b097ddf4575`) and `plotScripts.zip` (`50,514,551` bytes, MD5 `0d7ba4b5f3145937a6b71ba8385628be`, targeted entries extracted via HTTP Range requests).
  - PMC S3 figures inspected: `fig1`, `fig1-figsupp4`, `fig2`, `fig2-figsupp1`, `fig2-figsupp2`, `fig3`, `fig3-figsupp2`, `fig3-figsupp3`, `fig3-figsupp4`, `fig4-figsupp4`, `fig6`, `fig6-figsupp2`.
- Competing interests and generative AI disclosure: `fn[@id='conf2']` discloses that Arjun Raj receives royalties on Stellaris RNA FISH probes and serves as SAB member, consultant, or co-founder of Spatial Genomics (maker of the GenePS instrument), Cytopixel Software, and Cellular Intelligence. Section `s4-30` states the authors used Claude to generate and improve analysis code and suggest text edits.
- Funding metadata note: XML `funding-group` records Damon Runyon (`DRG-2465-22`), Vagelos Scholars Program, and John Templeton Foundation (`63532`), while Acknowledgements and PubMed GrantList also record Mark Foundation for Cancer Research, `R01 GM137425` (`NIGMS`), `R01 CA238237` and `R01 CA232256` (`NCI`), and `U01 DK127405` (`NIDDK`, sharing a funder entity with `clin-pmc5876407` in the priority graph).

## Audited Claims & Verbatim Quotes

Primary kernel-verified mismatch (`chk_s4_17_vs_s4_15_spatial_grid`):
- Methods `s4-17`: "Bin side length was set to twice the median nearest-neighbor distance between detected spots, calculated separately for each gastruloid."
- Methods `s4-15`: "a grid containing square elements, each with side length equal to half of the average cell diameter"
- Methods `s4-23` (duplicate section titled "Calculating the spatial L-score"): "Throughout, we report values for bins at two times the nearest-neighbor distance (which was calculated on a per-gastruloid basis)."

Kernel-verified clean claims:
- Methods `s4-7`: "one plate from January 19, 2024, one plate from September 1, 2024, and four plates from April 4, 2025 containing 88, 86, 93, 84, 88, and 90 gastruloids, respectively." Matched to Results `s2-1`: "529 total gastruloids across 6 plates on 3 different days".
- Methods `s4-2`: "The first two seqFISH runs used 300 cell gastruloids (n=8 total) and the last used 100 cell gastruloids (n=18)." Matched to Abstract: "26 individual gastruloids."
- Methods `s4-5`: "200 of the genes were detected via a sequential barcoding scheme (see Eng et al., 2019 for details), and 20 were serially detected as in traditional smRNA-FISH ( Raj et al., 2008 )." Matched to Key resources table row 3: "220-gene seqFISH probe panel".

Additional verified discrepancies across deposited code, notebooks, tables, and captions:
- Methods `s4-16`: "The cell-by-gene expression matrix was filtered to retain only cells with at least two detected transcripts for both genes."
- Methods `s4-26`: "Cells with <6000 detected genes were removed, as were genes detected in <3 cells. Cells with >5% mitochondrial counts were also discarded."
- Methods `s4-18`: "Agglomerative hierarchical clustering was performed directly on this transformed gene-gene distance matrix using Ward's linkage criterion (scipy.cluster.hierarchy.linkage, method='ward', metric='euclidean')."
- Methods `s4-13-2`: "Type pairs with residual variance exceeding the 97.5th percentile (two-tailed α=0.05) were considered significantly variable"
- Methods `s4-28`: "Log2 fold changes were calculated as the ratio of mean normalized expression between groups."
- Results `s2-3`: "within a 16 μm radius (on average five to six neighbors per cell)" and "the sum (across types) of the frequency of self-interactions, normalized to the total interactions and then took the inverse."
- Results `s2-8`: "From the 54 possible pairs of spinal cord and PSM genes, we found that 24 (44.4%) had scL-score values <–0.9"
- Figure 6 caption: "Bars are ordered by significance (adjusted p value) from greatest (Pecam1, adjusted p=8.49e-22) to least (Top2a, adjusted p=7.65e-3)."
- Figure 1, figure supplement 4 caption: "(e) Correlation between the per-gastruloid mixing index with the proportion of the labeled cell type in that gastruloid."

## Deterministic Forensic Verification

Kernel checks anchored in `proof.json` against `pmc_pmc13623378`:
1. `chk_s4_17_vs_s4_15_spatial_grid` (`CLAIM_CONSISTENCY_MISMATCH`): `s4-17` specifies a square grid side length of twice the median nearest-neighbor distance between detected spots, whereas `s4-15` specifies half the average cell diameter. Deposited Zenodo code (`extractionScripts/calculate-L-metric-matrices-df.py` lines 42 and 85, `spatialutils.py` lines 164, 296, 309, and 350-351) executes `make_grid_in_hull` with default `c=0.5` times mean dilated-nucleus diameter and `calculate_kde` with bandwidth `2 * np.mean(nn_distances)` across cell centroids. Thus `s4-17` mismatches `s4-15` and the code on three quantities (median vs mean, spots vs cell centroids, and grid side length vs KDE bandwidth).
2. `chk_s4_7_plate_total` (`REPRODUCED_CLEAN`): `88 + 86 + 93 + 84 + 88 + 90 = 529`.
3. `chk_s4_2_gastruloid_total` (`REPRODUCED_CLEAN`): `8 + 18 = 26`. Methods `s4-6` also agrees: `(6 - 5) + (8 - 1) + 18 = 26`.
4. `chk_s4_5_probe_panel_sum` (`REPRODUCED_CLEAN`): `200 + 20 = 220`.

Additional verified findings reproduced in `repro.py`:
- scL-score filter reversal (`l_metric_calculator.py` lines 39-40): both `main@249ee0f2` and the unmerged branch `update-l-metric-calculator@1840dd49` (lines 40-41) run `mask = (gene1_counts >= self.min_counts) | (gene2_counts >= self.min_counts)` (logical OR), not AND as stated in `s4-16`.
- scRNA-seq gene cutoff reversal (`LFNG-van-den-Brink-sc-l-all-genes.py` line 139): runs `sc.pp.filter_cells(adata, max_genes=6000)` (dropping cells with >6000 genes), reversing `<6000` in `s4-26`. Line 150 filters `pct_counts_mt < 5` (dropping >=5%).
- Transformed-distance clustering linkage (`transformation-clustering.py` lines 346-347): calls `linkage(squareform(distance_matrix.values, checks=False), method="average")` (UPGMA average linkage), not `method='ward', metric='euclidean'` as stated in `s4-18`.
- Undisclosed exclusions and wrong caption axis in Figure 1e and Figure 1, figure supplement 4e (`figure-org_revisions.ipynb` Cells 92, 95, 97): Cell 92 loads `25` `areas.json` files (`2024-02-09_roi2` is absent) and Cells 95 and 97 drop `2024-09-24_roi12` as an outlier, leaving `n=24`. The panel prints `n=26 gastruloids` and its caption calls the y-axis `mixing index` rather than `Anterior to posterior area ratio`. Recomputing Pearson `r` to two-sided `p` across all 10 cell types shows every reported `p` matches `n=24` (`df=22`) rather than `n=26` (`df=24`): Cardiac mesoderm (`r=0.53`, reported `p=0.0082`, `n=26` `0.0054`, `n=24` `0.0077`), Endothelium (`r=0.64`, reported `p=0.0007`, `n=26` `0.00043`, `n=24` `0.00076`), Paraxial mesoderm (`r=0.42`, reported `p=0.039`, `n=26` `0.0327`, `n=24` `0.0410`).
- Variance threshold mismatch in Figure 2, figure supplement 1c (`figure-org_revisions.ipynb` Cells 85 and 89): the figure title reads `alpha=0.1, two-tailed` with sample 95th/5th quantile cutoffs `High (>1.41)` and `Low (<-1.92)` (`5/81` high, `5/81` low), contradicting `s4-13-2` (`97.5th percentile`, two-tailed `alpha=0.05`).
- Marker-panel mismatch across Appendix 1, table 2, Figure 3, and Figure 6d: Appendix 1, table 2 yields `10` non-NMP spinal cord genes, `10` non-NMP PSM genes (`10 x 10 = 100` pairs vs `54` in `s2-8` and Figure 3f), and `0` NMP-exclusive genes (all `13` NMP genes also appear in spinal cord or PSM) vs `10` in Figure 3b. Figure 3g includes 10 genes absent from Appendix 1, table 2 (`Cdx2`, `Evx1`, `Evx1os`, `Fgf8`, `Notum`, `Cdx4`, `Cdx1`, `Wnt3a`, `Epha5`, `Hoxc10`), and Figure 6d colors `Apoe` pink (Endothelium) despite its absence from Appendix 1, table 2.
- Figure 6d sorting and `s4-28` formula wording (`figure-endothelium_revisions.ipynb` Cells 22, 23, 25): Cell 22 sorts bars by `abs_fc` (`|log2_fold_change|`), not adjusted `p`-value. In Cell 25 output, `Nasp` (`p_adj=2.40e-02`, bar 8 of 10) is less significant than `Igfbp5` (`2.96e-06`, bar 9) and `Top2a` (`7.65e-03`, bar 10), while `Cdh5` (`4.01e-18`, bar 6) and `Notch1` (`1.35e-14`, bar 4) are more significant than `Nrp2` (`1.01e-08`, bar 2) and `Tek` (`5.89e-05`, bar 3). Cell 23 line 173 computes `np.log2(g2_mean / g1_mean)` rather than the raw ratio stated in `s4-28`.
- Neighbor radius discrepancy (`figure-org_revisions.ipynb` Cell 71): calls `calculate_metrics_per_sample(..., radius=400)`. At `0.1075 um/px` (from `s4-6`: `8 pixels = 0.86 um`), `400 px` equals `43.0 um`, yielding `43.15` to `112.37` neighbors per cell (mean `76.79`, median `80.33`) rather than `16 um` and `5-6` neighbors stated in `s2-3` and `s4-12`. Also `s2-3` writes "inverse" of normalized self-interactions instead of `1 - self/total` (`M = N_cross / N_total`).
- Clean secondary checks confirmed in `repro.py`: `24/54 = 44.44%`, `131,112/26 = 5,042.77` (`5043`), `79,607/26 = 3,061.81` (`3062`), Figure 3, figure supplement 4 symmetrized scL averages (`-0.549`, `-0.9625`, `-0.576`), and `Pecam1` Welch `t = 11.2249` (`df = 201.66`, raw `p = 4.9916e-23`, BH `m=17` `q = 8.4857e-22`, `log2FC = -3.1583` for `n_P=168`, `n_A=257`).

## Counterfactual Mechanism & Sensitivity Analysis

Applying the literal Methods `s4-16` filter (`AND`, requiring `>=2` transcripts for both genes) changes results dramatically relative to the implemented `OR` filter (`l_metric_calculator.py` lines 39-40). In `repro.py`:
- For two strictly mutually exclusive genes (`10` cells with `(5, 0)` and `10` cells with `(0, 5)`), `OR` retains `20` cells and yields `scL = -1.0000`, whereas `AND` retains `0` cells and leaves the score undefined.
- For partially overlapping exclusive genes (`8` cells `(5, 0)`, `8` cells `(0, 5)`, and `4` coexpressed cells `(5,5), (4,4), (3,3), (2,2)`), `OR` retains `20` cells and yields `scL = -0.9518`, whereas `AND` retains only the `4` coexpressed cells and flips the sign to `scL = +1.0000`.

For Figure 1e and Figure 1, figure supplement 4e, the three reported significant correlations remain below `p = 0.05` at both `n=24` and `n=26` given the same `r` values (in fact `p` decreases at `n=26`), though the effect of adding back the omitted sample `2024-02-09_roi2` and outlier `2024-09-24_roi12` cannot be computed without downloading the `5.4 GB` `data.zip` archive. For Figure 2, figure supplement 1c, tightening the cutoff from sample `alpha=0.1` (`5/81` high) to `97.5th percentile` (`alpha=0.05` two-tailed) reduces the count of high-variance pairs from `5` to approximately `2`, which may drop lower-ranked pairs among the five currently shown cells.

## Falsification Checks & Alternative Explanations

- Branch and revision check on `arjunrajlaboratory/l-metric`: inspecting `add-thresholding` (`d0804185a5`) and `update-l-metric-calculator` (`1840dd4961`, `2026-05-10`) confirmed that `update-l-metric-calculator` adds the `counts_filter=True` parameter invoked by `calculate-L-metric-matrices-df.py` (explaining why `main@249ee0f2` lacks `counts_filter`), yet keeps the exact same logical `OR` mask (`|`) on lines 40-41.
- Symmetrization check on Figure 3c vs Figure 3e: `Eogt` vs `Rfx4` shows `scL=-0.95` in Figure 3c and `scL = -0.96` in Figure 3e. Discussion `s3` reports the two directional values `-0.970` and `-0.955`, whose mean `-0.9625` explains `-0.96` (and truncation of `-0.955` likely explains `-0.95`). Not flagged as an error.
- Exposure matrix row-sum check: `s4-12` states each row sums to unity. Figure 2b and Figure 2, figure supplement 1b omit the `None` column, but Figure 2, figure supplement 1a includes `None` and sums to `~1.0`. Not flagged as an error.
- Mixing index range check: `figure-org_revisions.ipynb` Cell 75 spans `-0.504845` to `-0.226762`. `s2-3` writes `-0.50 to -0.22` (one-digit truncation at `-0.2268`). Minor and noted without flagging.
- Competing interests XML check: `<fn id='conf1'>No competing interests declared.</fn>` reflects standard eLife JATS markup alongside `<fn id='conf2'>` disclosing A.R.'s Spatial Genomics, Stellaris, Cytopixel, and Cellular Intelligence ties. Not flagged as undisclosed COI.
- Retraction and version check: OpenAlex reports `is_retracted: false`, PubMed `CommentsCorrections` lists only the `UpdateOf` link to `bioRxiv` `10.1101/2025.07.14.664617`, and `precheck` found `0` retracted references (note Crossref returned HTTP 429 during precheck).
- Related catalog links: `ml-pmc7449696` has no completed audit bundle. `clin-pmc5876407` shares `NIDDK NIH HHS` (`U01 DK127405`), which is acknowledged in the paper and indexed by PubMed.

## Limitations & Scope of Verdict

- Because `raw.githubusercontent.com` closed connections without response in this local Windows environment, `source_snapshot.json` anchors only the NCBI PMC JATS XML (`pmc_pmc13623378`) so live-fetch verification runs cleanly. GitHub files were retrieved via `api.github.com` base64 contents and Zenodo scripts via `zenodo.org` (`extractionScripts.zip` full download, `plotScripts.zip` targeted HTTP Range extraction).
- Raw `data.zip` (`5.4 GB`) and `extractedData.zip` (`12.4 GB`) on Zenodo and raw seqFISH images on BioImage Archive (`S-BIAD3844`) were not downloaded, so this audit does not re-run cell segmentation, spot decoding, `cNMF`, `COTAN`, or the `19,075`-gene scRNA-seq matrix.
- The `headline_finding_impact` is `does_not_affect_headline`: the `OR` mask, `max_genes=6000` doublet filter, `log2FC`, and `0.5 * avg_diameter` grid in the authors' actual code are consistent with the stated goals of the pipeline, and the main gastruloid atlas conclusions are not overturned. The confirmed findings are documentation, reporting, marker-table, caption, sample-size (`n=24` vs `26`), and variance-threshold (`alpha=0.1` vs `0.05`) inconsistencies. Notice that `s4-30` discloses the authors used Claude for code and text preparation.
- Minor editorial typos noted without inflating verdict scope: Figure 3e caption refers to `(b)` instead of `(c)`, Figure 3h caption refers to `(e)` instead of `(g)`, Figure 4, figure supplement 4c repeats `clusters clusters`, and Figure 6, figure supplement 2 caption labels panel `a` as `(b)`.
