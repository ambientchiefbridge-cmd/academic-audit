# Audit Report: Niraparib and abiraterone acetate plus prednisone for HRR-deficient metastatic castration-sensitive prostate cancer: a randomized phase 3 trial.

- Work ID: `clin-pmc12705445`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-03961-8`
- PMCID: `PMC12705445`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is the AMPLITUDE randomized phase 3 trial of niraparib with abiraterone acetate and prednisone, against abiraterone with prednisone, in metastatic castration-sensitive prostate cancer with homologous recombination repair gene alterations. The canonical source is the PMC JATS XML for PMC12705445, retrieved under SHA-256 `b29857f1ca4303dd1f76e4a863413f1f8420f84c4ea3850e78bca41f6068c0f8`. Five ClinicalTrials.gov API records were retrieved for the registrations cited in the text (NCT02677896, NCT03871816, NCT04493853, NCT04497844 and NCT04821622). The current AMPLITUDE record (NCT04497844) reports an actual enrollment of 696, which matches the 696 randomized in the paper. Archived registry versions were not retrieved. The supplementary material (Supplementary Tables 1a and 1b, Supplementary Figures) and the Extended Data tables 1 to 7, whose rows are not present in the cached XML, were not downloaded.

The automated screen found nine tables and no p values from a named test. The text reports efficacy as hazard ratios with 95% confidence intervals and log-rank p values. The stratified log-rank test cannot be recomputed from the printed summaries, so no p value was tested. The tables were read in full before any test was run. Table 1 (baseline characteristics, n = 348 and n = 348 for the intention-to-treat population, with a pain-score column of n = 346) and Table 2 (adverse events, n = 347 and n = 348) carry the counts. The text carries efficacy hazard ratios and the safety counts that cite the supplement.

## Audited Claims & Verbatim Quotes

The Results state that the BRCA subgroup hazard ratio for radiographic progression-free survival was 0.52 (95% confidence interval: 0.37 to 0.72), with the HRR effector subgroup at 0.57 and the intention-to-treat population at 0.63. Secondary results give hazard ratios of 0.44 and 0.50 for time to symptomatic progression, 0.75 and 0.79 for overall survival, 0.54 for time to subsequent therapy, 0.66 for second progression-free survival, 0.55 for duration of response and 0.50 for time to PSA progression. A post hoc analysis of patients without BRCA1 or BRCA2 alterations gives 0.81 for radiographic progression-free survival. The Results state that "Grade 3 or 4 adverse events were observed in 261 of 347 patients (75.2%) in the niraparib and abiraterone group and in 205 of 348 patients (58.9%) in the abiraterone group".

The Results also state that "Dose interruptions occurred in 232 patients (66.9%) in the niraparib and abiraterone group and in 147 patients (42.4%) in the abiraterone group". This is the one printed value that does not reproduce on the denominator used for the other abiraterone safety figures in the same paragraph.

## Deterministic Forensic Verification

Twenty-two checks were sealed. One is a `contingency` check that fails: the abiraterone dose-interruption percentage. Twenty-one are clean. Seven are `contingency` reconciliations of the Table 1 blocks (race, region, performance status, Gleason score, metastatic stage, metastatic disease volume and pain score), each checking that the counts sum to the header n and that every printed percentage reproduces. Four are `contingency` checks of the Table 2 columns (all grades and grade 3 or higher, for each arm), and ten are `table_ratio_and_subgroup` checks in the log-ratio midpoint mode for the hazard ratios listed in the audited claims. Two further hazard ratios (duration of response 0.55 and time to PSA progression 0.50) were also run through the same mode and returned REPRODUCED_CLEAN; they were not sealed because the limit is ten passing rows per check type. Rows run: 22 sealed plus 2 run only. Rows passed: 21 of 22 sealed, plus 2 of 2 run only. Rows failed: 1.

A hand pass covered every printed count and percentage in Tables 1 and 2 and in the safety, response and subsequent-therapy sentences of the text. Every percentage reproduces on the header n (348 or 346 for Table 1, 347 or 348 for Table 2) except the dose-interruption figure. The three count-percentage pairs that an automated screen flagged (261 of 347 at 75.2%, 96 patients at 27.6% and 36 patients at 10.3%) each reproduce on the arm's header denominator. For the abiraterone arm, 205 of 348 (58.9%), 96 (27.6%) and 36 (10.3%) reproduce on 348 and not on 347.

The Table 1 gene block (BRCA2, BRCA1 and other single gene alterations) sums to 322 for the niraparib arm and 316 for the abiraterone arm, against a header n of 348 each. The block has no unknown row and the footnote defers to Extended Data Table 1, which was not retrieved. The text's 387 BRCA1 or BRCA2 participants includes patients with more than one alteration. The shortfall is recorded and not sealed.

The text prints 387 BRCA1 or BRCA2 participants (56%) and 456 HRR effector participants (66%). Both reproduce on the 696 intention-to-treat denominator, at 55.6% and 65.5% before rounding. The text states that 196 abiraterone-group patients discontinued treatment and that 159 niraparib-group patients were no longer receiving trial treatment. These counts are quoted from the source and were not recomputed, because the source gives no denominators for them in the same sentence.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed failure, 147 divided by 348 is 42.24 percent, which prints as 42.2. For 42.4 to print on that denominator, the count would have to lie between 147.4 and 147.7, so no whole count reproduces the printed percentage on 348. The same percentage is reproduced exactly by 147 divided by 347 (42.36 percent), so the printed value matches the niraparib arm's denominator, not the abiraterone arm's. The discrepancy is 0.16 percentage points, which is above the half-unit rounding tolerance of 0.05 at one decimal. A one-unit change in the denominator moves the percentage by 0.12 points, so the discrepancy is not a matter of the denominator being off by a few units.

For the ten sealed hazard ratios, the log-scale midpoint of each printed interval reproduces the printed ratio within the rounding of the printed limits. The least margin is the intention-to-treat overall survival ratio of 0.79 (0.59 to 1.04), whose implied log-midpoint is 0.783. The printed ratio requires a value between 0.785 and 0.795, and the feasible interval from the rounded limits reaches 0.7885, so the two are compatible.

## Falsification Checks & Alternative Explanations

The first alternative for the failure is that the dose-interruption figures use a different safety population. The text cites Supplementary Table 1b for these figures, which was not downloaded, so this cannot be excluded from the source alone. The same paragraph, however, gives abiraterone-arm figures on 348: 205 of 348 prints as 58.9 percent (348 gives 58.91; 347 gives 59.08), 96 patients prints as 27.6 percent (348 gives 27.59; 347 gives 27.67), and 36 patients prints as 10.3 percent (348 gives 10.34; 347 gives 10.37). A denominator of 347 is therefore ruled out for the abiraterone arm by the same paragraph, and the alternative does not excuse the failure. It is recorded here as a reason, and the failure is sealed.

The second alternative is a transposed or mistyped count. No whole count over 348 gives 42.4 percent, so a count correction alone cannot reconcile the printed percentage with that denominator.

The third alternative is a rounding convention. Half-up and half-even rounding differ only at exact halves, and the gap here is 0.16 points, so no convention reproduces 42.4 on 348.

For the Table 1 blocks, the counts sum exactly to the header n in each block, and each printed percentage reproduces on that n. The pain-score block uses 348 for the niraparib arm and 346 for the abiraterone arm, as printed in the column header, and reconciles on both. No alternative denominator was needed for any other Table 1 row.

For Table 2, each percentage reproduces on the column header n. Rows overlap by design (a patient can have several adverse events), so no totals were summed. The footnote counts a patient once per event and counts a missing grade in the total column, which is consistent with the printed values.

The hazard-ratio checks used only printed ratios and limits. The log-rank p values are not tested. The paper names the stratified log-rank test, and the Cox Wald p values implied by the intervals are a different test, so they are not a benign alternative to the printed p values.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one sealed defect. The defect is a single safety percentage, is recorded with its tier, and does not bear on the efficacy results. The clean checks cover only the printed counts, percentages and intervals. Survival p values, the Extended Data tables, the supplementary tables, and the archived registry versions were not available. The text's dose-reduction and dose-interruption figures cite the supplement, so their denominators could not be confirmed from the main paper. The Table 1 gene block is unsealed because its rows sum to less than the header n and the paper does not print an unknown row for it. The verdict does not evaluate the trial design, the choice of endpoints, the statistical analysis plan, or the clinical interpretation.
