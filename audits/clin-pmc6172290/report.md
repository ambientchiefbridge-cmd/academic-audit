# Audit Report: Single dose moxidectin versus ivermectin for Onchocerca volvulus infection in Ghana, Liberia, and the Democratic Republic of the Congo: a randomised, controlled, double-blind phase 3 trial

- Work ID: `clin-pmc6172290`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)32844-1`
- PMCID: `PMC6172290`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is Opoku et al. (2018), a randomised, double-blind, ivermectin-controlled phase 3 superiority trial in four onchocerciasis-endemic sites across Ghana, Liberia, and the Democratic Republic of the Congo published in The Lancet (DOI 10.1016/s0140-6736(17)32844-1). The canonical sources are the JATS XML full text (`pmc_pmc6172290`) and the ClinicalTrials.gov registry record NCT00790998 (`ctgov_nct00790998`), both pinned with SHA-256 checksums in `source_snapshot.json`.

A total of 1499 volunteers were enrolled and allocated (998 moxidectin, 501 ivermectin); 1472 received treatment (978 moxidectin, 494 ivermectin), and 1427 (947 moxidectin, 480 ivermectin) were included in the modified intention-to-treat primary efficacy analysis at 12 months. The primary endpoint was skin microfilariae density (SmfD) 12 months post-treatment. The JATS XML contains two tables (Table 1 and Table 2) and three figures.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run on Table 1 baseline sex and study-site counts, age-stratified baseline SmfD weighted means and standard deviations in both arms, and ClinicalTrials.gov registration NCT00790998. Table 1 prints "Total participants 978 494 Participants in Nord Kivu, DR Congo 305 155 Participants in Nord Ituri, DR Congo 315 157 Participants in Lofa, Liberia 200 99 Participants in Nkwanta, Ghana 158 83" and "Sex * Males 626 (64%) 315 (64%) Females 352 (36%) 179 (36%)". Baseline SmfD is printed across all participants (38.8 [30.5] and 41.2 [31.3]), >=18-year-olds (39.4 [31.0] and 41.9 [31.7]), and 12-17-year-olds (29.2 [17.7] and 27.0 [15.3]). Registration is anchored via "This study is registered with ClinicalTrials.gov , number NCT00790998 ."

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (contingency): Sex counts sum to 978 (626 males, 352 females) and 494 (315 males, 179 females) out of 1472 treated participants, and all four percentages (64%, 36%, 64%, 36%) match exact rounding. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-site-totals` (contingency): Counts across the four sites sum exactly to 305 + 315 + 200 + 158 = 978 in moxidectin and 155 + 157 + 99 + 83 = 494 in ivermectin. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-smfd-mox-anova` (table_ratio_and_subgroup): Splitting moxidectin (n=978) into 55 adolescents (mean 29.2, SD 17.7) and 923 adults (mean 39.4, SD 31.0) produces weighted mean 38.826 (printed 38.8) and ANOVA pooled SD bounds [30.440, 30.543], matching 30.5. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-smfd-iver-anova` (table_ratio_and_subgroup): Splitting ivermectin (n=494) into 24 adolescents (mean 27.0, SD 15.3) and 470 adults (mean 41.9, SD 31.7) produces weighted mean 41.176 (printed 41.2) and ANOVA pooled SD bounds [31.208, 31.311], matching 31.3. Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct00790998` (registry_diff): NCT00790998 registers primary outcome "skin microfilaria density (mf/mg)" at "12 months" and actual enrollment 1497 against 1427 mITT analyzed (ratio 0.9532). Submission on 2008-11-13 preceded the 2009-04 start date by 139 days. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 baseline SmfD subgroup conservation tests exact arithmetic identity across all 1472 treated participants without any missing observations. Both weighted means and both ANOVA within-plus-between pooled standard deviations fall squarely inside the single-decimal rounding bounds of the published summary statistics.

## Falsification Checks & Alternative Explanations

We scanned all percentages across Table 1, Table 2, and the Results text. Three secondary proportions showed a 1-percentage-point difference from direct 0-decimal rounding: (a) Results undetectable SmfD from month 1 to month 12 in ivermectin: 7/478 = 1.464% printed as 2%; (b) Table 2 grade 2 unrelated adverse events in moxidectin: 611/978 = 62.474% printed as 63%; (c) Table 2 grade 1 laboratory Mazzotti reactions in moxidectin adolescents: 14/55 = 25.455% printed as 26%. All three lie in [X.45%, X.50%), which round to X.5% at one decimal place and then to X+1% when rounded half-up to zero decimal places. By contrast, all Table 2 proportions in [X.40%, X.45%) — 17/494 (3.441% -> 3%), 63/978 (6.442% -> 6%), 7/494 (1.417% -> 1%), and 91/494 (18.421% -> 18%) — rounded down to X%. This exact partition at X.45% confirms benign two-stage display rounding rather than numerical error; these three cells are recorded as observed but not counted.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the five verified checks on Table 1 counts, age-stratified SmfD conservation, and NCT00790998 alignment. Mixed-effects geometric mean models for month 12 SmfD could not be re-estimated without participant-level skin-snip data, and supplementary appendix tables were outside the source snapshot.
