# Audit Report: Adjuvant nivolumab and relatlimab in stage III/IV melanoma: the randomized phase 3 RELATIVITY-098 trial.

- Work ID: `clin-pmc12705465`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-04032-8`
- PMCID: `PMC12705465`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12705465` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12705465&retmode=xml` (SHA-256: `0dea90144f86e3fdbc59c96bb31fd11363530eba1e193d00e80314d3556cdf84`)
- `ctgov_nct03470922` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03470922` (SHA-256: `79cc129343f983b5392f1a1d8c1360b6e6c12fa85bfe91c462a26d78051459b7`)
- `ctgov_nct05002569` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05002569` (SHA-256: `d64cf15c3a84032dc5e61386fd198f265c701bc24956d549fe624734c19a33f4`)

The target is the primary report of the RELATIVITY-098 phase 3 trial, published in 2025. The trial randomized 1,093 patients with completely resected stage III or IV melanoma to a fixed-dose combination of nivolumab 480 mg with relatlimab 160 mg (547 patients) or to nivolumab 480 mg alone (546 patients). The safety populations were 543 and 545 patients. The primary endpoint was investigator-assessed recurrence-free survival (RFS). The audit used the PMC JATS full text as the canonical source. The two ClinicalTrials.gov records in the cache (NCT03470922 and NCT05002569) were not compared with the publication in this audit. The Extended Data tables and the supplementary files were not downloaded, so their bodies were not tested.

## Audited Claims & Verbatim Quotes

The audit tested the following printed claims. Each quote is taken from the cached JATS text.

1. Primary result, Results (Efficacy) and Abstract: the RFS hazard ratio is printed as 1.01 with a 95% confidence interval of 0.83–1.22 and P = 0.928.
2. Table 1 (baseline) gives counts and percentages in eight blocks. The sex block reads "Male 327 (59.8) 315 (57.7)" and the other blocks follow the same pattern.
3. Table 2 (safety summary) gives any-grade and grade 3 or 4 counts for each adverse-event row, for example "Any adverse event, n (%) 522 (96.1) 155 (28.5) 520 (95.4) 100 (18.3)".
4. Results (Efficacy) states the recurrence events as "36.7% ( n = 201) and 37.7% ( n = 206)".
5. Results (Patients) states the study discontinuations as "96 patients (17.7%)" in the combination arm and "78 patients (14.3%)" in the nivolumab arm, with deaths as the main reason.
6. Results (Efficacy) gives hazard ratios of 1.24 (0.90–1.72) for overall survival, which was not tested for significance, and 1.07 (0.84–1.36) for distant metastasis-free survival.

## Deterministic Forensic Verification

Fourteen checks were sealed, all with the verdict REPRODUCED_CLEAN. Eleven are contingency checks on printed counts and percentages. Three are log-scale confidence-interval checks on hazard ratios, one of which also tests a printed P value. The contingency checks recompute 117 printed percentages: 51 in Table 1, 64 in Table 2 and 2 in the recurrence-event sentence. Every one reproduces at one decimal under half-up rounding, and every column total in the eight Table 1 blocks equals the printed column N (547 for the combination arm, 546 for the nivolumab arm).

Derived values, computed by the audit from printed counts and denominators, include 327 / 547 = 59.78% (printed 59.8) and 315 / 546 = 57.69% (printed 57.7). The following printed percentages sit within 0.01 point of a rounding boundary and were still reproduced: 32 / 547 = 5.850% (printed 5.9), 454 / 546 = 83.150% (printed 83.2), 96 / 547 = 17.550% (printed 17.6, PD-L1 block), 352 / 547 = 64.351% (printed 64.4), 155 / 543 = 28.545% (printed 28.5), 483 / 543 = 88.950% (printed 89.0), 201 / 547 = 36.746% (printed 36.7) and 41 / 543 = 7.551% (printed 7.6).

The three hazard-ratio checks use the log-scale midpoint of the printed bounds. For RFS, the midpoint is exp((ln 0.83 + ln 1.22) / 2) = 1.0063, which rounds to 1.01. The implied standard error of ln(HR) is 0.0983 (derived from the bounds, 1.96 as the normal critical value). For overall survival, the midpoint is 1.2442, which rounds to 1.24. For distant metastasis-free survival, the midpoint is 1.0688, which rounds to 1.07.

The printed RFS P value of 0.928 is compared with the Wald P value from the printed hazard ratio and bounds. The Wald P value is 0.919 at HR = 1.01. A P of 0.928 corresponds to HR = 1.0089, which also rounds to 1.01. The gap is therefore inside the rounding of the printed hazard ratio (1.005 to 1.015), and no kernel check fails on it.

Items the audit did not seal, with the reason:
- Table 1, BRAF status. The mutant and wild-type rows sum to 415 of 547 in the combination arm and 417 of 546 in the nivolumab arm. No unknown or not-reported row is printed, and no block total is given. The four printed percentages (40.2, 35.6, 39.7, 36.6) reproduce on the column N. The shortfall is not sealed.
- Results (Patients), discontinuation sentence. The arm 2 figures reproduce on 546 or 545. The arm 1 figures do not reproduce on the randomized N of 547: 96 / 547 = 17.550% (printed 17.7%) and 72 / 547 = 13.163% (printed 13.3%). They reproduce on 543, the safety population: 96 / 543 = 17.7% and 72 / 543 = 13.3%. The arm 2 figures also reproduce on its safety population: 78 / 545 = 14.3% and 59 / 545 = 10.8%. The paper prints both safety populations and does not say that this sentence uses them, so the item is listed without a verdict.
- Table 2, treatment-related deaths. The row prints one value per arm under a two-column header. The column each value belongs to is not identifiable from the cached text, so the row was not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the denominators the audit used for each block. The percentages in Table 1 and Table 2 reproduce only on the randomized N (547 and 546) and the safety N (543 and 545), respectively. On the safety N, the Table 1 percentages would not reproduce: 327 / 543 = 60.2% (printed 59.8%) and 315 / 545 = 57.8% (printed 57.7%). On the randomized N, the Table 2 percentages would not reproduce: 155 / 547 = 28.3% (printed 28.5%) and 483 / 547 = 88.3% (printed 89.0%). The table denominators are therefore different by design, and each table's own N is the one that reproduces.

For the discontinuation sentence, the two candidate denominators give different values for the arm 1 figures. The gap between them is 0.1 point in each case (17.6% against 17.7%, and 13.2% against 13.3%). The safety population fits all four values, and the sentence does not name it, which is why the item is unsealed.

For the BRAF block, closing the shortfall would need 132 unlisted patients in the combination arm (547 minus 415) and 129 in the nivolumab arm (546 minus 417). The paper prints no such category, so the audit does not infer one.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for each finding-like candidate. The randomized N reproduces the recurrence-event percentages (36.7% and 37.7%), and the safety N does not (201 / 543 = 37.0%; 206 / 545 = 37.8%). The safety N reproduces the adverse-event percentages in Table 2, consistent with the methods statement that safety was assessed in all patients who received at least one dose of study drug.

Methods quoted for the hazard-ratio checks state that hazard ratios and confidence intervals were estimated with a stratified Cox proportional hazards model and that RFS was compared with a two-sided log-rank test. The audit did not recompute the P values from event counts: the 427 RFS events are not split by arm in the main text, and the printed 201 and 206 are recurrence events only, not all events. The P value of 0.928 is therefore tested only through its consistency with the printed hazard ratio and bounds.

No benign alternative (a different test, correction or averaging scheme) was needed for any sealed check, because every sealed check reproduces without one. The biomarker analyses in the paper use no adjustment for multiple comparisons, as the paper states; they contain no printed count, percentage or interval that the audit could recompute, so they were not tested.

## Limitations & Scope of Verdict

The verdict covers the rows and statements that could be recomputed from the printed tables and text of the cached JATS file. The Extended Data tables, the supplementary protocol and statistical analysis plan, and the Figure 1 and Figure 2 images were not downloaded or read, so their contents are outside this audit. Individual-level records were not available, so the P values of the hazard ratios and the event counts by arm could not be recomputed. The RELATIVITY-047 figures quoted in the Discussion come from a separate publication that was not retrieved and are not tested here.

Rows run: 117 printed percentages in 11 contingency checks; 3 hazard-ratio interval checks; 8 Table 1 count-sum reconciliations, all passing. Checks sealed: 14. Checks sealed as findings: 0. Items listed without a verdict: the BRAF block, the discontinuation sentence (four values), and the Table 2 death row. The verdict REPRODUCED_CLEAN applies to the sealed checks only.
