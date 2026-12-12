# Audit Report: Activation of BNIP3-mediated mitophagy protects against renal ischemia-reperfusion injury.

- Work ID: `appl-pmc6742651`
- Track: `applied-econ` (catalog misclassification of Cell Death & Disease preclinical renal study)
- Verdict: `FINDING_CONFIRMED` (`PLOT_GEOMETRY_STAT_MISMATCH`)
- DOI: `10.1038/s41419-019-1899-0`
- PMCID: `PMC6742651`
- PMID: `31515472`
- Journal: `Cell death & disease` (ISSN `2041-4889`)
- Contributor Model: `antigravity-hourly`

## Target Work & Canonical Source Anchors

This audit examines Tang, Han, Liu, Liu, Yin, Cai, He, Liu, Chen, Zhang, Yin, and Dong (2019), published in Cell Death & Disease on 2019-09-12 (`received_date`: `2019-06-10`, `revised_date`: `2019-08-06`, `accepted_date`: `2019-08-20`, turnaround `71` days, OpenAlex `W2972636836`, `is_retracted: false`, Crossref `update-to: null`). JATS `<contrib-group>` lists 12 `contrib-type="author"` contributors led by Chengyuan Tang (equal contribution with Hailong Han) and Zheng Dong at Central South University and Indiana University School of Medicine, with zero `contrib-type="editor"` elements (`work_meta.editors: []`), while `<fn-group>` names handling editor `G. M. Fimia`. Priority profiling (`priority_score: 25.29`, `189` catalog citations, `224` live OpenAlex citations) reports zero prior confirmed links (`confirmed_links: []`, `clean_links: []`) alongside `same_author: 2`, `same_team: 1`, and `same_institution: 9` catalog relations (`prec-pmc7606859`, `prec-pmc5842313`, `clin-pmc11186781`, `clin-pmc13560993`, `ml-pmc11947231`, `ml-pmc8563931`, `nutr-pmc10775900`, `prec-pmc12715930`).

Verification anchors directly to four SHA-256-pinned canonical objects in `source_snapshot.json`:

