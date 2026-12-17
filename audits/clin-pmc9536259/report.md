# Audit Report: Tofacitinib blocks IFN-regulated biomarker genes in skin fibroblasts and keratinocytes in a systemic sclerosis trial

- Work ID: `clin-pmc9536259`
- Track: `clinical-trials`
- DOI: `10.1172/jci.insight.159566`
- PMCID: `PMC9536259`
- ClinicalTrials.gov: `NCT03274076`
- GEO Accession: `GSE209635`
- Journal: JCI Insight (2022)

## Target Work & Canonical Source Anchors

This audit examines Khanna et al. (2022), a phase I/II double-blind, placebo-controlled trial with open-label extension evaluating tofacitinib 5 mg twice daily versus placebo in 15 participants with early diffuse cutaneous systemic sclerosis (dcSSc; 10 tofacitinib, 5 placebo). Primary canonical anchors pinned with SHA-256 checksums in `source_snapshot.json` are the Europe PMC/NCBI JATS XML (`pmc_pmc9536259`), the ClinicalTrials.gov APIv2 JSON (`ctgov_nct03274076`), the IRB clinical protocol PDF uploaded to ClinicalTrials.gov (`ctgov_prot_002`, `Prot_002.pdf`, Version 4.0 dated 2 July 2018), the supplemental figures and clinical tables PDF (`s3_supp_pdf`, `jciinsight-7-159566-s206.pdf`), and the three supplemental Microsoft Excel workbooks archived on PMC Open Data S3 (`s3_table_s5` = `s208.xlsx`, `s3_table_s6` = `s209.xlsx`, and `s3_table_s7` = `s210.xlsx`). Associated public NCBI GEO series metadata (`GSE209635`, covering 30 sample records `GSM6381595` through `GSM6381624`) and OpenAlex bibliographic metadata (`W4290785747`, zero retracted citations across 63 referenced DOIs) were inspected for protocol, sample-count, and citation verification.

## Audited Claims & Verbatim Quotes

Five deterministic checks in `proof.json` evaluate primary clinical trial registration, Table 1 reproducibility, skin biopsy scheduling, placebo scRNA-seq paired sample counts, and supplemental genomic tables.

1. Skin biopsy schedule conflict (`chk_biopsy_week_conflict`): Methods (`scRNA-Seq`) states, "A skin biopsy (3 mm) of the involved forearm skin was performed on each participant, at baseline and at week 12." By contrast, Protocol v4.0 (`Prot_002.pdf`, p. 29) states under Skin Biopsy, "Collection: Baseline, Week 6", matching the Abstract ("obtained at baseline and 6 weeks following the initiation of treatment").
2. Placebo paired-biopsy count conflict (`chk_placebo_biopsy_n_conservation`): Results states, "focusing on tofacitinib-treated participants in view of the small number of placebo-treated participants who had data at both baseline and week 6 ( n = 4)." Figure 1A caption states, "skin from 15 participants with dcSSc at baseline and 6 weeks after treatment with tofacitinib ( n = 10) or placebo ( n = 5; A )."
3. Week-24 clinical endpoints (`chk_registry_nct03274076`, `chk_mrss_week24_repro`): Results and Supplemental Table 2 report zero Grade 3 or higher adverse events in either arm before Week 24, matching `NCT03274076`. Supplemental Table 3 (`s206.pdf` p. 17) reports Week-24 tofacitinib median mRSS change `-5.5 (-6.0, - 1.0)`, matching `"value": "-5.5"` in `NCT03274076`.
4. Macrophage interferon claim and Table S7 correlations (`chk_reexec_s3_workbooks`): Results asserts, "Further, none of the IFN-regulated genes upregulated in baseline macrophages were reduced after tofacitinib", immediately after listing "positive correlations of BAX, IFI6, IFITM1, IFITM2, IFITM3, IRF1, IRF9, ISG15, MED14, MX1, and STAT1 with the mRSS." Under SFRP2/DPP4 fibroblasts, Results adds, "Remarkably, expression of 18/30 genes in this cluster correlated with baseline mRSS ( Supplemental Table 7 )".

## Deterministic Forensic Verification

