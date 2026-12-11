# Audit Report: Cabozantinib and nivolumab with or without live bacterial supplementation in metastatic renal cell carcinoma: a randomized phase 1 trial.

- Work ID: `clin-pmc11405272`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03086-4`
- PMCID: `PMC11405272`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11405272` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11405272&retmode=xml` (SHA-256: `353ee855f76a6f119cb1d407ea07b2039f91534836a30b5a2331ea5d6d9464b2`)
- `ctgov_nct05122546` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05122546` (SHA-256: `193735e5827da8f68fa6c0c466d107533895a120cc8acf907aaa48666659a900`)

This randomized, single-center, open-label phase 1 trial (City of Hope Comprehensive Cancer Center; ClinicalTrials.gov `NCT05122546`) enrolled 30 treatment-naive adults with advanced or metastatic renal cell carcinoma (mRCC) between November 3, 2021 and March 6, 2023. Participants were randomized 2:1 to cabozantinib plus nivolumab with CBM588 (n = 20) or without CBM588 (n = 10). The primary endpoint was change in stool relative abundance of *Bifidobacterium* spp. from baseline to week 13; secondary endpoints included alpha diversity, objective response rate (ORR) by RECIST 1.1, progression-free survival (PFS), adverse events, and circulating cytokines. The manuscript was received on 2024-02-04, accepted on 2024-05-23 (109-day review turnaround), and published on 2024-06-28.

## Audited Claims & Verbatim Quotes

Table 1 (`Tab1`) reports baseline characteristics for all 30 randomized participants alongside unannotated between-arm P values:

> "Table 1 Participant characteristics Overall ( n = 30), median (range) or n (%) Cabozantinib + nivolumab ( n = 10), median (range)" (`pmc_pmc11405272`, `.//table-wrap[@id='Tab1']`)

> "(10) 2 (10) Papillary 2 (7) 0 (0) 2 (10) Sarcomatoid dedifferentiation 2 (7) 2 (20) 0 (0) IMDC prognostic risk Favorable 12 (40) 3 (30) 9 (45) 0.070 Intermediate 12 (40) 5 (50) 7 (35) Poor 6 (20) 2 (20)" (`pmc_pmc11405272`, `.//table-wrap[@id='Tab1']`)

> "20 (67) 5 (50) 15 (75) 0.230 Female 10 (33) 5 (50) 5 (25) Race White 26 (87) 7 (70) 19 (95) 0.563 Asian 3 (10) 2 (20) 1 (5) Other 1 (3) 1 (10) 0 (0) Ethnicity Non-Hispanic or non-Latinx 15" (`pmc_pmc11405272`, `.//table-wrap[@id='Tab1']`)

For efficacy and attrition, the Results section states:

> "One participant in the cabozantinib + nivolumab + CBM588 arm withdrew from the study before the first objective response assessment. ORR was significantly higher among participants treated with cabozantinib + nivolumab + CBM588 compared to those in the control arm (74% (14 of 19) versus 20% (2 of 10), P = 0.01; Fig. 4a )." (`pmc_pmc11405272`, `.//sec[@id='Sec2']`)

For the primary endpoint and registry comparison, the Results and ClinicalTrials.gov record state:

> "The primary endpoint was to determine the change in Bifidobacterium spp. composition of stool from baseline to week 13 of treatment." (`pmc_pmc11405272`, `.//sec[@id='Sec2']`)

> `"primaryOutcomes": [ { "measure": "Change in Bifidobacterium composition of stool", "description": "Will be assessed for patients' stool sample", "timeFrame": "Baseline` (`ctgov_nct05122546`)

## Deterministic Forensic Verification

Six kernel checks were executed against the SHA-256-verified canonical sources:

