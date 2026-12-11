# Audit Report: Nivolumab plus ipilimumab for chemotherapy-refractory metastatic castration-resistant prostate cancer: results from the randomized portion of the phase 2 CheckMate 650 trial.

- Work ID: `clin-pmc13369907`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-026-72242-w`
- PMCID: `PMC13369907`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is the randomized portion of the open-label, multicohort phase 2 CheckMate 650 trial, registered as NCT02985957 and reported in Nature Communications in 2026. Two canonical sources were used, both listed in `source_snapshot.json` with SHA-256 hashes: the PMC JATS full text (`pmc_pmc13369907`) and the ClinicalTrials.gov JSON record (`ctgov_nct02985957`).

The abstract reports randomization in a 2:2:1:2 ratio to four arms: nivolumab 3 mg/kg plus ipilimumab 1 mg/kg (n = 73), nivolumab 1 mg/kg plus ipilimumab 3 mg/kg (n = 74), ipilimumab 3 mg/kg monotherapy (n = 38), and cabazitaxel (n = 74). The paper states that this portion was not designed for statistical comparison between cohorts, so the audit checks arithmetic consistency of the printed tables and does not test between-arm inference. The ClinicalTrials.gov record shows an actual enrollment of 351 and a completed overall status. The publication timeline in the JATS metadata lists receipt on 2025-07-25, acceptance on 2026-04-08, and publication on 2026-05-08.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four printed claims were audited. First, the objective response rates by arm (9.3%, 19.5%, 4.5%, and 12.2%) and their 95% confidence intervals, reported in Table 1 and in the abstract. Second, the disease control rates by arm (46.5%, 51.2%, 45.5%, and 73.2%) in Table 1. Third, the treatment-related adverse event rates in Table 3, both for any grade (75.3%, 79.5%, 71.1%, and 80.6%) and for grade 3 or higher (28.8%, 30.1%, 18.4%, and 34.7%). Fourth, the statement that the primary endpoints were objective response rate and radiographic progression-free survival.

The verbatim anchors, each produced by `desk.py quote` and verified against the canonical JATS text, are as follows. Table 1 reads "Objective response rate, n (%) d 4 (9.3) 8 (19.5) 1 (4.5) 5 (12.2) 95% CI 2.6-22.1 8.8-34.9 0.1-22.8 4.1-26.2". Table 3 reads "Any event 55 (75.3) 21 (28.8) 58 (79.5) 22 (30.1) 27 (71.1) 7 (18.4) 58 (80.6) 25 (34.7)". The abstract reads "Primary endpoints were objective response rate and radiographic progression-free survival". The methods read "ORRs, PSA responses, and corresponding 95% CIs were calculated using the Clopper and Pearson method". The registration sentence reads "first registered with ClinicalTrials.gov on 22 November 2016".

## Deterministic Forensic Verification

Four kernel checks were run, each claiming REPRODUCED_CLEAN.

Check chk-1 is a contingency check on objective response counts. The table rows are arms with responders and non-responders: N3I1 4 and 39, N1I3 8 and 33, ipilimumab monotherapy 1 and 21, and cabazitaxel 5 and 36. The row totals are the printed evaluable counts 43, 41, 22, and 41. Eight reported percentages were supplied, four for objective response and four for disease control, each at one decimal.

Check chk-2 is a contingency check on any-grade treatment-related adverse events. The rows are 55 of 73, 58 of 73, 27 of 38, and 58 of 72, using the Table 3 denominators.

Check chk-3 is a contingency check on grade 3 or higher treatment-related adverse events, with rows 21 of 73, 22 of 73, 7 of 38, and 25 of 72.

Check chk-4 is a registry comparison using `registry_diff`. The published primary outcomes (objective response rate and radiographic progression-free survival) were compared with the registered primary measures for cohorts B and C and for cohort D. No enrollment comparison was passed to the kernel, for the reason given under the falsification section.

Values are labeled by source. Printed values are the counts, percentages, confidence intervals, sample sizes, and registry fields that appear verbatim in the paper or the ClinicalTrials.gov record. Derived values are computed by this audit: the non-responder counts (evaluable minus responders), the exact percentages, the Clopper-Pearson 95% intervals recomputed with the beta-quantile method, the disease-control totals (complete response plus partial response plus stable disease, which gives 20, 21, 10, and 30), the best-overall-response sums (which equal 43, 41, 22, and 41), and the counts of responders listed patient by patient in Table 2 (4 for the N3I1 cohort, 1 complete response and 3 partial responses; 8 for the N1I3 cohort, 2 complete responses and 6 partial responses). No value was read off a figure image. Figures were not used as a numeric source.

Each printed one-decimal percentage was tested against its exact value. The exact values are 9.302, 19.512, 4.545, and 12.195 for objective response, and each printed value lies within half a unit of the last decimal of its exact value. The same holds for all eight percentages in chk-1, all four in chk-2, and all four in chk-3. Recomputed Clopper-Pearson intervals agree with every printed interval at one decimal. For objective response the recomputed intervals are 2.59 to 22.14, 8.82 to 34.87, 0.12 to 22.84, and 4.08 to 26.20, against printed 2.6 to 22.1, 8.8 to 34.9, 0.1 to 22.8, and 4.1 to 26.2. The PSA response intervals and disease-control intervals also reproduce at one decimal. These interval checks are reported as derived results and are not counted as kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism check asks which counts would have to change for a printed value to move outside its rounding window. In the N3I1 arm, changing one responder count moves the objective response rate by 2.33 percentage points (100/43). If the N3I1 arm had 5 responders instead of 4, the rate would be 11.63% and would not match the printed 9.3%. A single-count change moves the rate by 2.44 points in the N1I3 arm and by 4.55 points in the ipilimumab monotherapy arm, where the denominator is 22. For the Table 3 rows, one count moves the percentage by 1.37 points in the 73-patient arms, 2.63 points in the 38-patient ipilimumab arm, and 1.39 points in the 72-patient cabazitaxel arm. The printed percentages therefore fix each count to a single integer in every arm.

The denominator choice is also tested. The abstract's randomized counts for the N1I3 and cabazitaxel arms are 74 and 74. Using 74 as the denominator in Table 3 would give 78.38% for any-grade events in the N1I3 arm (58 of 74), against a printed 79.5%, and 33.78% for grade 3 or higher events in the cabazitaxel arm (25 of 74), against a printed 34.7%. The printed percentages match the Table 3 denominators of 73 and 72 instead.

## Falsification Checks & Alternative Explanations

Three alternatives were considered. The first is a denominator mismatch between the abstract and Table 3. The abstract gives n = 74 for the N1I3 and cabazitaxel arms, while Table 3 gives N = 73 and N = 72 and is titled as covering all treated patients. The printed percentages match the Table 3 denominators, so the mismatch is consistent with the abstract reporting randomized counts and Table 3 reporting treated counts. This is noted and was not counted.

The second is a sample-size difference between the registry and the analysis. The ClinicalTrials.gov record lists an actual enrollment of 351, while the randomized analysis arms sum to 259 in the abstract (ratio 0.738). The registry also lists a cohort D primary measure, which the randomized-portion paper does not analyze. The paper states its scope as the randomized portion, so the enrollment difference is treated as a scope difference. No enrollment comparison was passed to `registry_diff` for this reason, and the difference was not counted.

The third is a registry timing note. The ClinicalTrials.gov record lists a primary completion date of 2022-04-05 and a last update on 2025-12-22, which is 1357 days after primary completion. This is a record-keeping fact and was not counted as a registration defect. The registration was first posted on 2016-12-07, before the listed start date of 2017-03-26, and the paper's methods state the registration date of 22 November 2016.

The kernel results are consistent with the printed values on every check. No alternative explanation was found that would change a verdict.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed tables, printed percentages, printed confidence intervals, and the primary-endpoint wording against the registry. It does not assess whether the trial design supports the conclusions, whether the post hoc biomarker analysis is valid, or whether the immune-niche signature is reproducible. The paper reports rPFS, OS, and PSA kinetics from Kaplan-Meier curves and waterfall plots; these were not recomputed because the curves and row-level trial records were not available in the audit cache. Supplementary Tables 8 and 9 and Supplementary Figure 1 were not used. The Zenodo source-data deposit linked in the metadata was not retrieved. Figure images were not examined. The registry comparison is a lexical overlap check on outcome names and does not verify endpoint definitions. The verdict applies to the state of the canonical JATS full text and ClinicalTrials.gov record captured in `source_snapshot.json` on the retrieval date recorded there.