Running the base-branch forensic kernel against all pinned canonical files produces two confirmed reporting and sample-conservation mismatches alongside clean core clinical and Table 1 checks. In `chk_biopsy_week_conflict`, Methods (`value = 12` weeks) diverges from Protocol `Prot_002.pdf` p. 29 (`value = 6` weeks) and the Abstract. In `chk_placebo_biopsy_n_conservation`, Results (`main_text_n = 4` paired placebo biopsies) fails sample conservation against the `5` paired placebo Baseline/Week-6 libraries anchored in Figure 1A, Figure S3A, and `GSE209635` (unexplained gap of 1 participant). Meanwhile, `chk_registry_nct03274076` confirms prospective ClinicalTrials.gov registration (-28 days before study start `2017-09-25`), matching enrollment (`15` vs `15`), and matching primary safety outcome definition (token overlap `0.5455`). `chk_mrss_week24_repro` confirms exact match of Week-24 tofacitinib mRSS median change (`-5.5`).

In `chk_reexec_s3_workbooks`, isolated execution of `repro.py` across the SHA-256-verified workbooks `s208.xlsx`, `s209.xlsx`, and `s210.xlsx` verifies that all 176 numeric and ND entries of published Table 1 reproduce cleanly (`176/176` within `0.0051`). Simultaneously, deterministic workbook inspection establishes four secondary quantitative errors:

1. In `Table S5` (`s208.xlsx`), across 147,171 gene rows in nine cell-type sheets (`170` of which carry Excel date-serial integers such as `44083` or `43892` rather than gene symbols), every negatively correlated gene (`48,685` rows; `0` numeric negative-correlation p-values) evaluates to `#NUM!` because Excel used unsigned `TDIST(C4,35,2)` without taking `ABS(t)`. Macrophages and NK cells use `df = 34` (`N = 36` samples), whereas the seven other cell types use `df = 35` (`N = 37`).
2. Contradicting the negative macrophage claim, `Table S6` (`s209.xlsx`, `Macrophages`) contains 21 genes with both baseline positive mRSS correlation (`p < 0.05` in `Table S5`) and post-tofacitinib reduction (`delta < 0`, `p < 0.05` in `Table S6`). These include named interferon pathway gene `IFITM3` (baseline `r = 0.618606`, `p = 5.79e-05` in `Table S5`; post-tofacitinib `delta = -0.631568`, `p = 0.017472` in `Table S6`) as well as `FCGR1A` (`r = 0.369826`, `p = 0.026418`; `delta = -0.228048`, `p = 0.009299`) and `LAP3` (`r = 0.366028`, `p = 0.028129`; `delta = -0.319982`, `p = 0.014386`), both of which are plotted in Figure S9B alongside `STAT3`. In `Table S5` (`Macrophages`), IPA lists `BAK1` (`r = 0.425611`, `p = 0.009656`), whereas Results printed `BAX` (`r = 0.269481`, `p = 0.111974`). Analogous omissions occur for `ISG15` in dendritic cells (`r = 0.397787` to `delta = -0.625570`, `p = 0.011789`) and `STAT3` in T cells (`r = 0.499217` to `delta = -0.309820`, `p = 0.014564`).
3. In `Table S7` (`s210.xlsx`), `MYOC/CCL19 fibroblast JAK2 cluster` row 36 prints `HPGD` as `r = 0.0335699`, `p = 0.843958`. In `Table S5` (`Fibroblast 6&7`), those values belong to `HPGDS` (`row 13011`, `r = 0.0335699`), whereas `HPGD` (`row 15660`) has `r = -0.4414326`, `t = -2.910472`, `P = "#NUM!"` (`exact p = 0.006238`).
4. In `Table S7` (`MYOC/CCL19 fibroblast STAT1 cluster` row 19), `VIRMA` (`r = 0.29712202`, `df = 35`) prints `p = 0.74143` instead of the exact two-tailed Student t value `0.074121` (omitted leading zero after decimal point). In `SFRP2/DPP4 fibroblast STAT1 cluster`, `Table S7` and Figure 3D contain 29 genes (`18` with `p < 0.05`), not `30` (`18/30` in Results).

