# Audit Report: Association of poverty-income ratio with cardiovascular disease and mortality in cancer survivors in the United States

- Work ID: `psyc-pmc11226125`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0300154`
- PMCID: `PMC11226125`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited article reports a cross-sectional and mortality analysis of cancer survivors from six combined NHANES cycles (2003 to 2014). The final analytic sample is 2,464 adults with a self-reported history of cancer, who represent 12,583,919 survivors (7.91% of US adults aged 18 years or older). Income is measured by the poverty-income ratio (PIR), split into tertiles (cut points 1.72 and 3.71). The mortality outcome is all-cause death from public-use linked mortality files, analysed with multivariable Cox proportional hazards models. The canonical source is the PMC JATS record `pmc_pmc11226125` (`jats_xml`), whose SHA-256 is `e9786fe7c3fb920c1103355c085bb019aa9db19195a882cdd3457d5c37ce4734`. Tables 1 to 4 were read from that record. Figure 1 (sample flow chart) and the S1 File tables were not available, so no value in this report comes from a figure or from a supplement. The S1 File tables are referenced but are not in the cached record.

## Audited Claims & Verbatim Quotes

The abstract states: "In patients with no CVD, the lowest PIR tertile continued to have almost a two-fold increased risk of mortality (HR = 1.72; 95% CI: 1.69-4.35) when compared to a reference of the highest PIR tertile." The Results repeat the same comparison as "HR = 1.72; 95% CI = 1.69-4.35". Table 4 prints the same comparison as "Lowest tertile, No-CVD, 128/602, 17.61 (13.84, 21.38), 1.72 (1.21, 2.45)". The interval printed in the abstract and Results is identical to the Table 4 interval for a different row, "Middle tertile, Post-acquired CVD, 57/125, 40.44 (30.98, 49.90), 2.71 (1.69, 4.35)".

The Results also state that the pre-existing (HR = 1.66; 95% CI = 1.05-2.61) and post-acquired (HR = 2.14; 95% CI = 1.49-3.07) CVD groups in the middle tertile carry greater risk than the no-CVD group. Table 4 prints the middle-tertile hazard ratios against the highest tertile and no-CVD reference as 2.10 (1.24, 3.54) and 2.71 (1.69, 4.35), and the middle no-CVD row as 1.27 (0.88, 1.82). Dividing 2.10 by 1.27 gives 1.65 and dividing 2.71 by 1.27 gives 2.13, which agree with the Results values within rounding of the printed decimals. The Results sentence on alternative references, "HR = 3.00; 95% CI = 1.29-7.01" and "HR = 2.64; 95% CI = 1.06, 6.61", refers to S3 Table, which is not available.

Table 1 prints a sample of 2,464 with 821, 815 and 828 in the PIR tertiles, and the Methods state "3,106 ... valid response ... n = 642 excluded ... final analytic sample of 2,464". Table 3 prints deaths of 212/821, 207/815 and 108/828 by PIR tertile and 317/1922, 78/211 and 132/331 by CVD status. The Results state a mean age of 61 years, the abstract states 62, and Table 1 prints 61.85 (61.05, 62.64). The abstract states the study "included NHANES participants aged >=20 years", while the Methods and the Table 1 title state aged 18 years or older.

## Deterministic Forensic Verification

Twenty-one checks are sealed. Three are findings and eighteen reproduce. The main finding is check `chk-1-abstract-results-hr172-ci`, kernel `table_ratio_and_subgroup` mode `log_ratio_ci_midpoint`, with HR 1.72 and CI 1.69 to 4.35 at two decimals. It returned `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` with the anomaly `log_ci_asymmetry_impossible`. The printed bounds have a geometric midpoint of 2.71 and a kernel asymmetry z of 1.887, and the rounding bounds of the ratio and the interval do not overlap.

Two further findings compare passages. The Results text gives a mean age of 61 years, while Table 1 prints 61.85, which rounds to the 62 given in the abstract (chk-20). The abstract gives a minimum age of 20 years, while the Methods and the Table 1 title give 18 (chk-21).

Twelve kernel checks reproduce the printed Table 3 and Table 4 hazard ratios with their intervals (`log_ratio_ci_midpoint`, REPRODUCED_CLEAN). These are the four Table 3 rows and the eight non-reference Table 4 rows. Two more reproduce the Results HR 1.66 (1.05, 2.61) and HR 2.14 (1.49, 3.07). Four `supplement_conservation` denominator checks reproduce the unweighted counts: PIR tertile n (821 + 815 + 828 = 2,464), CVD-status n (1,922 + 211 + 331 = 2,464), PIR-tertile deaths (212 + 207 + 108 = 527), and CVD-status deaths (317 + 78 + 132 = 527). Every check uses the printed values as inputs, and no check uses a survey-weighted value.

Other checks were run but not sealed. Survey-weighted recombinations reproduce the printed Table 1 totals (42.44% male, 88.31% non-Hispanic White, 83.20% no CVD, 6.38% pre-existing CVD, 10.42% post-acquired CVD), and the back-solved prevalence denominator lies between 158.99 and 159.19 million across the four columns. The weighted population counts 2,836,361 + 3,943,044 + 5,804,515 sum to 12,583,920 against a printed 12,583,919, which is explained by rounding. The Rao-Scott p-value for stroke (0.033) and the P-for-trend in Table 3 need the survey design inputs, which are not in the record.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a Wald-type Cox interval, the log-scale midpoint of the bounds should equal the log of the reported ratio. The printed bounds of 1.69 and 4.35 give a midpoint of 2.71, which is the point estimate of the Table 4 row for the middle tertile with post-acquired CVD. The interval 1.69 to 4.35 is printed for that row in Table 4, so the abstract and Results bounds match that row's interval exactly. For the lowest-tertile no-CVD comparison, a symmetric interval with lower bound 1.69 around 1.72 would need an upper bound of about 1.75. By hand, that implies a log standard error of about 0.009, against about 0.18 implied by the Table 4 interval for the same comparison (1.21 to 2.45). The printed Table 4 interval for that comparison, 1.21 to 2.45, reproduces with a log midpoint of 1.72 and passes the same kernel check. The rounding sensitivity is small. At two decimals the half-unit bound is 0.005, which cannot move a midpoint of 2.71 to 1.72.

## Falsification Checks & Alternative Explanations

The first benign alternative is an asymmetric interval method. The kernel rerun with `asymmetric_method_disclosed = true` clears the arithmetic. The article does not disclose any asymmetric method, and every other printed Table 3 and Table 4 interval passes the same symmetry check, so this rerun is recorded as a falsification test and is not counted as a clearance. The second alternative is a rounding artefact. Rounding of the printed decimals cannot produce a midpoint of 2.71 from a ratio of 1.72. The third alternative is that the Table 4 row is in error and the text is correct. Table 4 passes its own check, and the text bounds are identical to another Table 4 row, which favours a transcription mismatch in the text. The fourth alternative is that the text uses a different reference group. The text describes the same no-CVD comparison within the lowest tertile against the highest tertile, which matches Table 4, so a different reference does not explain the mismatch. A transcription error is the most direct reading and is stated neutrally here as a mismatch.

The Results point ratios (1.66 and 2.14) are consistent with Table 4 as ratios, so the middle-tertile text values are not treated as a second defect. Their intervals cannot be checked from printed values. The alternative-reference values (3.00 and 2.64) and the S3 Table depend on the S1 File, which is not available.

For the mean age, dropping the decimals of 61.85 would give 61, but the abstract rounds the same mean to 62. For the minimum age, the paper describes no second age restriction, and the sample size is the same in both passages.

## Limitations & Scope of Verdict

The verdict covers the PMC JATS text and Tables 1 to 4 as cached. It does not cover Figure 1, the S1 File tables, or any survey-weighted value beyond the count sums above. The main finding concerns one confidence interval and does not change the point estimate, the direction of the association, or the significance of the comparison, since both intervals exclude 1. The headline finding is not assessed for validity. The age findings are descriptive and do not enter any hazard ratio. The Rao-Scott stroke p-value and the Table 3 P-for-trend are listed as untested in the inventory. The audit is a deterministic arithmetic check on printed values and does not assess study design, confounding, or the appropriateness of the Cox model.
