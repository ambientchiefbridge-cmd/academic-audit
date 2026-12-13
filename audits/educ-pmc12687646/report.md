# Audit Report: Power from the playground: Power-FULL Biofilms - a hands-on classroom activity using microbial fuel cells and electroactive biofilms to generate electricity

## Target Work & Canonical Source Anchors

We audited educ-pmc12687646 (PMCID PMC12687646, DOI 10.1128/jmbe.00144-25), a 2025 Curriculum article published in Journal of microbiology & biology education (ISSN 1935-7885) on 2026-12-13 at 03:18 CST (America/Chicago; UTC 2026-12-13T09:18Z). Authors are Hannah Bird (ORCID 0000-0002-7312-5440, first), Jack Reeder, Jordan Day, Elizabeth Heidrich (ORCID 0000-0001-7964-4156, corresponding author, elizabeth.heidrich@newcastle.ac.uk), and Pavlina Theodosiou (last) from the School of Engineering, Newcastle University. Handling editor metadata in the second JATS contrib-group identifies Dave J. Westenberg (Missouri University of Science and Technology, Rolla, Missouri, USA). Note that the consigliere MCP server was inactive during this run, so sovereign life-context and evidence-logging tools were unavailable.

Primary verification rests on eight SHA-256-pinned canonical sources in source_snapshot.json: full-text JATS XML pmc_pmc12687646 (42,493 B, sha256 6a55e5c88821266bd859b835b77d2686b051478668ca3d32fcddc05f0952dd34), four OpenAlex canonical JSON snapshots covering every DOI-indexed reference (oa_10_1128_jmbe_v16i2_934, oa_10_1128_jmbe_v14i2_563, oa_10_1073_pnas_1320645111, oa_10_3389_feduc_2023_1279861), and three PMC S3 raster figures (fig_f002_s3, fig_f003_s3, fig_f004_s3). We also retrieved and inspected the Word supplement jmbe.00144-25-s0001.docx (2,126,142 B, sha256 e15e88450dec1b6b833942945fe9d357ebf783200f0c7356be45b52b72e67d07) containing Appendices 1 through 4 and eight embedded media images, plus PubMed metadata for PMIDs 26753046, 24358392, and 25225368.

## Audited Claims & Verbatim Quotes

```text
Receipt and acceptance dates (.//article-meta/history): "26 6 2025 01 9 2025"
Editorial assignment (.//article-meta/contrib-group[2]): "Editor Westenberg Dave J. Missouri University of Science and Technology , Rolla , Missouri , USA"
Conflict statement (.//fn[@fn-type='COI-statement']): "The authors declare no conflict of interest."
Materials contact (.//sec[@id='s2-1']): "The estimated cost per complete MFC kit, including accessories and consumables (but excluding labor and laser-cutting costs), is approximately £40."
Outreach inquiry (.//sec[@id='s2-1']): "For those interested in using the kit for outreach or laboratory activities, please contact info@metzero.co.uk."
Figure 2 credit (.//fig[@id='F2']): "MFC design and components courtesy of METzero Technologies, UK, published with permission."
Funding grant (.//ack): "This work was sponsored by National Biofilms Innovation Centre (NBIC) Public Engagement and Outreach grant number BB/R012415/1 PE009."
```

The manuscript describes a 5-week outreach workshop for UK Key Stage 2 primary-school pupils aged 7 and older, combining storytelling, classroom safety protocols, microbial fuel cell (MFC) construction from laser-cut Perspex frames and playground mud, weekly multimeter voltage tracking, a cold-temperature ice-bath perturbation on 24 November, and serial or parallel array connections to power a buzzer and weather station. Main-body Table 1 is a qualitative weekly schedule with zero counts, sample sizes, means, standard deviations, or hypothesis-test statistics.

## Deterministic Forensic Verification

Ten deterministic kernel checks passed with verdict REPRODUCED_CLEAN across four verification modules, visualized in ![Verification Mechanism](diagrams/mechanism.svg).

1. Editorial chronology check (chk-review-timeline) verified receipt on 2025-06-26, acceptance on 2025-09-01 (67 calendar days), electronic publication on 2025-09-30, and collection date 2025-12-01. Zero date inversions or rapid acceptance anomalies occurred.
2. Editor citation-independence check (chk-editor-citation-stuffing) screened all 6 reference entries against handling editor surname Westenberg. Zero references cite Dave J. Westenberg, and total bibliography size (6 entries) falls well below citation-ring thresholds.
3. Full-text screening (chk-llm-prompt-residue) scanned 2,682 normalized tokens across the entire JATS XML file and returned zero conversational assistant-residue patterns or cutoff artifacts.
4. Reference DOI checks (chk-citation-ref-b2 through chk-citation-ref-b6) resolved all 4 DOI-bearing bibliography entries against pinned OpenAlex records. Reference B2 (10.1128/jmbe.v16i2.934), B3 (10.1128/jmbe.v14i2.563), B5 (10.1073/pnas.1320645111), and B6 (10.3389/feduc.2023.1279861) all yielded exact title Jaccard overlap 1.0, matched author surnames, and non-retracted status. Non-DOI references B1 (Katz LG, 2010, STEM in the Early Years, Early Childhood Research & Practice SEED Conference collection) and B4 (Logan BE, 2008, Microbial Fuel Cells, John Wiley & Sons, Crossref DOI 10.1002/9780470258590) match genuine published sources.
5. Image forensic screening across S3 figures jmbe.00144-25.f001.jpg through f004.jpg and internal Fig. 3 workshop subpanels (A, B, C) yielded zero D4 dihedral or RootSIFT matches. Cross-figure SSIM ranged from 0.1940 to 0.3947 (highest RANSAC inliers 10, highpass NCC margin at most 0.0003), while Fig. 3 panels A vs B, A vs C, and B vs C gave SSIM 0.2658, 0.2364, and 0.1651.

