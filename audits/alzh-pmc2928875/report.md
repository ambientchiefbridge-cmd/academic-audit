# Audit Report: A novel pathway regulates memory and plasticity via SIRT1 and miR-134

- Work ID: `alzh-pmc2928875`
- Track: `alzheimers-neuro`
- DOI: `10.1038/nature09271`
- PMCID: `PMC2928875`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc2928875` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2928875&retmode=xml` (SHA-256: `87fbff6fe5328dee5af66f991b1df45469b9f7d568e2630c47b61c0038cd6366`)
- `pmc_fig1` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC2928875.1/nihms216473f1.jpg` (SHA-256: `e00a84c79ae86596e32057694b7b7c50ddab64e33ea6e12bb6985ac2b6a3b703`)
- `pmc_fig2` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC2928875.1/nihms216473f2.jpg` (SHA-256: `e87531d49f85001b8c9511e8fd9a1d9dedabd028b2f5054135e31d0fd2037438`)
- `pmc_fig4` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC2928875.1/nihms216473f4.jpg` (SHA-256: `93ed7913201f59880737fa7be6088df126dda759b0519425ac4bcb4ea94d2ff1`)
- `oa_10_1038_nature04367` (`openalex_canonical_json`): Canonical OpenAlex snapshot for Reference 21 (SHA-256: `01d78202cc0d655412e926ba110dc2cd7857489cca0711c926f6a72e7994fec2`)
- `oa_10_1101_gad_1839209` (`openalex_canonical_json`): Canonical OpenAlex snapshot for Reference 7 (SHA-256: `b4ded11b6d3f0eb4927e3822266f924ceb33225d84ef2d17e11923d0d3fc1404`)

Gao et al. (2010), published online July 11, 2010 in *Nature* (PMC2928875; print August 26, 2010), is a preclinical experimental study examining how brain-specific deletion of SIRT1 catalytic activity (`SIRT1Δ`, `SIRT1Δex4/Nestin-Cre` mice) impairs contextual fear conditioning, novel object recognition, Morris water maze learning, CA1 long-term potentiation (LTP), synaptophysin expression, and dendritic spine density via upregulation of miR-134 and post-transcriptional repression of CREB and BDNF. The JATS full-text XML contains 0 `<table-wrap>` tables, 4 composite main figures (Figures 1–4), 24 cited references (all with PMIDs and DOIs), and a supplemental Word document (`NIHMS216473-supplement-1.doc`) containing Figures S1–S8. No ClinicalTrials.gov (`NCT`) identifiers or external raw-data repository URLs appear in the manuscript, and JATS front matter records only the electronic and print publication dates without submission or acceptance timestamps.

## Audited Claims & Verbatim Quotes

All claims and anchors were verified directly against `pmc_pmc2928875` via `tools/desk.py quote`:

> "microscope (Zeiss). All behavioral testing was performed as described previously 5 and elsewhere. The data were analyzed by unpaired Student’s t -test. Two-way ANOVA was used to compare differences between groups at several"

> "10.1111/j.1749-6632.2003.tb07077.x Figure 1 SIRT1 loss-of-function impairs memory and synaptic plasticity ( a ) Freezing time of SIRT1Δ mice and littermate controls (Cont) 24 hr after contextual fear conditioning training. ("

> "(ChIP) with an anti-CREB antibody was followed by qPCR for BDNF promoters 1, 2, and 4. ( c ) CREB in the SIRT1Δ and control mouse hippocampus. Left: Western blot. Right: mRNA levels. ( d ) qPCR of selected"

> "SIRT1Δ and control mice after hippocampal injections of LNA-miR-134 or LNA-scr-miR. ( e ). Western blot for CREB and BDNF in brain lysate after in vivo miR-134 knockdown. Control scrambled miR lentivirus: Lv-Scr-miR."

> "Co-transfection of miR-134 with CRE-Luc resulted in a significant decrease in CREB activity in cultured CAD cells, a neural cell line ( Fig. 2e ). As a negative control, we created a miR-134 mutant containing mutations in the"

> "neurodegeneration Curr Opin Neurobiol 18 292 296 2008 18662781 10.1016/j.conb.2008.07.001 21 Schratt GM A brain-specific microRNA regulates dendritic spine development Nature 439 283 289 2006 16421561 10.1038/nature04367"

> "10.1016/j.neuron.2009.03.026 PMC2779727 7 Cohen DE Supinski AM Bonkowski MS Donmez G Guarente LP Neuronal SIRT1 regulates endocrine and behavioral responses to calorie restriction Genes Dev 23 2812 2817 2009 20008932 10.1101/gad.1839209"

## Deterministic Forensic Verification

Nine deterministic kernel checks in `proof.json` evaluate every precheck lead and applicable forensic surface, and all nine return `REPRODUCED_CLEAN`:

1. `chk_1_subpanel_fig4_bars` (`subpanel_duplication`, `channel_mode="texture"`): Evaluates Figure 4e CREB O.D. (`box_a=[184, 482, 352, 673]`) vs. Figure 4e BDNF O.D. (`box_b=[352, 481, 518, 671]`) in `pmc_fig4`. Whereas automated `plot_curve` precheck flagged SSIM `0.7260` and high-pass NCC `0.7383` (shifted control `0.1626`, 84 RANSAC inliers), texture-channel verification yields SSIM `0.7083` and high-pass NCC `0.4854` (margin `0.4390`), below the `0.58` threshold.
2. `chk_2_subpanel_fig2_bars` (`subpanel_duplication`, `channel_mode="texture"`): Evaluates Figure 2a left BDNF qPCR (`box_a=[16, 86, 198, 216]`) vs. Figure 2c left CREB Western blot O.D. (`box_b=[23, 330, 192, 458]`) in `pmc_fig2`. Texture-channel alignment yields SSIM `0.7578` and high-pass NCC `0.4961` (margin `0.4602`), below the duplication threshold.
3. `chk_3_subpanel_fig1_bars` (`subpanel_duplication`, `channel_mode="texture"`): Evaluates Figure 1c Discrimination Index (`box_a=[352, 42, 495, 192]`) vs. Figure 1a Percentage Freezing (`box_b=[8, 55, 154, 192]`) in `pmc_fig1`. Texture-channel alignment yields SSIM `0.6799` and high-pass NCC `0.4070` (margin `0.3850`), below threshold.
4. `chk_4_blot_splice_fig4e_gapdh` (`blot_splice_and_scale_bar`, `mode="vertical_splice_discontinuity"`): Evaluates the 3-lane GAPDH loading-control strip in Figure 4e (`box=[53, 600, 172, 626]`) and finds no interior vertical discontinuity meeting `z >= 5.5` and row agreement `>= 0.65`. An auxiliary scan across all 19 main-figure blot and gel strips likewise found zero splice flags.
5. `chk_5_blot_reuse_fig2_gapdh` (`blot_splice_and_scale_bar`, `mode="loading_control_strip_reuse"`): Compares Figure 2a Western blot GAPDH (`[272, 66, 336, 92]`) and Figure 2c Western blot GAPDH (`[95, 326, 175, 353]`) across all dihedral and contrast-inverted alignments, finding no reuse. An auxiliary pairwise scan across all 19 blot/gel crops likewise yielded zero matches.
6. `chk_6_citation_ref21_schratt` and `chk_7_citation_ref7_cohen` (`citation_forensics`): Verify References 21 (`10.1038/nature04367`) and 7 (`10.1101/gad.1839209`) against canonical OpenAlex metadata; both resolve to their exact cited titles and author lists with non-retracted status. All 24/24 bibliography PMIDs also resolved in Europe PMC with zero retractions.
7. `chk_8_llm_residue` (`llm_and_reference_forensics`): Full-text screening of `pmc_pmc2928875` records 0 conversational LLM prompt or refusal patterns.
8. `chk_9_cell_line_cad` (`bio_reagent_forensics`): Verifies that the CAD neural cell line reported in Figure 2e and Figure 3 assays does not appear on the canonical ICLAC/Cellosaurus misidentified cell line list.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Automated precheck (`s3_figure_scan`) monitors the interior `plot_curve` channel to catch cloned electrophysiological traces or duplicated chart curves. However, when two bar graphs generated with the same plotting software share identical axis ticks, bar widths, bracket lines, significance markers, and angled condition labels, `plot_curve` high-pass NCC can exceed `0.62` (`0.7383` in Figure 4e, `0.8199` in Figure 2a/2c, and `0.7635` in Figure 1a/1c) even when the underlying data bars differ. Under the texture-channel counterfactual (`channel_mode="texture"`), all three pairs fall well below the `0.58` high-pass NCC and `0.82` SSIM thresholds (`0.4854`, `0.4961`, and `0.4070`). To constitute a genuine subpanel duplication match, two subpanels would need either high texture-channel structural similarity (`SSIM >= 0.82` or `HP-NCC >= 0.58` with `margin >= 0.35`) across distinct experimental conditions or identical bar heights/error bars on the same measured endpoint.

## Falsification Checks & Alternative Explanations

Visual inspection of cropped subpanels from Figures 1, 2, and 4 independently rules out duplicated data across all three automated leads:
- In Figure 4e, the left bar chart measures CREB O.D. (`~0.91`, `~0.50`, `~0.79`) with grey, cyan, and orange bars, whereas the right bar chart measures BDNF O.D. (`~0.88`, `~0.59`, `~0.81`) with grey, dark blue, and magenta bars.
- In Figure 2a (left) vs. Figure 2c (left), the first panel plots relative BDNF mRNA qPCR on a `0.0–1.5` axis (`1.0` vs. `~0.61`), whereas the second plots CREB Western blot O.D. on a `0.0–1.2` axis (`~0.85` vs. `~0.44`).
- In Figure 1c vs. Figure 1a, the first panel plots Novel Object Discrimination Index (`0–60%`, `*`, `~59%` vs. `~26.5%`), whereas the second plots Contextual Fear Conditioning Percentage Freezing (`0–40%`, `**`, `~35.5%` vs. `~11%`).

For the 19 blot and gel strips across Figures 1–4, zero vertical splices or strip reuses were detected. For citations, all 24 references resolved in Europe PMC without retraction flags, and key methodological citations (Ref. 7 and Ref. 21) matched canonical OpenAlex metadata.

## Limitations & Scope of Verdict

This audit examined the canonical JATS XML (`pmc_pmc2928875`), all four main figure images (`nihms216473f1.jpg`–`f4.jpg`), the embedded legends and microarray heatmap of `NIHMS216473-supplement-1.doc`, canonical OpenAlex snapshots for References 7 and 21, and Europe PMC metadata for all 24 references. Because the 2010 *Nature* letter reports statistical tests solely via asterisk thresholds (`*p < 0.05`, `**p < 0.01`, `***p < 0.001`) and includes zero JATS `<table-wrap>` tables, no analytical NHST `t`/`F` recomputations, GRIM/GRIMMER summary checks, or tabular conservation checks could be performed. Raw behavioral, electrophysiology, qPCR, and microarray source files are not publicly deposited, so raw-data re-execution and trial-registry alignment remain outside the auditable scope.
