# Audit Report: Hypothermia protects against ventilator-induced lung injury by limiting IL-1β release and NETs formation.

- Work ID: `prec-pmc12187133`
- Track: `preclinical-bio`
- DOI: `10.7554/elife.101990`
- PMCID: `PMC12187133`
- Journal: eLife

## Target Work & Canonical Source Anchors

- `pmc_pmc12187133` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12187133&retmode=xml` (SHA-256: `ba9a364f44d20f9b7cc47a0b8fd1197b5c20d15c9db7e31c41b377eb59c33f4b`)

The target is a 2025 eLife research article on the effect of hypothermia on ventilator-induced lung injury and on neutrophil extracellular trap (NET) formation. The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and pinned by the SHA-256 digest recorded in `source_snapshot.json`. The precheck counted fifteen figure images and ten supplement files, and parsed no data tables. The cached publication date is 2025-06-24. The precheck recorded two editors (a reviewing editor and a senior editor), one funding group from the National Heart, Lung, and Blood Institute, and no retracted references.

The audit concentrates on Figure 5, which reports NET quantification in vitro for bone marrow neutrophils (BMN) and alveolar neutrophils (AN). Panels D and G are microscopy montages with three treatment rows (MEDIUM, LPS, and IL-1β) and two columns. The precheck scanned ten figure images, segmented 93 subpanels, and flagged a small set of candidate pairs. One candidate pair lies within Figure 5.

## Audited Claims & Verbatim Quotes

The audited object is the set of representative microscopy images in Figure 5, panel G. The figure legend describes the microscopy images as follows, quoted verbatim from the canonical XML: "were analyzed as elongated shaped SYTOX Green-positive cells and expressed as percentage (%). The SYTOX Green- and Hoechst-positive cells are represented by green and white colors, respectively, on the representative images. Scale bars: 100 µm."

The legend states that the values are "representative of three independent experiments." The methods section describes the treatments used for NET quantification in vitro, quoted verbatim: "In the first set, after resting the cells for 1 hr at 37°C, the cells were treated with the following: LPS (30-100,000 ng/mL); IL-1β (recombinant mouse IL-1β protein, ab259421, Abcam) (0.3-1000". The row labels printed inside Figure 5 panel G are LPS 10 µg/mL and IL-1β 100 ng/mL, read from the figure image and not from the text. The claim tested is therefore that the two regions in the MEDIUM column, which the figure labels with different treatments, are distinct microscopy fields.

## Deterministic Forensic Verification

The `subpanel_duplication` kernel was run on the cached figure file `figures/elife-101990-fig5.jpg`. The first region is the box x 397 to 564 and y 523 to 648, which is the LPS row. The second region is the box x 397 to 564 and y 650 to 775, which is the IL-1β row. The kernel converts both regions to greyscale and searches D4 dihedral transforms, contrast inversion, and multi-scale affine alignment. It reported the following values for the pair.

- Structural similarity (SSIM) after best transform: 0.953, with the rot0 transform, no contrast inversion, and an estimated scale ratio of 1.0.
- Normalised cross-correlation (NCC): 0.942.
- High-pass NCC: 0.936. Against a shifted control, the high-pass NCC is 0.322, a margin of 0.613.
- RANSAC inliers for the affine alignment of matched keypoints: 46, against a minimum of 12.
- Verdict: `SUBPANEL_DUPLICATION_MATCH`, using the kernel default SSIM threshold of 0.82.

The values above are printed by the kernel from the image file. The precheck produced the same values in an earlier run of the same code, so that run is a repeat rather than an independent confirmation. The offset between the two boxes is 127 pixels vertically, computed from the box coordinates, and the kernel's estimated scale ratio is 1.0.

Two sensitivity runs were made. Shifting both boxes together by two pixels in each direction, and by three pixels diagonally, kept the SSIM between 0.952 and 0.966 and the inlier count between 39 and 48, with the same verdict in every case. A control comparison of the LPS-row region in the MEDIUM column against the LPS-row region in the ION 3 µM column of the same panel, which is a different field, gave an SSIM of 0.349, a high-pass NCC of 0.541, and 4 inliers, with a clean verdict. Earlier precheck candidates in Figures 1 to 3 and the Figure 1 supplement were plot-curve pairs with SSIM between about 0.68 and 0.74. These were not counted, because they are dose-response curves drawn on similar axes rather than pixel-level matches.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the finding is that two independent microscopy fields would not produce an aligned similarity near 0.95 with 46 matched keypoints. The control comparison above shows the kernel's output for a different field in the same panel, which is far below the aligned pair. The shifted-box runs show the result does not depend on the exact box edges within a few pixels.

The rounding bound used for the other checks in this series does not apply here, because the kernel works directly on the stored pixel values of the published JPEG. The result is a property of the stored file, and it was not converted into a numeric tolerance. The labels LPS 10 µg/mL and IL-1β 100 ng/mL were read from the image and are printed on the figure. The values derived from the box coordinates are the 127-pixel vertical offset and the 167 by 125 pixel box size. The values printed by the kernel are the SSIM, NCC, high-pass NCC, control NCC, and inlier counts.

## Falsification Checks & Alternative Explanations

The two required falsification fields were recorded. The `distinct_conditions_verified` field records that the two regions sit in rows labelled with different treatments in panel G, LPS 10 µg/mL and IL-1β 100 ng/mL, read from the figure image. The `figure_legend_quote` field records the legend sentence that describes the representative images, quoted verbatim above.

Three benign explanations were considered. First, the MEDIUM control could have been deliberately reused as a shared image for two rows. The figure labels the rows with different treatments, and the legend does not say that the MEDIUM field is shared, so this explanation is not stated by the paper. Second, a figure-assembly step could have placed the same raster block twice. This would produce the same pixel content whatever the cause, so the image alone cannot distinguish a layout copy from a reuse of the same acquisition. Third, the two regions could be separate fields that happen to look alike. The control comparison makes this unlikely at the pixel level, since a different field in the same panel gives an SSIM of 0.349.

The text does not say whether each row's MEDIUM field was acquired separately. Determining how the images were acquired would require the raw microscopy files, which are not part of the canonical source. The finding is therefore stated only as a pixel-level match between two regions of the published figure, with no inference about how the figure was prepared.

## Limitations & Scope of Verdict

The verdict is `FINDING_CONFIRMED` and is provisional. It rests on one kernel check of one pair of regions in the published JPEG figure, with the two sensitivity runs and one control described above. The check did not use raw image files, source data, or laboratory records, and it cannot establish how the regions came to match. The verdict is not a judgement about the experiments, the conclusions, or the authors. The supplementary files were not analysed, and the article reports no parsed data tables, so no data-level checks were run. Any decision on this finding should follow review of the original image files by the journal or the authors, and the finding is subject to the Opus review required by the routine.
