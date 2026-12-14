# Audit Report: Metformin treatment in late middle age improves cognitive function with alleviation of microglial activation and enhancement of autophagy in the hippocampus.

- Work ID: `psyc-pmc7884047`
- Track: `psych-behavior`
- DOI: `10.1111/acel.13277`
- PMCID: `PMC7884047`
- Journal: Aging cell

## Target Work & Canonical Source Anchors

- `pmc_pmc7884047` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7884047&retmode=xml` (SHA-256: `cef0871093bbf9ee4ed53b9c2257d9e59c361ee45cad6ac7f37fe3d89a7d448d`)
- `pmc7884047_pdf` (`oa_pdf`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC7884047.1/PMC7884047.1.pdf` (SHA-256: `3aba984cea656bf9c54549a5a853c1dbcb21ae44c4480ad87f240c9027204ae4`)
- `pmc7884047_fig3` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC7884047.1/ACEL-20-e13277-g003.jpg` (SHA-256: `4862b08b932930701b7b04e72d949c05e9d27397a21089b589ef17c2483f87e6`)
- `pmc7884047_fig5` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC7884047.1/ACEL-20-e13277-g005.jpg` (SHA-256: `829890f5d5c2c392683e9e099b6505d07c57349e9adc2c9035e48140e2704acc`)

Kodali et al. (2021) evaluate ten weeks of daily oral metformin (100 mg/kg) started at 18 months of age in male C57BL6/J mice (total sample n = 59 across three cohorts: 11 young adult controls and 12 untreated 18-month mice for baseline behavioral profiling, 24 18-month mice randomized to aged control or aged-MET groups at 12 per arm for 10-week treatment and histology, and 12 additional 18-month mice at 6 per arm for a 2-week biochemical assay arm). The manuscript was received by Aging Cell on 2020-04-29, revised on 2020-09-29, accepted on 2020-10-23, and published online on 2021-01-14 (177 days from submission to acceptance). The article contains zero XML tables, six primary figures, one graphical abstract, and one supplementary DOCX file (`ACEL-20-e13277-s001.docx`) containing Figures S1 and S2 plus expanded laboratory protocols.

## Audited Claims & Verbatim Quotes

Every forensic check in `proof.json` anchors directly to verbatim text in `pmc_pmc7884047`. The Methods cohort and body-weight summary reads: "The weight of animals was comparable between aged and aged‐MET groups at the commencement of the study (aged, mean ± SEM, 38.7 ± 1.3 g; aged‐MET, 42.3 ± 3.5 g)" following group randomization described in the preceding sentence: "Next, for studying the effects of long‐term MET treatment on cognitive function, two groups of mice were randomly assigned either to the control aged or aged‐MET groups (n = 12/group, total, 24 mice)."

For the metabolic endpoint, Results Section 3.8 states: "Although blood glucose concentration was reduced in MET‐treated animals by 13%, the reductions were not significant statistically (aged, mean ± SEM = 148.1 ± 7.0 mg/dl; aged‐MET, 129.0 ± 10.4 mg/dl, p > 0.05)."

For the hippocampal ELISA and Western/assay claims in Figure 6, Results Section 3.6 states "interleukin‐1 beta (IL‐1β, p = 0.066, Figure 6 (b))" and Section 3.7 states "reduced concentration of mTOR complex ( p < 0.05, Figure 6 (h)) in the hippocampus." Statistical conventions are defined in Section 2.11: "The values mentioned in the bar charts are mean ±SEM, and p < 0.05 was considered statistically significant."

Imaging and disclosure claims anchor to Figure 3 ("expression of p‐AMPK in the hippocampal CA3 pyramidal neurons from aged mice (a1, a2) and aged‐MET mice (b1, b2)"), Section 3.5 ("Representative images of Syn+ and PSD95+ puncta in the CA3 stratum radiatum of mice belonging to young, aged, and aged‐MET groups are illustrated in Figure 5 (g1‐i3)"), the article title, and Section 5 ("The authors declare no conflicts of interest.").

## Deterministic Forensic Verification

Ten deterministic kernel checks executed in `proof.json`, and all ten returned `REPRODUCED_CLEAN`. Values below are marked as printed (read from XML text), derived (computed by the verification kernel or Python arithmetic), or read from a figure (measured from pixel coordinates in extracted high-resolution figure images).

Check chk-1 (blood glucose, nhst). Printed: aged 148.1 +- 7.0 mg/dl, aged-MET 129.0 +- 10.4 mg/dl, n = 6 per group from Section 3.8, relative reduction 13%, reported p > 0.05. Derived: exact relative decrease is (148.1 - 129.0) / 148.1 = 12.90%, pooling SEM yields SE_diff = 12.536 mg/dl and t(10) = 1.5236, giving two-sided Student p = 0.1586 (> 0.05).

Check chk-2 (baseline body weight, nhst). Printed: aged 38.7 +- 1.3 g vs aged-MET 42.3 +- 3.5 g at study start, n = 12 per group, comparable between groups (p > 0.05). Derived: t(22) = 0.9642, two-sided Student p = 0.3454 (> 0.05). Follow-up weight checks at 2, 6, and 9 weeks (not added as separate checks) similarly yielded t <= 0.6262 and p >= 0.5376.

Check chk-3 (Figure 6b IL-1beta, plot_geometry). Read from a figure: calibrated pixel coordinates of the 6 coral-red squares (Aged) and 6 cyan diamonds (Aged-MET) in the 2080 x 2767 raster (`/Im1`) extracted from `PMC7884047.1.pdf`, spanning y-axis 0 to 600 pg/mg protein. Derived: 6 dots per group match n = 6, group means 390.04 vs 305.38 pg/mg, SEM 24.39 vs 32.96, two-sided Student p = 0.06586 (matching the printed p = 0.066 within 0.0002).