1. `chk_tab1_imdc_p` (`contingency`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Recomputing the 2 x 3 table for IMDC prognostic risk (`[[3, 5, 2], [9, 7, 4]]`; row totals `[10, 20]`, column totals `[12, 12, 6]`) yields uncorrected Pearson chi-square P = 0.6873 and exact Fisher-Freeman-Halton two-sided P = 0.8777, contradicting the published P = 0.070 by 0.617 to 0.808. All row counts, column totals, and rounded percentages (30%, 50%, 20% vs 45%, 35%, 20%) are internally consistent.
2. `chk_tab1_race_p` (`contingency`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Recomputing the 2 x 3 table for Race (`[[7, 2, 1], [19, 1, 0]]`; row totals `[10, 20]`, column totals `[26, 3, 1]`) yields uncorrected Pearson chi-square P = 0.1366 and exact Fisher-Freeman-Halton two-sided P = 0.0952, contradicting the published P = 0.563 by 0.426 to 0.468. All counts and percentages (70%, 20%, 10% vs 95%, 5%, 0%) sum cleanly.
3. `chk_orr_contingency` (`contingency`, verdict `REPRODUCED_CLEAN`): The 2 x 2 ORR comparison (`[[14, 5], [2, 8]]`) reproduces uncorrected chi-square P = 0.0057 (0.01 rounded to 2 decimals) and Fisher's exact two-sided P = 0.0161 (both below 0.05; no decision flip).
4. `chk_orr_fragility` (`evidential_fragility`, verdict `REPRODUCED_CLEAN`): In `fragility_index` mode, flipping two participants reverses Fisher's exact significance (P = 0.1142), giving a Walsh Fragility Index of 2 against 1 documented withdrawal before response assessment.
5. `chk_registry_nct05122546` (`registry_diff`, verdict `REPRODUCED_CLEAN`): `NCT05122546` was first submitted on 2021-10-27, five days prior to the 2021-11-01 start date (prospective registration). Registered primary outcome (`Change in Bifidobacterium composition of stool`, `Baseline to week 12 of therapy`) and actual enrollment (31) align with the published primary endpoint (week 13 start after 12 weeks of therapy; 30 randomized, 29 analyzed).
6. `chk_editorial_timeline` (`editorial_and_cartel_forensics`, verdict `REPRODUCED_CLEAN`): JATS review dates (received 2024-02-04, accepted 2024-05-23, published 2024-06-28; 109 days) are strictly monotonic.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 1, every 2 x 2 categorical comparison reproduces two-sided Fisher's exact test to three decimal places (Gender P = 0.2308 vs 0.230; Ethnicity P = 0.6999 vs 0.699; Clear cell histology P = 0.5840 vs 0.584; Nephrectomy P = 0.6904 vs 0.690; Metastatic sites >=2, Lung, and Bone P = 1.0000; Lymph node P = 0.6999 vs 0.699; Adrenal P = 0.1400 vs 0.140; Liver P = 0.2512 vs 0.251; Pancreas P = 0.3333 vs 0.333). Only the multi-category 2 x 3 tables for IMDC risk and Race diverge. For IMDC risk, reporting P = 0.070 makes baseline prognostic risk appear borderline imbalanced even though the distribution (30%/50%/20% vs 45%/35%/20%) is statistically balanced (P = 0.687 to 0.878). Sensitivity testing shows that removing one participant from the CBM588 arm (to n = 19) yields chi-square P in [0.5865, 0.7669] for IMDC risk and [0.0416, 0.1541] for Race, never approaching 0.070 or 0.563.

## Falsification Checks & Alternative Explanations

Several alternative explanations were tested and ruled out for `chk_tab1_imdc_p` and `chk_tab1_race_p`:
- **Missing data or footnotes**: `<table-wrap id='Tab1'>` contains no `<table-wrap-foot>`, and all category counts sum exactly to n = 10 and n = 20 (N = 30).
- **Alternative 2 x 3 or ordinal tests**: Likelihood-ratio G-tests give P = 0.6852 (IMDC) and P = 0.1299 (Race). Treating IMDC or Race as ordinal scores gives Kruskal-Wallis P = 0.5703 (IMDC) and P = 0.0573 (Race), Mann-Whitney U P = 0.5864 (IMDC) and P = 0.0624 (Race), and Welch t-test P = 0.6135 (IMDC) and P = 0.1538 (Race).
- **Binary category collapses**: Fisher's exact tests on Favorable vs non-Favorable (P = 0.6942), Intermediate vs non-Intermediate (P = 0.4611), and Poor vs non-Poor (P = 1.0000) do not yield 0.070; White vs non-White (P = 0.0952), Asian vs non-Asian (P = 0.2512), and Other vs non-Other (P = 0.3333) do not yield 0.563.
- **Benign exclusion in Histologic subtype**: Although the four histology rows sum to 33, the text clarifies that 3 participants with clear cell RCC and sarcomatoid features are a subset of the 26 clear cell cases (26 + 2 + 2 = 30), and the reported P = 0.584 matches Fisher's exact test for Clear cell vs non-Clear cell (`[[8, 2], [18, 2]]`, P = 0.5840). Accordingly, Histologic subtype was not flagged.
- **Adverse event table (`Tab2`)**: Although Overall Grade 2 events (4 in control, 5 in CBM588) are fewer than Grade 2 hypertension events (6 and 7), this reflects standard CTCAE worst-grade-per-patient reporting in the Overall row rather than an arithmetic error.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text (`PMC11405272`), baseline and adverse-event tables (`Tab1`, `Tab2`), text-reported efficacy statistics, ClinicalTrials.gov registration (`NCT05122546`), and JATS editorial chronology. Individual-level clinical, metagenomic, and cytokine datasets are held behind a controlled Data Transfer Agreement at TGen and were not publicly downloadable, and raster figures (`Fig1`–`Fig4`, Extended Data `Fig5`–`Fig11`, and Extended Data `Tab1`) and supplementary PDFs were outside the locally cached canonical XML and JSON snapshot. Within these bounds, the Table 1 P-value discrepancies for IMDC prognostic risk and Race are deterministic mathematical mismatches with zero inference of personal intent.
