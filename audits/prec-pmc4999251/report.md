# Audit Report: prec-pmc4999251

## Target Work & Canonical Source Anchors

This audit examines "Pitx2 promotes heart repair by activating the antioxidant response after cardiac injury." by Ge Tao, Peter C. Kahr, Yuka Morikawa, Min Zhang, Mahdis Rahmani, Todd R. Heallen, Lele Li, Zhao Sun, Eric N. Olson, Brad A. Amendt, and James F. Martin, published in Nature on May 25, 2016 (DOI: 10.1038/nature17959, PMCID: PMC4999251). All primary claims, figure legends, and full-text paragraphs were verified against the canonical NCBI Entrez JATS XML (`pmc_pmc4999251`), the supplementary PDF file (`supp_pdf_s3`: `NIHMS773746-supplement-suppl_files.pdf`, 13 pages), and the original figure JPEGs deposited in the PMC Open Data S3 archive (`fig_ext1_s3`, `fig_ext2_s3`, `fig1_s3`, and `fig4_s3`, alongside all remaining S3 figures f3 through f13 inspected locally). Prior public scrutiny exists for this record: Sholto David posted a comment on PubPeer on 2025-09-12 identifying image reuse in Extended Data Fig. 1a, and authors Ge Tao (2025-11-24) and James F. Martin (2025-11-25) acknowledged the Illustrator assembly mistake and stated that a corrigendum was planned; Crossref, PMC JATS metadata, and PubPeer update feeds show no published correction notice as of December 17, 2026.

