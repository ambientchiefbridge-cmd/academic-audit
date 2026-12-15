# Audit Report: clin-pmc8811484

## Plain-language summary

This audit evaluated quantitative reporting and protocol alignment in the meta-analysis of primary results from two STAMPEDE phase 3 comparisons of abiraterone acetate and prednisolone with or without enzalutamide for high-risk non-metastatic prostate cancer (DOI 10.1016/S0140-6736(21)02437-5, PMC8811484). Deterministic checks confirmed two baseline Table 1 contingency and percentage reporting errors in the abiraterone-comparison arms, while the primary metastasis-free survival hazard ratio, secondary overall survival hazard ratio, and disclosed trial registration amendment reproduced cleanly.

## Target Work & Canonical Source Anchors

Between Nov 15, 2011, and March 31, 2016, 1974 non-metastatic high-risk patients were randomly assigned across two STAMPEDE comparisons: abiraterone plus prednisolone (n=459) vs control (n=455), and abiraterone plus prednisolone and enzalutamide (n=527) vs control (n=533). We audited the Europe PMC JATS XML full text and ClinicalTrials.gov record NCT00268476 (concurrently ISRCTN78818544). Verification covered Table 1 baseline contingency totals and percentages, Table 2 toxicity text, primary metastasis-free survival and overall survival Cox hazard ratio symmetry, and registration alignment.

## Audited Claims & Verbatim Quotes

In Table 1, T stage at randomisation across the four arms lists T0-T2 as 39 (9%), 30 (6%), 30 (7%), 26 (5%); T3-T4 as 41 (90%), 496 (93%), 423 (92%), 493 (94%); and TX as 5 (1%), 7 (1%), 6 (1%), 8 (2%). In the same table, WHO performance status lists status 0 as 375 (82%), 435 (82%), 370 (71%), 429 (81%) and status 1-2 as 80 (17%), 98 (18%), 89 (19%), 98 (19%). Primary metastasis-free survival is reported as HR 0.53 (95% CI 0.44 to 0.64; p<0.0001) and overall survival as HR 0.60 (95% CI 0.48 to 0.73; p<0.0001). Additional minor percentage discrepancies appear outside Table 1: the Abstract states 298 of 513 (58%) grade 3 or higher adverse events in the enzalutamide-combination group (exact 58.09%), whereas Results text prints 57%; hypertension in the combined control groups is printed as 153 [5%] of 988 (exact 15.49%, 15%); and grade 3 alanine aminotransferase increases in abiraterone-only patients are printed as 25 [6%] of 451 (exact 5.54%, rounding to 6% in text vs 5% in Table 2).

## Deterministic Forensic Verification

1. Table 1 T-stage contingency check confirmed a margin and percentage error: in column 1 (abiraterone control, n=455), the counts sum to 39 + 41 + 5 = 85 rather than 455 (deficit of 370 patients), and 41 of 455 equals 9.01% rather than the printed 90%. Only a single-digit typographical omission of 411 for 41 reconciles both the column sum (39 + 411 + 5 = 455) and the percentage (411/455 = 90.33%, rounding to 90%).
2. Table 1 WHO performance status contingency check confirmed two percentage errors: in column 3 (abiraterone group, n=459), 370 of 459 equals 80.61% (rounds to 81%), yet 71% is printed alongside 89 of 459 (19%), causing column percentages to sum to 90%; in column 1 (n=455), 80 of 455 equals 17.58% (rounds to 18%), yet 17% is printed alongside 375 of 455 (82%).
3. Primary metastasis-free survival Cox HR check (0.53, 95% CI 0.44 to 0.64, p<0.0001): implied log-scale midpoint is 0.531 (asymmetry z 0.013, implied Wald p=3.1e-11), reproducing cleanly.
4. Overall survival Cox HR check (0.60, 95% CI 0.48 to 0.73, p<0.0001): implied log-scale midpoint is 0.592 (asymmetry z 0.126, implied Wald p=1.8e-06), reproducing cleanly.
5. Registry check against NCT00268476: the paper explicitly discloses the Trial Steering Committee-approved switch to metastasis-free survival for the non-metastatic sub-cohort (1974 of 11 992 total STAMPEDE patients).

## Counterfactual Mechanism & Sensitivity Analysis

If Table 1 T3-T4 in column 1 (abiraterone control, n=455) had been printed as 411 instead of 41, the column sum would equal 39 + 411 + 5 = 455 and 411/455 = 90.33% would round to 90%, reconciling both anomalies simultaneously. Similarly, printing 81% instead of 71% for 370/459 (80.61%) in column 3 WHO performance status 0 and 18% instead of 17% for 80/455 (17.58%) in column 1 restores exact 100% column sums while leaving covariate balance unchanged.

## Falsification Checks & Alternative Explanations

Table 1 footnotes state that data are n (%) or n unless otherwise indicated and list no subgroup exclusions for T stage or WHO performance status, ruling out missing denominators as the cause of 39+41+5=85. For primary metastasis-free survival (HR 0.53) and overall survival (HR 0.60), Cox hazard ratios reproduce symmetrically on the log scale, and Trial Steering Committee approval for the M0 primary endpoint switch is explicitly disclosed.

## Limitations & Scope of Verdict

The trial's clinical efficacy conclusions remain arithmetically supported by the checked Cox regression intervals: both metastasis-free survival (HR 0.53, 95% CI 0.44 to 0.64, p<0.0001) and overall survival (HR 0.60, 95% CI 0.48 to 0.73, p<0.0001) pass log-scale symmetry and Wald p-value checks cleanly. Table 1 footnotes confirm no subgroup exclusions in baseline characteristics, showing that 41 for 411 and 71% for 81% are isolated baseline reporting errors that leave survival estimates unaffected.

## Mechanism diagram

![Mechanism diagram](diagrams/mechanism.svg)