Manual verification of supplementary file jmbe.00144-25-s0001.docx confirmed internal consistency. Summing all 10 unit lines in Appendix 2 Table A (7.00 + 1.88 + 1.00 + 16.80 + 0.80 + 1.82 + 3.12 + 5.00 + 2.00 + 2.00) yields GBP 41.42 excluding labor and laser cutting, consistent with the rounded text estimate of approximately GBP 40. Appendix 4 embeds a scanned primary-school student worksheet for team Wingnut whose plotted curve matches Fig. 4 (128 mV near 12 November, peak near 180 mV on 19 November, drop near 76 mV in the 24 November ice bath, recovering to 180 mV on 1 December).

## Counterfactual Mechanism & Sensitivity Analysis

No mathematical or structural defect was confirmed, so no statistical sensitivity parameter alters a defect verdict. Across the editorial timeline, switching article classification from research report to descriptive curriculum report would still leave the 67-day review window well above the 0-2 day rapid-acceptance cutoff. Across image screening, disabling affine scaling or tightening SSIM thresholds produces the same clean outcome because every image and panel depicts a separate physical assembly stage, photograph, or hand-drawn student scan. In Appendix 2 cost accounting, treating the two approximate lines (GBP 5.00 plasticware and GBP 2.00 wiring/resistors) within plus or minus 25 percent spans GBP 39.67 to GBP 43.17, enclosing the published rounded figure of approximately GBP 40.

## Falsification Checks & Alternative Explanations

Before finalizing REPRODUCED_CLEAN on the 10 kernel-verified dimensions, we checked three alternative failure modes: retracted citations, cross-paper or patent COI contradictions, and student-data anomalies. PubMed esummary confirmed active journal-article indexing for PMIDs 26753046, 24358392, and 25225368 with zero retraction tags. Cross-paper queries across PMC, Crossref, and OpenAlex for Elizabeth Heidrich (0000-0001-7964-4156), Hannah Bird (0000-0002-7312-5440), and Pavlina Theodosiou (including PMC12689808, PMC11743565, PMC7161917, PMC6894309, and 10.3389/fsci.2026.1688727) showed uniform no-conflict declarations, and Google Patents returned zero inventor patents for all three searched authors. Student reading errors on the hand-drawn graph in Appendix 4 (reading 120 mV and 170 mV from unruled intermediate grid intervals) reflect primary-school worksheet grading rather than numerical inconsistency in any statistical claim.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the 10 verified checks above: review chronology, editor citation independence, text screening, bibliography DOI validity, and figure duplication. Table 1 contains no quantitative test statistics, and raw classroom voltage sheets beyond the single scanned Appendix 4 report were not deposited.

Crucially, funding and competing-interest compliance is listed under unexamined_layers in proof.json and was not certified clean. The conflict statement declares "The authors declare no conflict of interest.", while Fig. 2 states "MFC design and components courtesy of METzero Technologies, UK, published with permission." and Materials directs interested educators to "please contact info@metzero.co.uk." Public UK Companies House officer records for METZERO TECHNOLOGIES LTD (company number 15345831, incorporated 2023-12-12, retrieved from find-and-update.company-information.service.gov.uk) list senior author Pavlina Theodosiou (appointed Director 2023-12-12) and corresponding author Elizabeth Heidrich (appointed Director 2024-07-24) as active company directors before manuscript submission on 2025-06-26. Because find-and-update.company-information.service.gov.uk sits outside ALLOWED_PUBLIC_BLOB_HOSTS, the base-branch funding_coi module only adjudicates XML FundRef grants, same-ORCID comparator XML disclosures, US CMS Open Payments, or Google Patents, and METzero Technologies is explicitly named in the paper rather than omitted entirely, corporate-directorship disclosure alignment falls outside automated kernel scope and remains unverified by deterministic CI.

## License & AI-Assistance Disclosure

Structured evidence files (`source_snapshot.json`, `proof.json`, and `diagrams/mechanism.svg`) are dedicated to the public domain under CC0-1.0. Narrative text in `report.md` is licensed under Apache-2.0. This audit bundle was prepared on 2026-12-13 (CST) using model `antigravity-hourly` with human-in-the-loop verification guidelines.