![Verification summary diagram for prec-pmc4999251](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Extended Data Fig. 1a (`nihms773746f1.jpg`) illustrates myocardial scarring 21 days after postnatal day 2 left anterior descending artery occlusion (LAD-O) across three genotypes (`Pitx2f/f` control, `MCKcre;Pitx2f/f`, and `Mhccre-Ert;Pitx2f/f`), with two rows labeled 1 and 2 corresponding to distinct anatomical transverse levels marked on the left schematic diagram. The canonical JATS figure caption states:

> "Pitx2 is required in neonatal myocardial regeneration after LAD-O. (a) Serial trichrome images of control ( Pitx2 f/f ), MCK cre ; Pitx2 f/f , and Mhc cre-Ert ; Pitx2 f/f 21 days after LAD-O at P2." (`//fig[@id='F1']/caption`)

Supplement page 4 adds:

> "Three representative hearts of each genotype were shown." (`supp_pdf_s3`, page 4)

In the genomic integration section (`BODY p[14]`), the Results text reports the share of direct Pitx2 target genes containing promoter peaks enriched for H3K4me3 alongside the raw fraction from the Fig. 4a Sankey overlay:

> "Pitx2 regulated 21.5% of its direct target genes through promoter binding revealed by enrichment of H3K4me3 chromatin marks for active promoters in Pitx2 peaks ( Fig. 4c ; 119/505 direct targets)." (`//body/p[14]`)

In the immediately following paragraph (`BODY p[15]`), the text reports the Yap-bound subset of those 119 promoter targets:

> "To determine whether Pitx2 and Yap regulate common target genes, we performed Yap ChIP-Seq on ventricles 5 days after P2 LAD-O and found Yap binding sites enriched in nearly half of Pitx2-targeted gene promoters (54/119; Fig. 4a, c )." (`//body/p[15]`)

Across primary immunoblot panels, Fig. 1e (`nihms773746f11.jpg`) reports Flag and alpha-tubulin immunoblotting in 5 DPR `Pitx2flag` ventricles, and Extended Data Fig. 2c (`nihms773746f2.jpg`) reports Pitx2 and alpha-tubulin immunoblotting (`n=3` mice per group) after tamoxifen induction. Additionally, Supplement Methods page 3 (`Statistics`) specifies Wilcoxon signed-rank tests (`n=3` in Fig. 4d vs hypothetical value 0; `n=4` in Fig. 1h, i left vs hypothetical value 1) and Mann-Whitney U tests (`n=3` vs 3 in Extended Data Fig. 2d western quantification and Fig. 4d ChIP-re-ChIP), all labeled `*p < 0.05`.

## Deterministic Forensic Verification

Deterministic verification confirmed two findings (`SUBPANEL_DUPLICATION_MATCH` and `CONTINGENCY_MARGIN_IMPOSSIBILITY`) and four clean sibling checks (`REPRODUCED_CLEAN`), yielding overall verdict `FINDING_CONFIRMED`.

For `extfig1a-histology-duplication` (`subpanel_duplication`), comparing the left-column heart in row 1 (`box_a = [190, 563, 326, 673]`) and row 2 (`box_b = [196, 680, 311, 784]`) under `Mhccre-Ert;Pitx2f/f` inside `fig_ext1_s3` yielded `SSIM = 0.851204`, raw `NCC = 0.97703`, high-pass `NCC = 0.8796` (shifted negative-control `NCC = 0.0206`, margin `+0.859`), `69` RootSIFT RANSAC inliers under `affine_orig`, and an estimated linear scale ratio of `1.18`. Both crops preserve the exact trabecular architecture, ventricular lumen shape, dark folded-edge crescent on the right free wall, and apical blue fibrosis patch, confirming that both rows show rescaled views of the same tissue section rather than two independent anatomical planes of that heart.

For `promoter-target-share-pct-mismatch` (`contingency`), partitioning the 505 direct Pitx2 ChIP-Seq targets into 119 promoter-bound genes (`Fig. 4a`: `"Pitx2 on promoter n = 119"`) and `505 - 119 = 386` non-promoter targets gives an exact proportion of `119 / 505 = 23.5644%` (`23.6%` at one decimal place), not the printed `21.5%`. The gap of `-2.06` percentage points exceeds standard one-decimal rounding (`0.05` pp) as well as the 1.5 pp tolerance threshold (`0.215 * 505 = 108.58`, ~10.4 genes below 119).

All four clean control checks passed without anomalies: `extfig1a-middle-heart-serial-control` verified distinct transverse morphology between rows 1 and 2 of the middle `Mhccre-Ert;Pitx2f/f` heart (`SSIM = 0.4092`, `hp_ncc = -0.0181`, 5 inliers); `fig1e-flag-blot-splice-control` detected no undocumented splice seams across the Flag immunoblot (`bg_shift = 1.545`, `row_agreement = 0.5273`); `extfig2c-fig1e-atubulin-reuse-control` confirmed distinct alpha-tubulin strips across Fig. 1e and Extended Data Fig. 2c (`hp_ncc = 0.0998`, `SSIM = 0.5685`); and `yap-promoter-share-54-119-clean` confirmed exact integer partitioning (`54 + 65 = 119`, `45.38%`, matching `"nearly half"`). All 30 serial cross-sections in Main Fig. 2i (`nihms773746f12.jpg`) were also scanned (`anomaly_detected = false`).

Standalone exact nonparametric combinatorics on the Supplement Methods tests show that at `n=3` vs 3, the minimum two-sided exact Mann-Whitney U p-value (`U = 0`) is `2 / C(6,3) = 0.1000`, and for Wilcoxon signed-rank, the minimum exact two-sided p-value (`|W| = n(n+1)/2`) is `2 / 2^3 = 0.2500` at `n=3` (Fig. 4d) and `2 / 2^4 = 0.1250` at `n=4` (Fig. 1h, i). None of those exact small-sample nonparametric distributions can reach `*p < 0.05`. Because `verify_nhst` currently handles only parametric `t`, `F`, `chi2`, `z`, and `r` tests, this statistical finding is documented in `examination_inventory` (`untested`) rather than forced into an unsupported kernel schema.

## Counterfactual Mechanism & Sensitivity Analysis

Under `does_not_affect_headline` (`tier1_headline_structural`), neither formally confirmed discrepancy reverses the core biological findings stated in the Abstract. In Extended Data Fig. 1a (`P2 LAD-O`), 8 of 9 paired cross-sections across `Control`, `MCKcre;Pitx2f/f`, and `Mhccre-Ert;Pitx2f/f` display distinct serial planes, and the primary P1 apex resection deficit (`Fig. 2a-h`) plus 8-week adult `Pitx2OE` functional recovery (`Fig. 2i-l`) rely on independent cohorts with intact histology and echocardiography. If the duplicated upper-left panel of `Mhccre-Ert;Pitx2f/f` were replaced by the intended mid-ventricular slide (as first author Ge Tao described on PubPeer), the representative image layout changes without altering scar quantification (`panel b`, `n=8, 7, 4`) or ejection fraction (`panels c, d`). Likewise, correcting `21.5%` to `23.6%` (`119/505`) increases rather than weakens the fraction of Pitx2 direct targets regulated via promoter binding. Conversely, the `n=3` and `n=4` Wilcoxon and Mann-Whitney `*p < 0.05` labels in Fig. 1h, i, Fig. 4d, and Extended Data Fig. 2d would depend on adopting parametric tests if raw replicate values were released.

## Falsification Checks & Alternative Explanations

Before confirming `SUBPANEL_DUPLICATION_MATCH` in Extended Data Fig. 1a, anatomical continuity between adjacent serial cryosections was evaluated as an alternative explanation. Adjacent sections 7 um apart still differ in local fiber orientation, papillary geometry, lumen shape, and preparation tears; by contrast, the two images share identical free-wall tear boundaries and collagen deposition patterns across a global 1.18x scale transform (`hp_ncc = 0.8796`), while genuine adjacent sections in the middle column of the same genotype scored `SSIM = 0.4092` and `hp_ncc = -0.0181`. Authors also confirmed on PubPeer (2025-11-24 and 2025-11-25) that the same slide image was dragged twice during figure layout.

For `promoter-target-share-pct-mismatch`, alternative denominators among the Fig. 4a Sankey counts were tested: `119 / 1002 = 11.88%`, `54 / 119 = 45.38%`, and `119 / 505 = 23.56%`; none rounds to `21.5%`, and `0.215 * 505 = 108.58` cannot match integer `119` under standard rounding (`decimals=1`). All other primary immunoblots (`f2c`, `f5c`, `f6a`, `f6d`, `f6e`, `f11e`, `f13j`), genotype primers (`Pitx2`, `Nfe2l2`, `Sod2`, `Mt1` verified against Ensembl sequences), and GEO accession `GSE70413` sample records (`n=2` per sequencing condition) were free of contradictions.

## Limitations & Scope of Verdict

This audit covered the published JATS XML (`pmc_pmc4999251`), the 13-page supplementary PDF (`supp_pdf_s3`), all 14 S3 figure JPEGs, and public GEO `GSE70413` metadata. Underlying numerical spreadsheets for bar graphs, raw echocardiographic traces, uncropped Western blot membranes beyond published crops, and raw histological slide archives were not deposited in PMC or GEO, preventing full numerical re-execution of bar-chart means and small-n (`n=3` to `n=4`) parametric versus nonparametric p-values. Crossref reference checks across all 24 cited references showed two prior errata (Refs. 14 and 22) and zero retractions. This report documents deterministic mathematical and image-matching evidence only and makes no claim regarding author intent.

## Verification Provenance & Licensing

Bundle artifacts, verification checks, and report text were generated under model identifier `antigravity-hourly` using the open-source verification framework licensed under `Apache-2.0`, with newly authored audit JSON and Markdown deliverables dedicated under `CC0-1.0`.