Check chk-4 (Figure 6h mTOR complex, plot_geometry). Read from a figure: pixel positions of 6 Aged and 6 Aged-MET markers in the 2080 x 2767 raster on the 0 to 3600 pg/mg scale. Derived: group means 2450.89 vs 1942.48 pg/mg, two-sided Student p = 0.04956, consistent with the printed *p < 0.05 threshold.

Checks chk-5 and chk-6 (micrograph comparison, subpanel_duplication). Tested on canonical S3 figures `ACEL-20-e13277-g003.jpg` (p-AMPK+/DAPI CA3 panels a1 vs b1) and `ACEL-20-e13277-g005.jpg` (Syn/PSD95 merged panels g3 vs h3). Derived: 4 RANSAC inliers with high-pass NCC 0.0572 (margin 0.0464) for Figure 3 and 3 inliers with high-pass NCC 0.0954 (margin 0.0793) for Figure 5, well below duplication thresholds.

Checks chk-7 through chk-10 (document_provenance, editorial_and_cartel_forensics, llm_and_reference_forensics, funding_coi). Derived: `PMC7884047.1.pdf` (19 pages, Adobe InDesign CC 2015, nine embedded Lato/Helvetica/STIX font subsets, zero OCR-only pages) matches its 2021 publication year; the 177-day review window raises zero timeline anomalies; full-text screening shows zero LLM prompt-residue patterns; and intra-XML disclosure review shows no omitted commercial parent among the public funders.

External verification checks outside `proof.json` also cleared. Querying NIH RePORTER confirmed grant `1R01NS106907` under PI Ashok K. Shetty at Texas A&M University, and PubMed `esummary` resolved all 60 cited PMIDs with zero missing records and zero retractions. Cross-paper SIFT comparison against 86 figures from 12 open-access papers sharing Shetty or Kodali co-authorship yielded zero verified micrograph duplications (0/45 tiled high-resolution pairs).

Two minor reporting discrepancies were observed and left uncounted because neither alters sample totals or statistical inference. First, Object Location Test (OLT) Methods in Section 2.3 and `ACEL-20-e13277-s001.docx` state an inter-trial interval (ITI) of 15 min, whereas OLT Results in Section 3.2 state 30 minutes (matching the PST interval immediately above). Second, Section 3.3 describes Aged NORT performance as lacking novelty preference while printing `(p < 0.05, Figure 2 (G1))`, whereas Figure 2(g1) explicitly marks the comparison `NS` (digitized Student p = 0.0927, Welch p = 0.0927, with Aged-MET preference in Figure 2(g2) at Student p = 0.00046, matching `***`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For two-sample Student t-tests evaluated at alpha = 0.05, the blood glucose check at df = 10 requires |t| >= 2.2281 to cross significance. Holding SE_diff fixed at 12.536 mg/dl, the observed mean difference of 19.1 mg/dl would need to reach at least 27.93 mg/dl to yield p < 0.05. Similarly, baseline body weight at df = 22 requires |t| >= 2.0739 (mean difference >= 7.75 g against observed 3.60 g). Both endpoints lie comfortably outside any borderline flip zone.

For Figure 6(b) and Figure 6(h) scatter digitization, pixel quantization noise of +-1 pixel on a ~345 px axis span changes calibrated concentrations by ~0.3%, corresponding to p-value shifts below 0.002. In Figure 6(h), parametric Student testing gives p = 0.0496 while Welch testing gives p = 0.0502, reflecting sensitivity near 0.05 expected when n = 6 per group and standard deviations are modest (361 vs 425 pg/mg); the Methods explicitly state equal-variance Student's t-tests when SDs do not significantly differ.

## Falsification Checks & Alternative Explanations

Three benign technical explanations were tested and ruled out before accepting clean outcomes. First, initial full-box screening between Figure 3 panels `a1` and `b1` produced an apparent match (93 inliers) when the crop box extended 4 pixels into the shared horizontal white panel border. Cropping strictly inside the dark-field micrograph boundaries dropped inliers to 4 and high-pass NCC to 0.0572 (0.2345 on the 2080 px raster), showing a panel-border artifact without tissue overlap.

Second, dark-field p62 panels in Figure 6 (`l2`, `m2`, `n2`) contain white `SR` and `SP` anatomical labels stamped in near-black corners. Inlier overlays confirmed that SIFT matches clustered exclusively on those printed text characters while cellular red p62 puncta remained visually and spatially distinct.

Third, `pdf_xobject_or_mask_tamper` flagged a repeating 987 x 985 TIFF XObject (`/Im0`) on pages 2 through 19 of `PMC7884047.1.pdf`. Extracting and inspecting that bitmap confirmed it is the 1887 Anatomical Society journal seal repeated on publisher page headers, not a masked figure region.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the ten verified quantitative, geometric, imaging, provenance, timeline, and disclosure checks listed in `proof.json`. Animal-level spreadsheets from AnyMaze, Neurolucida tracings, raw ELISA plate OD tables, and confocal Z-stack source files were not deposited alongside the article and could not be re-analyzed directly. Micrograph and scatter-plot kernel checks in `proof.json` evaluate representative primary panels, supplemented by visual inspection of all six main and two supplementary figures plus cross-paper SIFT screening against 12 team articles.

Bundle license: CC0-1.0 for audit prose and diagrams; Apache-2.0 for verification code. Generated with `antigravity-hourly`.
