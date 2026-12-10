# Audit Report: appl-pmc4995441

## Target Work & Canonical Source Anchors

This audit examines The Global BMI Mortality Collaboration (Writing Committee led by Emanuele Di Angelantonio, Shilpa N. Bhupathiraju, David Wormser, Pei Gao, Stephen K. Kaptoge, John N. Danesh, and Frank B. Hu), Body-mass index and all-cause mortality: individual-participant-data meta-analysis of 239 prospective studies in four continents, The Lancet 2016;388(10046):776-786 (`DOI: 10.1016/s0140-6736(16)30175-1`, `PMCID: PMC4995441`, published `2016-08-20`, cited 3,395 times in OpenAlex).

One canonical NCBI PMC JATS XML record is SHA-256-pinned in `source_snapshot.json`:

- Target article (`pmc_pmc4995441`, `PMC4995441`): SHA-256 `b02d0c5e2ced09031a69db136040c406b110064d7334d00baa91b4552c8c6587`.

In JATS XML, the front-matter `contrib-group` lists the consortium name `The Global BMI Mortality Collaboration`, while the Writing Committee section (`//back/ack[3]`) enumerates all 61 individual writing-committee authors whose names and ORCID identifiers are resolved in OpenAlex (`catalog_entry.authors`). No handling editors appear in JATS XML, so `editors` is recorded as empty.

In the audit priority queue, `appl-pmc4995441` ranked 8th (`priority_score = 62.02`, `impact_score = 25.77`, `detection_score = 8.0`, `association_score = 28.25`) through co-author and institutional catalog links: shared author George Davey Smith (`appl-pmc8546498`), shared institution University of Bristol (`appl-pmc8546498`), and shared institution University of Cambridge (`ml-pmc8053968`). Those queue links govern audit scheduling only; this work's verification outcome is evaluated solely on its own canonical XML record and resolves to `REPRODUCED_CLEAN`.

## Audited Claims & Verbatim Quotes

The meta-analysis pools individual-participant data from 239 prospective cohort studies (`10,625,411` total participants) across Asia, Australia and New Zealand, Europe, and North America, restricting its prespecified primary analysis to never-smokers without known chronic disease at baseline who survived the first 5 years of follow-up (`189` studies, `3,951,455` participants, `385,879` deaths). Five table-level conservation surfaces were anchored verbatim in `PMC4995441_fullText.xml`:

