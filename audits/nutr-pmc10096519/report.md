# Forensic Audit Report: nutr-pmc10096519

## Target Work & Canonical Source Anchors

This audit examines "The Association between Caffeine Intake and the Colonic Mucosa-Associated Gut Microbiota in Humans-A Preliminary Investigation" by Annie Dai, Kristi Hoffman, Anthony A. Xu, Shawn Gurwara, Donna L. White, Fasiha Kanwal, Albert Jang (ORCID 0000-0002-0461-6174), Hashem B. El-Serag, Joseph F. Petrosino, and Li Jiao (ORCID 0000-0002-0237-0262), published in Nutrients (volume 15, issue 7, article 1747, 2023, DOI 10.3390/nu15071747, PMCID PMC10096519, PMID 37049587). JATS XML records Yoshitaka Hashimoto as Academic Editor inside contrib-group[2], separate from the ten authors in contrib-group[1]. Editorial history stamps list received 2023-03-01, revised 2023-03-29, accepted 2023-03-29, and epub 2023-04-03 (28-day turnaround). No ClinicalTrials.gov NCT registration is cited.

Two SHA-256-pinned public sources anchor every numerical check. The primary JATS XML from Europe PMC / NCBI E-utilities (pmc_pmc10096519) has SHA-256 33db29d4ed65acc5052827122b21fd15dca016ba260669f5e85e74f63fcdcba7. The supplemental archive on PMC Open Data S3 (supp_s001_zip, https://pmc-oa-opendata.s3.amazonaws.com/PMC10096519.1/nutrients-15-01747-s001.zip, 138,305 bytes) has SHA-256 5b4dae6dae919661bd1fc82c9faf221ee3b0f95d0365fb0c2dbd7e29fe33512a and contains nutrients-2284706-supplementary.pdf (2 pages: Supplemental Table S1 and Supplemental Figure S1). Web searches located no PubPeer threads, retractions, or corrections for 10.3390/nu15071747. All 57 cited references carry PMIDs, and PubMed E-utilities flagged zero retracted citations.

The repository priority graph links this paper via same-journal context (Nutrients) to clin-pmc13468415 and catalogs two related works (nutr-pmc6470629 and educ-pmc4909336) from overlapping authors or teams. Prior audit history informs screening priorities without altering the standalone deterministic checks reported below.

## Audited Claims & Verbatim Quotes

Table 1 reports baseline participant characteristics stratified at the median caffeine intake (n = 17 low, n = 17 high, total N = 34) under the column header "Characteristics Mean ± Standard Deviation or n (%)". Verbatim rows include:

- Caffeine (mg): "39.2 ± 6.4 | 138.9 ± 13.9 | <0.0001"
- Age (years): "61.7 ± 1.3 | 62.2 ± 1.5 | 0.78"
- Body mass index (kg/m 2 ): "32.6 ± 1.5 | 35.2 ± 1.6 | 0.25"
- HEI score 1: "60.5 (±2.0) | 61.4 (±2.4) | 0.77"
- Daily total calorie intake (kcal): "2039 (±557) | 1748 (±813) | 0.23"
- Vitamin B2 (mg/1000 kcal/day): "0.89 (±0.20) | 1.28 (± 0.30) | 0.0001"
- Vitamin B6 (mg/1000 kcal/day): "0.82 (±0.16) | 1.02 (± 0.34) | 0.02"
- Hypertension, yes, n (%): "12 (70.6%) | 13 (76.5%) | 1.00"
- Diabetes, yes, n (%): "8 (47.1%) | 9 (52.9%) | 1.00"

Supplemental Table S1 reports the identical 34 participants grouped by coffee intake (<2 cups n = 17, 2 cups n = 9, >=3 cups n = 8) under the header "Mean ± standard deviation or n (%)". Extracted text prints Caffeine as 44.7 ± 33.6, 106.3 ± 41.0, and 163.8 ± 71.4 mg. Age is 61.4 ± 5.16, 64.2 ± 4.38, and 60.7 ± 7.35 years. BMI is 33.6 ± 6.32, 36.4 ± 7.23, and 31.9 (5.54) kg/m2. HEI score is 59.8 (±9.22), 61.8 (±9.65), and 62.4 (±8.41). Calories are 1839 (±605), 1632 (±644), and 2301 (±853) kcal. Vitamin B2 is 0.89 (±0.21), 1.20 (±0.22), and 1.34 (±0.37) mg/1000kcal/day. Vitamin B6 is 1.48 (±0.50), 1.66 (±0.71), and 2.22 (±0.90) mg/1000kcal/day.

Section 2.6 states: "For bacteria with a relative abundance >1% that differed significantly (q < 0.05) by both caffeine and coffee intake, we used multivariable negative binomial regression models for panel data to examine the incidence rate ratio (IRR) and its 95% confidence interval (CI) of having non-zero bacterial count". Table 2 lists Erysipelatoclostridium with coffee q = 0.22 (relative abundance 1.42%, 1.79%, 0.19%) and Subdoligranulum with relative abundances below 1% in five of six cells (0.10%, 0.76%, 0.15%, 1.13%, 0.29%). Both genera appear in Table 3. Table 3 Model 1 for coffee and Alistipes prints "2.86 (1.37–5.97)".

![Cross-table comparison of pooled standard deviations and Vitamin B6 weighted means between Table 1 and Supplemental Table S1](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Eleven kernel checks ran against the pinned XML and S3 archive: five confirmed RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY discrepancies and six passed as REPRODUCED_CLEAN controls.

First, repro.py ran inside the isolated sandbox against blob_supp_s001_zip.zip (SHA-256 verified) to extract Supplemental Table S1 directly from nutrients-2284706-supplementary.pdf and compute exact N = 34 weighted means and ANOVA within-plus-between pooled standard deviations (chk_ctrl_repro_supp_s1, REPRODUCED_CLEAN). Every continuous variable mean except Vitamin B6 conserved across tables within rounding (caffeine 89.05 vs. 89.03 mg, age 61.95 vs. 61.98 years, BMI 33.90 vs. 33.94 kg/m2, HEI 60.95 vs. 60.94, calories 1893.5 vs. 1892.9 kcal, carbohydrates 113.5 vs. 113.5, protein 38.20 vs. 38.18, fat 42.20 vs. 42.21, Vitamin B2 1.085 vs. 1.078, Vitamin B12 2.480 vs. 2.479), and all ten categorical counts matched identically (men 33, non-Hispanic white 28, smoking 13/14/7, alcohol 9/10/15, hypertension 25, diabetes 17).

Second, four Table 1 rows labeled "Mean ± Standard Deviation" fail pooled SD conservation against Supplemental Table S1 for the same N = 34 cohort:

- BMI (chk_bmi_sd_vs_sem): feasible Table 1 pooled SD as SD is [1.9465, 2.0887], vs. Table S1 pooled SD 6.42 kg/m2.
- Age (chk_age_sd_vs_sem): feasible Table 1 pooled SD as SD is [1.3465, 1.4633], vs. Table S1 pooled SD 5.56 years.
- HEI score (chk_hei_sd_vs_sem): feasible Table 1 pooled SD as SD is [2.1635, 2.2815], vs. Table S1 pooled SD 8.95.
- Caffeine (chk_caffeine_sd_vs_sem): feasible Table 1 pooled SD as SD is [51.6502, 51.7686], vs. Table S1 pooled SD 66.97 mg.

Third, Vitamin B6 disagrees in both mean and pooled SD between Supplemental Table S1 and Table 1 (chk_vitb6_mean_sd_mismatch). Table S1 subgroups give weighted mean 1.702 and feasible pooled SD [0.7054, 0.7175] mg/1000 kcal/day, whereas Table 1 gives weighted mean 0.92 and pooled SD 0.28 mg/1000 kcal/day, a +0.782 mg/1000 kcal/day (+85%) gap.

Positive controls reproduced cleanly: calories pooled mean and SD (1893 vs. 1892.9, 702 vs. 702.0, chk_ctrl_t1_kcal_pooled), Vitamin B2 pooled mean and SD (1.08 vs. 1.078, 0.32 vs. 0.32, chk_ctrl_t1_vitb2_pooled), hypertension Fisher exact test (p = 1.00, chk_ctrl_t1_htn_fisher), diabetes Fisher exact test (p = 1.00, chk_ctrl_t1_dm_fisher), and Table 3 coffee-Alistipes IRR log-midpoint symmetry (2.86, 95% CI 1.37-5.97, chk_ctrl_t3_coffee_alistipes_irr). All 24 Table 3 IRR tuples passed off-bundle log-midpoint checks (maximum midpoint deviation 0.0113).

## Counterfactual Mechanism & Sensitivity Analysis

Multiplying the four discordant Table 1 spread values by sqrt(17) = 4.1231 brings every pooled SD into agreement with Supplemental Table S1: BMI 6.43 vs. 6.42 kg/m2, age 5.70 vs. 5.56 years, HEI 8.98 vs. 8.95, and caffeine 67.01 vs. 66.97 mg. Two-sample Student's t-tests confirm the same pattern. Treating Table 1 values as SDs yields p = 0.000027 for BMI (opposite to the printed p = 0.25), p = 0.307 for age (printed 0.78), and p = 0.244 for HEI (printed 0.77). Treating those four rows as SEMs yields p = 0.2446 for BMI, p = 0.803 for age, and p = 0.775 for HEI, matching the printed p-values. By contrast, all seven dietary rows in Table 1 match Table S1 SDs directly (calories 701.93 vs. 701.99, carbohydrates 20.56 vs. 20.52, protein 7.31 vs. 7.31, fat 7.13 vs. 7.13, Vitamin B2 0.32 vs. 0.32).

For Vitamin B6, multiplying each Table 1 energy-adjusted mean by its group's mean calorie intake per 1000 kcal yields 0.82 * 2.039 = 1.67 mg/day (low caffeine) and 1.02 * 1.748 = 1.78 mg/day (high caffeine), averaging 1.73 mg/day. That unadjusted estimate matches Table S1's weighted mean of 1.702 mg/1000 kcal/day, consistent with raw mg/day values being printed under an energy-adjusted header in Supplemental Table S1.

## Falsification Checks & Alternative Explanations

We tested whether missing observations, distinct subcohorts, or statistical transformations could explain the discrepancies. Exact equality of N = 34 and all ten categorical cell sums rules out subcohort mismatch or omitted subjects. Exact conservation of six dietary row SDs (calories, carbohydrates, protein, fat, Vitamin B2, and near-matching Vitamin B12 at 0.76 vs. 0.86) rules out a table-wide label swap and isolates the SEM mixture to the first four demographic and lifestyle rows (Caffeine, Age, BMI, HEI).

Vitamin B12 in Table 1 (2.20 +/- 0.23 vs. 2.76 +/- 0.98, printed p = 0.06) initially shows p = 0.0285 under an untrimmed equal-variance t-test, but variance ratio F = 18.16 (p = 5.1e-7) indicates strong skewness. Under a log-transformed t-test, p = 0.0564 (Welch log-t p = 0.0625), reconciling cleanly with p = 0.06. For Table 1 Vitamin B6, the equal-variance t-test rounding envelope is [0.0254, 0.0488] versus printed p = 0.02, a minor boundary gap left out of the confirmed defect list. Table 1 categorical Fisher exact tests all matched (men 1.00, non-Hispanic white 1.00, smoking 0.5528 vs. 0.55, alcohol 0.6790 vs. 0.68, hypertension 1.00, diabetes 1.00).

## Limitations & Scope of Verdict

These findings are classified as tier2_table_arithmetic and does_not_affect_headline. The Table 1 BMI p-value (0.25) corresponds accurately to the true SEM, and the core Table 2 and Table 3 microbiome regression estimates are unaffected. Raw 16S rRNA sequences and individual-level dietary covariates are unavailable ("Data available on request due to local policy on privacy"), so alpha diversity, beta diversity, negative binomial models, and the Vitamin B6 confounder adjustment noted in Results could not be refitted.

Three methodological observations lie outside the eleven kernel checks and are documented here without inflating the defect count. First, Table 2 reports coffee q = 0.22 for Erysipelatoclostridium and <1% abundance in five of six Subdoligranulum cells despite Section 2.6 limiting Table 3 modeling to taxa with >1% abundance and q < 0.05 for both exposures. Second, Table 3 footnote 1 lists diabetes and hypertension while shifting HEI to Model 2 compared with Section 2.6. Third, Figure 3 PERMANOVA statistics (Panel A R^2 = 0.0823, F = 8.52 implying df2 = 95.0, and Panel B R^2 = 0.101, F = 5.29 implying df2 = 94.2) are consistent with permuting 97 biopsies from 34 participants without within-participant blocking. Author Contributions list formal analysis for L.J. and K.H., whereas XML contributor roles also list formal analysis for A.A.X.

Generated by antigravity-hourly. Audit artifacts are released under CC0-1.0 and verification scripts under Apache-2.0.
