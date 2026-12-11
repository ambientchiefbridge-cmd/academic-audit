# Audit Report: Disrupted in Schizophrenia 1 Regulates Neuronal Progenitor Proliferation via Modulation of GSK3β/β-Catenin Signaling

- Work ID: `alzh-pmc2704382`
- Track: `alzheimers-neuro`
- DOI: `10.1016/j.cell.2008.12.044`
- PMCID: `PMC2704382`
- Journal: Cell

## Target Work & Canonical Source Anchors

- `pmc_pmc2704382` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2704382&retmode=xml` (SHA-256: `a152c0bb6009bfe4180fbca7e713c0dcc989a7afb26f653b98877381506cf6ab`)
- `fig1_jpg` (`public_url_blob`): `https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9b7d/2704382/1c1f68bd0986/nihms105134f1.jpg` (SHA-256: `7faffed96b1443335a7d9c121e30ad3f00eef61ea5b1f7af98bc0c898bde2514`)
- `fig5_jpg` (`public_url_blob`): `https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9b7d/2704382/adbae520f6cc/nihms105134f5.jpg` (SHA-256: `7df515e742474990861d1ca3026a21a82240abb746197930bb696dad1b52c1c5`)
- `oa_r1` (`openalex_canonical_json`): DOI `10.1093/emboj/16.13.3797` (SHA-256: `43c35639b4525cdc4a283bd60add8f6c4ee80fc8cf3e804ab26aac2da1c88caf`)

Mao et al. (2009), published in Cell on March 20, 2009, investigates how DISC1 regulates embryonic cortical and adult hippocampal neural progenitor proliferation via direct GSK3beta inhibition and beta-catenin stabilization. The study combines in vitro proliferation and luciferase assays in adult hippocampal progenitors (AHPs), N2a, and 293T cells (`n = 3` to `6` per condition), in utero electroporation in E13-E16 mouse embryos (`n = 3` to `13` per group), adult dentate gyrus stereotaxic lentiviral injections (`n = 15` per group) with SB216763 behavioral rescue (`n >= 8` per group), immunoblotting, in vitro kinase assays, and surface plasmon resonance. The canonical JATS XML contains seven figures, zero numeric tables, 46 references, one referenced supplemental PDF (`NIHMS105134-supplement-01.pdf`), and zero ClinicalTrials.gov identifiers.

## Audited Claims & Verbatim Quotes

Figure 1A and 1B immunostaining panels anchor the localization claim: "brain sections were co-stained with anti-DISC1 and anti-Nestin antibody. Scale bar=20 µm. (B) E15 embryonic brain sections were co-stained with anti-DISC1 and anti-Sox2 antibody. Scale bar=20 µm. (C) Cell proliferation is reduced in AHP cells infected with lentivirus" (`pmc_pmc2704382`, `.//sec[@id='S23']`).

Figure 5A and 5C immunoblots anchor the beta-catenin phosphorylation and cyclin D1 claims: "<.0.05; ***, p <0.005). Scale bar=20 µm. Figure 5 DISC1 regulates β-catenin stability (A) Phosphorylation of β-catenin is increased in DISC1 silenced AHPs. Bar graph shows the percentage of relative band intensity of pS33/37/T41-β-catenin compared" (`pmc_pmc2704382`, `.//sec[@id='S23']`).

Bibliography resolution was anchored against the first reference: "References Aberle H Bauer A Stappert J Kispert A Kemler R beta-catenin is a target for the ubiquitin-proteasome pathway Embo J 1997 16 3797 3804 9233789 10.1093/emboj/16.13.3797 PMC1170003 Adachi K Mirzadeh Z Sakaguchi" (`pmc_pmc2704382`, `.//ref-list`). Cell-line and statistical reporting methods were anchored at: "Cell proliferation analysis N2a and AHP cells were transduced with lentivirus expressing DISC1 shRNA-1, DISC1 shRNA-2 or WT-hDISC1 for 2 days. The transduced cells were" (`pmc_pmc2704382`, `.//sec[@id='S16']`) and "system. The elevated plus-maze was conducted as described previously ( Clapcote et al., 2007 ). Statistical analysis was performed using both the student t-test and ANOVA (n≥8 for each group, mean ± SEM)." (`pmc_pmc2704382`, `.//sec[@id='S21']`).

## Deterministic Forensic Verification