- Check 1 (`c1_tbl1_five_strata_participants`, XPath `//table-wrap[@id='tbl1']`): Table 1 prints participant counts across six WHO BMI categories for five progressively restricted analyses, with footnote totals `*237 studies; 10 622 450 participants`, `9 104 247 participants`, `8 801 617 participants`, `7 805 434 participants`, and `3 951 455 participants`.
- Check 2 (`c2_tbl1_five_strata_deaths`, XPath `//table-wrap[@id='tbl1']`): Table 1 prints death counts across the same six WHO BMI categories and five restriction strata, with footnote totals `1 601 774 deaths`, `1 210 250 deaths`, `1 185 728 deaths`, `949 010 deaths`, and `385 879 deaths`.
- Check 3 (`c3_tbl2_nine_group_primary`, XPath `//table-wrap[@id='tbl2']`): Table 2 subdivides the primary prespecified cohort into nine BMI categories (`15.0-<18.5` through `40.0-<60.0 kg/m2`), reporting `189 studies; 3 951 455 participants; 385 879 deaths` with verbatim cell counts `114 091/12 726`, `230 749/20 989`, `838 907/72 701`, `1075 894/98 833`, `821 303/84 952`, `428 800/45 341`, `330 840/37 318`, `80 827/9 179`, and `30 044/3 840`.
- Check 4 (`c4_tbl3_three_region_participants`, XPath `//table-wrap[@id='tbl3']`): Table 3 disaggregates the nine BMI strata across the three regions with more than 1 million participants, stating footnote participant totals `1 135 600 participants` (Europe, 89 studies), `1 415 087 participants` (North America, 40 studies), and `1 074 385 participants` (East Asia, 46 studies).
- Check 5 (`c5_tbl3_three_region_deaths`, XPath `//table-wrap[@id='tbl3']`): Table 3 reports regional death totals across the same nine BMI strata: `56 477 deaths` (Europe), `219 922 deaths` (North America), and `100 784 deaths` (East Asia).

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_contingency`) against the SHA-256-verified JATS XML of `PMC4995441` confirms `REPRODUCED_CLEAN` on all five anchored table checks with zero arithmetic discrepancies:

- Check 1 (`c1_tbl1_five_strata_participants`): all five row totals match the Table 1 footnote totals identically (`10,622,450`, `9,104,247`, `8,801,617`, `7,805,434`, and `3,951,455`; `anomalies = []`, `feasible = true`).
- Check 2 (`c2_tbl1_five_strata_deaths`): all five row death totals match the Table 1 footnote totals identically (`1,601,774`, `1,210,250`, `1,185,728`, `949,010`, and `385,879`; `anomalies = []`, `feasible = true`).
- Check 3 (`c3_tbl2_nine_group_primary`): the 2 x 9 matrix of deaths and survivors reproduces `385,879` deaths, `3,565,576` survivors, and `3,951,455` total participants with exact column conservation (`anomalies = []`, `feasible = true`). Normal-weight sub-strata (`230,749 + 838,907 + 1,075,894 = 2,145,550`; deaths `20,989 + 72,701 + 98,833 = 192,523`) and overweight sub-strata (`821,303 + 428,800 = 1,250,103`; deaths `84,952 + 45,341 = 130,293`) match Table 1 row 5 exactly.
- Check 4 (`c4_tbl3_three_region_participants`): the 3 x 9 regional participant matrix reproduces `1,135,600` (Europe), `1,415,087` (North America), and `1,074,385` (East Asia), totaling `3,625,072` participants across 175 studies (`anomalies = []`, `feasible = true`).
- Check 5 (`c5_tbl3_three_region_deaths`): the 3 x 9 regional death matrix reproduces `56,477` (Europe), `219,922` (North America), and `100,784` (East Asia), totaling `377,183` deaths (`anomalies = []`, `feasible = true`).

All five XPath quote anchors verify verbatim against `PMC4995441_fullText.xml`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Beyond exact cell-margin conservation, we ran auxiliary consistency checks across every published hazard ratio (HR), confidence interval, subgroup contrast, and cross-table subtraction in `PMC4995441`.

First, subtracting the three major regions in Table 3 (`175` studies, `3,625,072` participants, `377,183` deaths) from Table 2 (`189` studies, `3,951,455` participants, `385,879` deaths) leaves a residual of `14` studies, `326,383` participants, and `8,696` deaths for Australia and New Zealand plus South Asia. Every single one of the nine BMI columns yields a strictly positive residual for both participants (`2,364` to `73,548`) and deaths (`62` to `1,805`), confirming full cross-table partition consistency. Likewise, the `2,961`-participant gap between the 239-study cohort total in the Abstract (`10,625,411`) and the 237-study crude six-group analysis in Table 1 (`10,622,450`) corresponds to the two studies omitted from the six-category crude pooling.

Second, all 85 printed `HR (95% CI)` tuples across Table 1 (30 tuples), Table 2 (9 tuples), Table 3 (27 tuples), and the Abstract and Results prose (19 tuples) satisfy point-estimate CI containment (`verify_regression_parameter` returns `REPRODUCED_CLEAN` on every tuple). Three narrow floating-variance CIs sit at a rounded endpoint: Table 1 no-disease overweight `0.95 (0.95-0.96)`, Table 1 primary overweight `1.11 (1.10, 1.11)`, and Table 2 BMI `25.0-<27.5` `1.07 (1.07-1.08)`. Grid search over unrounded values confirms exact 2-decimal rounding witnesses for all three (`0.9501` with `SE = 0.0027`, `1.1051` with `SE = 0.0001`, and `1.0701` with `SE = 0.0024`), which are expected when floating variances span more than 800,000 participants per category.

Third, Wald contrasts from the published log-linear HRs per `5 kg/m2` above `25 kg/m2` confirm the reported `p < 0.0001` heterogeneity claims for sex (`1.51 [1.46-1.56]` in men vs `1.30 [1.26-1.33]` in women; `z = 6.864`, `p = 6.67e-12`) and baseline age (`1.52 [1.47-1.56]` at `35-49` years vs `1.21 [1.17-1.25]` at `70-89` years; `z = 10.056`, `p = 8.66e-24`).

## Falsification Checks & Alternative Explanations

We also inspected Table 3's bottom row (`p value for heterogeneity` across Europe, North America, and East Asia: `0.0045, 0.28, 0.42, .., 0.89, 0.46, 0.20, 0.48, <0.0001`). A naive fixed-effect Cochran Q test applied solely to the three rounded regional HRs and floating CIs yields smaller p-values in several categories (for example `p = 0.00016` vs reported `0.0045` for underweight and `p = 0.040` vs `0.46` for BMI `27.5-<30.0`), while giving `Q = 5.225` (`p = 0.073`, extreme rounding bound `p >= 0.060`) against the reported `<0.0001` in grade 3 obesity (`40.0-<60.0 kg/m2`). Because the main paper uses random-effects meta-analyses across individual studies (`175` studies in those three regions) and prints neither the heterogeneity test statistic nor study-level variances in Table 3, those p-values cannot be recomputed deterministically from the three regional summary cells alone and are not flagged as a mathematical defect.

Minor typographical defects in JATS XML were noted and verified not to affect arithmetic: Table 1 row 5 col 6 prints `696 88/10 321` with a shifted thin space in `69,688`, row 14 cols 2 and 3 carry trailing semicolons, row 15 col 3 separates CI bounds with a comma (`1.10, 1.11`), and Table 3 spells `heterogeneityl` and `heterogenity`. Precheck screening confirmed zero spinbot tortured phrases and full individual funding and competing-interest disclosures in `//back/ack[4]`.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation across all three empirical tables, cross-table partition consistency, point-estimate CI containment across 85 HR tuples, and Wald consistency of the reported sex and age heterogeneity tests in `PMC4995441`. Because the underlying individual-participant data from 239 prospective cohorts and the supplementary appendix models are not deposited in public machine-readable form inside the PMC JATS XML, this audit does not re-execute the study-specific Cox regressions, the DerSimonian-Laird random-effects pooling, or the Table 3 heterogeneity model specification. Within the full verifiable surface of the canonical JATS XML record, all deterministic forensic checks return `REPRODUCED_CLEAN`.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC XML records and RFC 3161 cryptographic timestamping.