1. `pmc_pmc6742651` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6742651&retmode=xml`, SHA-256 `ec4f58f1826520951337e38de104bd232b5067d07d93773cb64bc75b06616139` (`89,708` bytes, retrieved `2026-12-12T20:59:43Z` / `2026-12-12 14:59:43 CST`).
2. `pmc_s3_fig1` (`public_url_blob`): `41419_2019_1899_Fig1_HTML.jpg` (`790x772` px), SHA-256 `569ecb5ebbe4859f2129e646d1dba9cfc57f24656e31f5a48d49ea32ce0d7545`.
3. `pmc_s3_fig3` (`public_url_blob`): `41419_2019_1899_Fig3_HTML.jpg` (`701x998` px), SHA-256 `40a4020a2c317f98b13f14fde42864d5243069273a656795e5b5277e3f116bf9`.
4. `pmc_s3_fig4` (`public_url_blob`): `41419_2019_1899_Fig4_HTML.jpg` (`798x1248` px), SHA-256 `1a09df94b464b45edf8381038297308698a2aee0f9bf6b5670a32b7a8be5a135`.

Note: no tabular datasets (`tables=0`, `supplements=[]`, `data_deposit_urls=[]`) or clinical trial registrations (`ncts=0`) accompany the article.

## Audited Claims & Verbatim Quotes

Six checks in `proof.json` anchor verbatim to JATS XML XPaths in `PMC6742651_fullText.xml`:

1. Figure 4b TUNEL sample count (`/pmc-articleset/article/body/sec[2]/sec[3]/p[2]/fig`): `"Quantification of TUNEL-positive cells in kidney tissues, n = 3."` Cross-referenced with Materials and Methods (`/pmc-articleset/article/body/sec[4]/sec[7]/p`): `"in each tissue section from three different kidneys per group was counted"`.
2. Figure 4d active caspase-3 sample count (`/pmc-articleset/article/body/sec[2]/sec[3]/p[2]/fig`): `"Quantification of activated caspase-3-positive cells in kidney tissues, n = 3."` Both panels state `"Each symbol (circle and diamond) represents an individual mouse. Error bars: SEM."`
3. Figure 3h KIM1 densitometry sample count (`/pmc-articleset/article/body/sec[2]/sec[3]/p[1]/fig`): `"Densitometry of KIM1 signals ( n = 4)."` (with `"Each symbol (circle and diamond) represents an individual mouse. Error bars: SEM."`).
4. Figure 1b in vitro BNIP3 immunoblot control (`/pmc-articleset/article/body/sec[2]/sec[1]/p/fig`): `"Densitometry of BNIP3 signals in BUMPT cells with or without OGD-R treatment ( n = 3)."`
5. Mouse `Bnip3` qRT-PCR primer verification (`/pmc-articleset/article/body/sec[4]/sec[10]/p`): `"GCTCCCAGACACCACAAGAT"` (paired with reverse `"TGAGAGTAGCTGTGCGCTTC"`).
6. Competing interests disclosure (`/pmc-articleset/article/back/notes`): `"The authors declare that they have no conflict of interest."`

## Deterministic Forensic Verification

Running `plot_digitizer.verify_plot_geometry` on axis-calibrated PMC Open Data S3 raster figures confirms `PLOT_GEOMETRY_STAT_MISMATCH` (`FINDING_CONFIRMED`) across three independent animal quantification panels, alongside three clean control checks:

1. Figure 4b (TUNEL-positive renal tubular cells, `n = 3` stated in caption and Methods): Calibrating Panel B y-axis ticks (`y = 1222.5` px at `0` to `y = 1012.5` px at `100`, `2.10` px per unit) isolates 4 separated individual mouse data points in all four experimental groups rather than 3 (`plotted_dot_count = 4` vs `stated_n = 3`): WT-sham `[0.95, 2.86, 2.86, 5.24]` (mean `2.98`, bar top `3.10`), KO-sham `[0.99, 1.96, 4.20, 5.54]` (mean `3.17`, bar top `3.22`), WT-IR `[20.04, 21.00, 24.97, 30.00]` (mean `24.00`, bar top `23.81`, SD `4.53`, plotted error bar `4.76`), and KO-IR `[67.99, 74.92, 80.03, 89.76]` (mean `78.18`, bar top `77.86`, SD `9.16`, plotted error bar `9.76`).
2. Figure 4d (activated caspase-3-positive cells, `n = 3` stated): Calibrating Panel D y-axis ticks (`y = 1222.5` px at `0` to `y = 1012.5` px at `80`, `2.625` px per unit) again isolates 4 separated individual mouse symbols in every group against `stated_n = 3`: WT-sham `[0.95, 2.91, 4.76, 5.50]` (mean `3.53`, bar top `3.50`), KO-sham `[1.95, 4.02, 4.05, 6.29]` (mean `4.08`, bar top `4.00`), WT-IR `[16.95, 22.10, 24.95, 27.24]` (mean `22.81`, bar top `22.67`, SD `4.44`, plotted error bar `4.38`), and KO-IR `[54.97, 68.09, 69.94, 74.86]` (mean `66.97`, bar top `66.48`, SD `8.49`, plotted error bar `8.95`).
3. Figure 3h (KIM1 immunoblotting densitometry, `n = 4` stated): Calibrating Panel H y-axis ticks (`y = 978.0` px at `0` to `y = 800.5` px at `10`, `17.75` px per unit) isolates only 3 symbols in every group against `stated_n = 4`: WT-sham `[0.974, 0.976, 1.000]` (bar top `1.00`), KO-sham `[0.868, 0.993, 1.205]` (bar top `1.02`), WT-IR `[2.479, 3.201, 3.994]` (mean `3.225`, bar top `3.21`, SD `0.758`, plotted error bar `0.76`), and KO-IR `[6.992, 8.491, 9.066]` (mean `8.183`, bar top `8.20`, SD `1.071`, plotted error bar `1.07`). Notice the corresponding Figure 3g immunoblot displays only 2 mice per arm (`8` lanes total).
4. Clean controls (`REPRODUCED_CLEAN`): Figure 1b (`Ctrl` `[0.960, 1.026, 1.105]` vs `OGD-R` `[1.826, 2.003, 2.400]`, `t(4) = 5.95`, `p = 0.0040 < 0.01`, `3` dots per group); Ensembl `Mus musculus` primer and shRNA alignment (`Bnip3` `222` bp on `ENSMUST00000106112`, `Tnf` `89` bp on `ENSMUST00000025263`, `Il1b` `117` bp on `ENSMUST00000028881`, `Gapdh` `95` bp on `ENSMUST00000117757`, and both 19-nt `Bnip3` shRNA target sequences at nucleotides 210 and 337); multi-panel micrograph/blot clone scan (`scan_pmc_figure_set` across all 7 figures, zero clone matches); and XML competing-interest and public funding verification (`verify_undisclosed_coi`).

## Counterfactual Mechanism & Sensitivity Analysis

To test sensitivity of the experimental conclusions and dot-count contradictions:

1. Sample-count invariance under alternative dot interpretations: In Figures 4b and 4d, `plotted_dot_count = 4 > stated_n = 3`, so no overlapping-marker hypothesis can explain the extra animal symbol in all four arms. In Figure 3h, `plotted_dot_count = 3 < stated_n = 4`; testing whether a fourth mouse could be obscured at the same y-value fails because the bar heights (`3.21`, `8.20`) and error-bar extents (`0.76`, `1.07`) equal the arithmetic mean (`3.225`, `8.183`) and sample SD (`0.758`, `1.071`) of the three visible points alone.
2. SD-versus-SEM error-bar spread and `p < 0.01` sensitivity: Although `Par35` and every figure caption specify `Error bars: SEM`, every checked IR error bar in Figures 3c, 3h, 4b, and 4d matches sample SD (`1.13`, `0.76`/`1.07`, `4.76`/`9.76`, `4.38`/`8.95`) rather than SEM (`SD / sqrt(n)`). In addition, digitized two-sample Student t-tests for two panels marked with two asterisks (`p < 0.01`) yield `p = 0.0125` (`Welch p = 0.0407`) in Figure 3c (`WT-sham` `[0.782, 0.876, 1.247]` vs `WT-IR` `[3.102, 3.397, 5.203]`) and `p = 0.0196` (`Welch p = 0.0247`) in Figure 1e (`Scr-shRNA` `[11.02, 15.49, 17.36]` vs `Bnip3-shRNA` `[22.51, 27.22, 32.15]`), whereas WT-IR vs KO-IR comparisons in Figures 3h (`p = 0.0028`), 4b (`p < 0.0001`), and 4d (`p < 0.0001`) remain below `0.01`.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested against the canonical XML and image files:

1. Technical-field vs animal-level symbol hypothesis: Rejected by explicit verbatim captions defining each symbol (`circle and diamond`) as an individual mouse (`Fig3`, `Fig4`) and by Methods `Par29` stating `"three different kidneys per group"` for TUNEL quantification (`Fig4b`).
2. Hidden overlapping replicate in Figure 3h: Ruled out quantitatively because adding any fourth point unequal to the 3-dot mean shifts either the bar mean or SD away from the plotted bar top (`3.21`, `8.20`) and error bar (`0.76`, `1.07`).
3. Cross-figure sample-size reporting consistency audit: Figure 6c states `n = 4` (`Fig. 6d` plots 4 dots per arm) while Methods `Par30` states `"three different kidneys per group"`; Figure 5c (`Quantitation of neutrophil-positive cells`) omits any `n` label in caption (`Fig5`, 4 dots plotted); and Figure 1 caption repeats label `d` in place of `g`. JATS `<funding-group>` also contains copyediting typos (`81879474` vs Acknowledgements `81870474`, and `Hainan Province 2019JJ40415` vs Acknowledgements `Hunan Province 2019JJ40415`), unrelated to commercial COI.
4. Reagent sequence and image manipulation falsification checks: All qRT-PCR primer sets and shRNAs match `Mus musculus` Ensembl transcripts cleanly (`222` bp, `89` bp, `117` bp, `95` bp), and automated multi-scale perceptual-hash/SSIM screening detected no micrograph or blot duplication across Figures 1 through 7.

## Limitations & Scope of Verdict

Because no raw spreadsheets, GraphPad Prism project files, or uncropped blots were deposited, pixel calibration relies on the published PMC Open Data S3 JPEG rasters (`Fig1` `790x772`, `Fig3` `701x998`, `Fig4` `798x1248`) at native resolution. Sub-pixel quantization error is under `0.5` px (`< 0.25` units in Fig. 4b, `< 0.20` units in Fig. 4d, `< 0.03` units in Fig. 3h) and cannot alter integer dot counts (`4` vs `n = 3`; `3` vs `n = 4`). Note that Cell Death & Disease molecular labeling details (such as `Cyclophilin B` `55kDa-` label in `Fig7a` vs `20kDa-` in `Fig3b`/`Fig3g` and `TOMMM20` / `TUNNLE` figure typography) were observed during figure inspection without inferring author intent.

## License & AI-Assistance Disclosure

Audit artifacts (`report.md`, `proof.json`, `source_snapshot.json`, and `diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Forensic verification scripts under `tools/` remain licensed under `Apache-2.0`. Automated inspection, pixel calibration, Ensembl alignment, and report drafting were assisted by `antigravity-hourly`, with every quote anchor and deterministic verification check executed directly against canonical JATS XML and PMC S3 figure rasters.