## Counterfactual Mechanism & Sensitivity Analysis

![Verification flow and mechanisms](diagrams/mechanism.svg)

Under counterfactual inspection, none of the confirmed reporting or workbook errors alter the trial's primary safety outcome (`0` Grade 3+ AEs in both double-blind arms), the modest clinical efficacy estimates in Supplemental Table 3, or the downregulation of interferon-stimulated genes in skin fibroblasts and keratinocytes (`Table S6`). The Week-12 text in Methods propagates directly into every GEO `GSE209635` `!Sample_extract_protocol_ch1` entry even though all 15 post-treatment sample titles are labeled `W6` (`PBO-W6`, `TOFA-W6`). Similarly, Excel's unsigned `TDIST()` error generated `#NUM!` whenever `r < 0`, obscuring `HPGD`'s negative mRSS correlation (`r = -0.4414`, `p = 0.006238`) and likely contributing to transcription of the adjacent positive gene `HPGDS` (`r = 0.0336`, `p = 0.844`) during manual assembly of `Table S7`.

## Falsification Checks & Alternative Explanations

We tested benign explanations across every flagged check:

1. Biopsy week: Checked `Prot_002.pdf` Schedule of Events (p. 32), which leaves Week 12 blank for Skin Biopsy (`X` only at Baseline and Week 6), confirming Week 6 as the true protocol collection timepoint.
2. Placebo `n = 4` vs `n = 5`: Searched the full XML and `s206.pdf` for any quality-control sample exclusion at Week 6 (zero disclosures found). Figure S3A depicts all 30 individual `SC` libraries (`SC159` through `SC254`), matching all 5 paired placebo participants in `GSE209635` (`01-101`, `01-105`, `01-107`, `01-112`, `02-501`). One placebo participant withdrew later before Week 24 (`Fig. S1`, `Table S3`, `N = 4`).
3. Macrophage IFN claim: Tested whether restricting "upregulated in baseline macrophages" solely to the 11 IPA `Interferon Signaling` genes rescues Results: `IFITM3` is explicitly named in that 11-gene list and is significantly reduced in `Table S6` (`delta = -0.6316`, `p = 0.01747`). Tested whether multiple-testing adjustment could explain omission: Methods explicitly uses uncorrected `p < 0.05` (`sec[4]/sec[8]/p[2]`) for Table S6 IPA inclusion, where `Role of PKR in Interferon Induction` (`-log(p) = 4.19`) and `JAK1/JAK2/TYK2 in Interferon Signaling` (`-log(p) = 2.68`) both appear.
4. `Table S3` Week-24 `HAQ-DI`: Left outside the confirmed error list (`0.13 (0, 0.1)`, where median exceeds Q3), because HAQ-DI increments in steps of `0.125`: a value of `0.125` rounds to `0.13` at two decimals and `0.1` at one decimal.
5. `Table S1` Open-Label Extension `Methotrexate` prints `2.0 (14.2)` for `2/14` (`14.2857%`, or `14.3%` as printed on the line above for `Tendon Friction Rubs`); treated as a minor single-tenth rounding slip. Figure S5B's cluster cell averages reflect exact integer denominators of `31` (`57,416` cells / `31`) rather than `30`, left outside formal defect claims without per-sample barcode tables.
6. Reference check: All 63 unique cited DOIs resolved with zero retractions in OpenAlex (`retracted = 0`).

## Limitations & Scope of Verdict

Because `proof.json` confirms objective reporting and supplemental data inconsistencies while primary safety, efficacy, Table 1, and fibroblast/keratinocyte interferon suppression stand intact, `severity_tier` is classified as `tier2_table_arithmetic` and `headline_finding_impact` is `does_not_affect_headline`. This audit evaluated published aggregate tables, JATS text, ClinicalTrials.gov JSON/protocol records, GEO metadata, and S3 Excel summary sheets; raw FASTQ/Cell Ranger count matrices from `GSE209635` and individual patient CRFs were not reprocessed. Clinical/PHI and privileged-matter exclusions were respected throughout; the Consigliere MCP server was inactive during this cycle.
