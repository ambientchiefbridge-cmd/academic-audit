# Audit Report: An epigenetic blockade of cognitive functions in the neurodegenerating brain

- Work ID: `alzh-pmc3498952`
- Track: `alzheimers-neuro`
- DOI: `10.1038/nature10849`
- PMCID: `PMC3498952`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc3498952` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3498952&retmode=xml` (SHA-256: `059fb0b4b9193d8c36833dca43ff2b1222b0c55395264edcb8380bdadf406619`)
- `fig1_jpg` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC3498952.1/nihms-409621-f0001.jpg` (SHA-256: `088edd756c6bc9ba7a4e87baafc889e411f8f8e3832d276a7d6f989c425f9615`)
- `fig3_jpg` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC3498952.1/nihms-409621-f0003.jpg` (SHA-256: `bce5f99501420d1cd06faa1404e8a81e77ffee7112d6c5617fa357301ae473a2`)
- `fig4_jpg` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC3498952.1/nihms-409621-f0004.jpg` (SHA-256: `11324bdd9e5a3794c87ff1f50a9d89127cc30b26cb83d34e7168771adff30058`)
- `oa_r32` (`openalex_canonical_json`): `10.1126/science.287.5453.661` (SHA-256: `f8cafafd75ef65535695f34054ad8d835355719b4e252473e68182b8ac936e6c`)

Gräff et al. (2012, *Nature* 483:222–226; published online February 29, 2012; NIHMS409621) examine whether histone deacetylase 2 (HDAC2) mediates epigenetic repression of neuroplasticity genes during neurodegeneration. The study combines inducible CK-p25 mice (6–8 weeks of p25 induction), 6-month-old 5xFAD mice, and 3–4-month-old conditional `Cdk5` knockout mice (`Cdk5cKO`), with in vitro primary mouse hippocampal neurons treated with hydrogen peroxide or amyloid-beta oligomers, luciferase assays in CAD cells, and post-mortem human CA1 and entorhinal cortex samples across Braak and Braak stages (CON `n=7`, BB I/II `n=4`, BB III/IV `n=7`, BB V/VI `n=8`; total `n=26`). The NIHMS JATS XML record contains 0 structured data tables, 4 composite figures, 0 clinical trial identifiers, and 37 numbered references, all with explicit DOIs and PMIDs.

## Audited Claims & Verbatim Quotes

Eight deterministic checks anchor directly to verbatim passages in `pmc_pmc3498952`:

> "Figure 1 Elevated HDAC2 levels epigenetically block the expression of neuroplasticity genes during neurodegeneration a - c , Representative immunohistochemical"

> "e , Representative WB images and quantification of HDAC1-3 protein in the CK-p25 and control hippocampus (n=6-9 mice each)."

> "h , Quantification and representative WB images of hippocampal extracts of CK-p25 versus control mice (n=3 each)."

> "Figure 4 HDAC2 expression is increased in Alzheimer’s disease patients a - c , Representative immunohistochemical images depicting nuclear HDAC1-3"

> "The target sequences for the two effective shRNAs are CCCAATGAGTTGCCATATAAT (HDAC2 shRNA 2-1, TRCN0000039395) and CGAGCATCAGACAAACGGATA (HDAC2"

> "Dual luciferase assays were conducted on CAD cells 31 (ATCC) that were transfected using lipofectamine (Invitrogen) with 0.5μg of the proximal"

> "32 Li L Lindquist S Creating a protein-based element of inheritance Science 2000 287 661 4 10650001 10.1126/science.287.5453.661"

> "Statistics Statistical analyses were performed using GraphPad Prism 5. One-way ANOVAs followed by Tukey post-hoc tests, or one-tailed Student’s t-tests were used"

## Deterministic Forensic Verification

All eight checks in `proof.json` evaluate cleanly under the deterministic verification kernel (`REPRODUCED_CLEAN`):

1. **Automated & Targeted Subpanel Duplication (`subpanel_duplication`)**: Whole-figure screening across all 4 cached figures segmented 53 subpanels and 5 plot panels, evaluating 49 pHash candidate pairs with 0 confirmed duplications (`anomaly_detected: false`). Direct kernel verification comparing Figure 1a HDAC2 (`[12, 24, 112, 126]`) against Figure 1b HDAC1 (`[114, 22, 214, 126]`) returned `ssim=0.50858`, `highpass_ncc=0.6315`, and `ransac_inliers=7` (threshold `ssim >= 0.82` or `ransac_inliers >= 12`). Comparing Figure 4a CON HDAC2 (`[9, 22, 154, 131]`) against Figure 4b CON HDAC1 (`[161, 22, 306, 131]`) returned `ssim=0.225501`, `highpass_ncc=0.1168`, and `ransac_inliers=6`.
2. **Western Blot Strip Reuse & Splice Continuity (`blot_splice_and_scale_bar`)**: Comparing Figure 1e Western blot strips (`[407, 107, 451, 150]`) against Figure 3h strips (`[501, 249, 546, 283]`) yielded `fine_highpass_ncc=0.0492`, `ssim=0.1456`, and `highpass_ncc_margin=-0.0347`, far below reuse criteria (`fine_highpass_ncc >= 0.78`, `ssim >= 0.88`, `margin >= 0.25`). A vertical discontinuity scan across Figure 1e (`[407, 107, 451, 150]`) measured `peak_step_gray=8.372`, `z_score=3.682`, and `row_agreement=0.3953`, below splice thresholds (`z >= 5.5`, `step >= 10.0`, `row_agreement >= 0.65`).
3. **Molecular Reagents & Cell Line (`bio_reagent_forensics`)**: Comparing `TRCN0000039395` (`CCCAATGAGTTGCCATATAAT`) and `TRCN0000039397` (`CGAGCATCAGACAAACGGATA`) against canonical *Mus musculus* `Hdac2` mRNA (`NM_008229.2`) confirmed exact 21-nucleotide sense-strand matches at positions 1183 and 1432, respectively. Additional manual verification of the human glucocorticoid receptor (`NR3C1`, `NM_000176.3`) S211A mutagenesis primer (`GTAAAGAGACGAATGAGGCTCCTTGGAGATCAGACC`) confirmed exact flanking homology around codon S211 (`AGT` to `GCT` at nt 1119). Screening `CAD` cells against ICLAC/Cellosaurus misidentified registries returned 0 contamination alerts.
4. **Bibliography & Residue Checks (`citation_forensics`, `llm_and_reference_forensics`)**: Reference 32 (`10.1126/science.287.5453.661`) resolved in OpenAlex (`W1977588092`) with title Jaccard `1.0` and exact author match (`Li`, `Lindquist`). Batch querying all 37 cited PMIDs via Europe PMC returned all 37 records with 0 retractions and matching titles. Full-text screening of `PMC3498952_fullText.xml` detected 0 conversational LLM prompt-residue hits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the image-duplication kernel, a true panel-reuse finding requires `ssim >= 0.82` or `highpass_ncc >= 0.58` paired with `>= 12` geometric RANSAC inliers; observed inter-panel similarities in Figures 1 and 4 stayed at `ssim <= 0.50858` and `<= 7` inliers. Under Western blot loading-control verification, a strip-reuse finding requires `fine_highpass_ncc >= 0.78`, `ssim >= 0.88`, and `margin >= 0.25`, compared with observed values near zero (`0.0492` and `0.1456`). For Figure 3j, the reported regression `R^2 = 0.686` (`p <= 0.001`) in CK-p25 mice versus `R^2 = 0.019` (`n.s.`) in controls matches standard `F`-test bounds (`F(1,58) = 126.7`, `p < 1e-15` at `n = 60` cells across 3 mice).

## Falsification Checks & Alternative Explanations

Three potential anomalies were explicitly investigated and falsified as benign. First, Reference 32 (*Creating a protein-based element of inheritance*, *Science* 2000) is cited in Methods for the constitutively active glucocorticoid receptor construct `GR526`. Checking canonical OpenAlex metadata and the paper's abstract confirmed that Li and Lindquist (2000) fused yeast Sup35 NM to the rat glucocorticoid receptor to engineer the `NMGR526` (`GR526`) construct, making the citation accurate. Second, the NIHMS XML captions for Figure 2 (`e, g` / `(c)` / `(e)` / `f, f, g, h`) and Figure 4 (`d-e` for panels `d-f`) contain minor panel-lettering typos relative to the rendered figure labels, which represent author-manuscript typesetting slips rather than numeric or statistical contradictions. Third, automated OpenAlex reference screening in precheck returned HTTP 429 rate-limit errors (`references_checked: 0`), so all 37 bibliography entries were verified via Europe PMC PMID batch lookup (`37/37` clean, `0` retractions), ruling out undisclosed retracted-citation dependency.

## Limitations & Scope of Verdict

This audit covers the canonical NIHMS JATS XML full text (`PMC3498952`), the four primary figure JPEGs (`nihms-409621-f0001.jpg` through `f0004.jpg`), NCBI RefSeq nucleotide records (`NM_008229.2`, `NM_000176.3`), OpenAlex metadata for Reference 32, and Europe PMC records for all 37 cited PMIDs. Because the manuscript contains zero structured tables, zero clinical trial registrations, and no printed `t`, `F`, or `chi^2` tuples with explicit degrees of freedom, tabular (`grim`, `grimmer`, `contingency`, `table_ratio_and_subgroup`) and `nhst` checks did not apply. Six supplementary files listed in the S3 manifest (`NIHMS409621-supplement-1.pdf` through `6.pdf`) and raw image-quantification spreadsheets were not bundled in the canonical cache and remain outside the scope of this verification.