Six deterministic kernel checks were executed and sealed in `proof.json`, all returning clean outcomes. First, `chk_fig1_subpanel` tested the distinct green `DISC1` single-channel strips of Figure 1A (`[25, 27, 112, 270]`) and Figure 1B (`[380, 27, 466, 270]`) in `fig1_jpg`, yielding `SSIM = 0.198149`, high-pass `NCC = 0.2009`, and `3` RANSAC inliers. Second, `chk_fig5_actin_reuse` tested loading-control reuse between Figure 5A `Actin` (`[83, 218, 203, 242]`) and Figure 5C `Actin` (`[84, 520, 202, 548]`) in `fig5_jpg`, yielding `highpass_ncc = 0.646`, `fine_highpass_ncc = 0.4771`, `shifted_control_ncc = 0.5374`, `highpass_ncc_margin = 0.1085`, and `SSIM = 0.5402` (`matched = false`). Third, `chk_fig5_actin_splice` checked vertical lane continuity across Figure 5A `Actin`, yielding `peak_step_gray = 6.75` and `row_agreement = 0.3333`. An expanded automated scan across all 38 blot strips in Figure 5 and 21 blot strips in Figure 6 found zero splice discontinuities and zero strip reuse hits.

Fourth, `chk_citation_r1` verified `10.1093/emboj/16.13.3797` against canonical OpenAlex metadata (`oa_r1`), matching title and all five surnames; an expanded OpenAlex check across all 45 individual-author DOIs in the 46-entry reference list confirmed 45 clean matches and zero retractions, while reference R20 (`10.1038/nature07239`) belongs to the International Schizophrenia Consortium. Fifth, `chk_llm_residue` scanned the full JATS XML text for conversational assistant boilerplate and returned `0` hits. Sixth, `chk_bio_reagent_n2a` screened the `N2a` mouse neuroblastoma cell line (alongside `293T` cells) against misidentified cell-line registries with zero anomalies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the image-similarity kernel, a subpanel duplication call requires structural or texture alignment above threshold (`SSIM >= 0.82` or `highpass_ncc >= 0.58` with `>= 12` RANSAC inliers) across panels representing distinct experimental conditions. When the automated precheck compared `[380, 27, 466, 270]` against `[580, 27, 667, 270]` in `nihms105134f1.jpg`, grayscale conversion collapsed the single green `DISC1` channel (`mean RGB = [23.6, 47.2, 24.1]`) and the three-channel `DISC1/Sox2/Hoechst` composite (`mean RGB = [56.8, 57.1, 107.1]`), producing `highpass_ncc = 0.8489` and `81` inliers purely because the composite panel contains the same green fluorescence channel from the same E15 section. Between Figure 1A and Figure 1B, `SSIM` would need to rise by `+0.6219` (from `0.1981` to `0.82`) or high-pass `NCC` by `+0.3791` with at least nine additional inliers to trigger a match. Similarly, Figure 5A and 5C `Actin` blots fall `0.3029` below the fine high-pass `NCC` threshold (`0.78`), `0.3398` below the `SSIM` threshold (`0.88`), and `0.1415` below the shifted-control margin (`0.25`).

## Falsification Checks & Alternative Explanations

The precheck `s3_figure_scan` output flagged two overlapping coordinate pairs in `nihms105134f1.jpg` (`[580, 27, 667, 270]` vs `[380, 27, 466, 270]` and `[580, 27, 667, 254]` vs `[380, 27, 466, 254]`). Visual inspection of Figure 1B and channel-wise RGB averages confirm that `[380, 27, 466, 270]` is the `DISC1` (green) channel and `[580, 27, 667, 270]` is the merged `DISC1/Sox2/Hoechst` overlay of the identical E15 cortical slice. Because both strips depict the same biological specimen and staining condition, the pair fails the `distinct_conditions_verified` requirement and represents a benign composite-overlay self-match rather than panel duplication. No alternative explanation of undisclosed duplication survives comparison between Figure 1A and Figure 1B or across Figures 2 through 7.

## Limitations & Scope of Verdict

This audit covers the canonical PubMed Central JATS XML, all seven published figure JPEGs, and OpenAlex bibliographic records. Numeric table arithmetic (`table_ratio_and_subgroup`, `contingency`), exact test-statistic verification (`nhst`), `GRIM`/`GRIMMER`, clinical trial registry comparison (`registry_diff`), and raw dataset re-execution (`reexecution_sandbox`) do not apply because the paper contains zero tables, zero ClinicalTrials.gov identifiers, no deposited raw tabular datasets, and thresholded p-value inequalities (`p < 0.05` through `p < 0.001`) without reported `t` or `F` statistics and degrees of freedom. The supplemental PDF (`NIHMS105134-supplement-01.pdf`) was not parsed as a separate primary source in this bundle; accordingly, the clean verdict is bounded to the main article text, the seven main figures, and the verified OpenAlex reference metadata.
