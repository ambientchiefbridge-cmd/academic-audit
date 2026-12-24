# Audit Report: Heart Failure Risk Prediction in a Population With a High Burden of Diabetes: Evidence From the Strong Heart Study.

- Work ID: `nutr-pmc11646532`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.123.033772`
- PMCID: `PMC11646532`
- Journal: Journal of the American Heart Association (2024)

## Target Work & Canonical Source Anchors

- `pmc_pmc11646532` (`jats_xml`): cached PMC full text, `PMC11646532_fullText.xml`, in the work's cache folder.

The paper is Martinez-Morata et al. (2024). It develops Cox proportional hazards risk models for incident heart failure (HF) and three HF subtypes in 3,059 Strong Heart Study participants, after exclusions from 3,517 baseline-eligible adults. The title and DOI on the cached JATS record match the work's cached priority profile, so the cached full text is the intended document. The paper prints six tables. Supplementary Tables S1 to S3, Table S2 (person-years and incidence rates), and Figure S1 are not in the cached full text.

## Audited Claims & Verbatim Quotes

The primary result is the count of incident HF cases: "among 3059 participants with complete covariate information, 507 (16.5%) developed incident HF." The Results also state that "a total of 3059 participants were included" after exclusions. The fully adjusted time-varying model reports "eGFR <60 mL/min per 1.73 m 2 (HR, 1.88 [95% CI, 1.03-2.57])", while Table 5 prints the same hazard ratio with the interval "1.88 (1.38-2.57)". The study-participants paragraph states "70% were either current or former smokers", while the smoking rows of Table 1 print "Former 32.6" and "Current 38.5" for the overall column.

Precheck reported no nhst-style statistics in the scan, but the paper's six tables hold 239 hazard-ratio cells and 34 Table 1 rows. Those tables were audited directly, so the release rule for papers without recomputable tables did not apply.

## Deterministic Forensic Verification

Kernel runs fall into four groups. Each row is listed by its printed inputs, with the derived quantities marked.

First, the Table 1 weighted-mean conservation check (`subgroup_weighted_mean_conservation`) was run on the 31 Table 1 rows that the footnotes do not exclude, using the HF subgroup (n = 507) and the no-HF subgroup (n = 2,552) against the overall column (n = 3,059). Seven mean and SD rows were run with the pooled-SD identity; all 31 rows pass. The three alcohol rows (Never 14.3, Former 43.2, Current 42.5) were not run as conservation checks. Their footnote states n = 3,050, so the subgroup denominators are not all printed and the comparison is inconclusive. Near the 0.1 allowance (two half-units at one decimal) are the Fasting glucose mean (gap 0.074), the "No" diabetes-medication row (0.070), Oklahoma (0.054), Arizona (0.053), HDL (0.053), Impaired fasting glucose (0.053), and Current smoking (0.052). None fails.

Second, the log-scale CI midpoint check (`log_ratio_ci_midpoint`) was run on every printed hazard ratio with a confidence interval in Tables 3 to 6: 51 cells in Table 3, 46 in Table 4, 43 in Table 5, and 99 in Table 6, for 239 in total. No cell fails. Passing cells were not sealed one by one, because the kernel accepts one ratio per check and none failed.

Third, the contingency percentage check was run on the primary count. The printed 507 of 3,059 (16.5%) gives an exact value of 16.574%. Rounded to one decimal that is 16.6%, and the gap is 0.074 against a half-unit of 0.05. This row is sealed as `chk-1`. The count implied by the printed 16.5% and the denominator 3,059 is 504, 505 or 506. Two other printed percentages of the same HF cases reconcile: 106 of 507 is 20.9%, printed 21%, and 233 of 507 is 46.0%, printed 46%. The statement "577 (16.5%) of the 3499" reconciles at 577/3,499 = 16.49%.

Fourth, the matched claim-consistency check compared two printed values that the paper states twice. The eGFR hazard ratio lower bound is 1.03 in the text and 1.38 in Table 5 Model 3; the gap is 0.35 against a tolerance of 0.01, and the table bound gives the printed point estimate on the log scale (sqrt(1.38 x 2.57) = 1.883). This is sealed as `chk-2`. The smoking percentage in the text (70%) is compared with the Table 1 sum of former and current smokers, 32.6 + 38.5 = 71.1 (derived by the kernel's sum binding). The gap is 1.1 against a tolerance of 0.55. This is sealed as `chk-3`.

Row counts: 31 conservation rows run, 0 failing; 239 hazard-ratio cells run, 0 failing; 1 contingency row run and sealed, failing; 2 matched claim rows run and sealed, both failing. In total 273 kernel rows were run and 3 rows were sealed. Every sealed row fails.

Printed values are the counts, percentages, means, SDs and hazard ratios. Derived values are the exact percentages, the implied counts, the log-scale midpoints, and the sums of Table 1 smoking rows. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the 16.5% row, the printed percentage matches the counts 504, 505 and 506 of 3,059, but not 507. A denominator of 3,499, which the paper uses in its incidence sentence, would give 16.5% for 577 cases, so the printed percentage may have been carried over from that sentence. The bundle cannot determine which figure is intended.

For the eGFR row, the text bounds 1.88 (1.03 to 2.57) are not symmetric on the log scale, with a geometric midpoint of 1.627. The table bounds are symmetric. Both lower bounds are above 1, so eGFR remains a significant time-varying predictor under either value. The difference is in how close the interval comes to 1, not in the significance decision.

For the smoking row, no rounding of the printed Table 1 parts gives 70. The largest possible sum of the two rounded values is 71.2, so the text value is outside the rounding range of its own table.

## Falsification Checks & Alternative Explanations

The contingency row (`chk-1`) was checked for table footnotes and for the missing-data statement. The only table footnote with a sample size is the alcohol footnote (n = 3,050), which does not apply to the HF row. The paragraph before the row states that the sample is the complete-covariate sample of 3,059, after the exclusions of 18 endpoints, 278 HbA1c, 63 diabetes and 99 other covariates. Those exclusions reconcile exactly: 3,517 minus 458 equals 3,059.

The eGFR row (`chk-2`) was checked for a method difference. The paper does not disclose any interval method other than Wald-type Cox intervals, and the same model appears in the table with a symmetric interval. The smoking row (`chk-3`) was checked for a different numerator: "never" smokers are not part of the sentence, and the sentence describes former and current smokers.

Alternatives not ruled out are recorded here and were not cleared. A transcription slip (1.38 printed as 1.03) is consistent with the eGFR row. The 16.5% figure carried over from the 577 of 3,499 sentence is consistent with the primary count. None of these is a listed genuine non-finding, so the rows stay sealed.

Items seen but not sealed, with reasons: (a) The incidence claim that the SHS rate (9.5 per 1,000 person-years) is "2- to 3-fold higher" than the ARIC rate (5.7) is a rate ratio. The computed ratio is 9.5/5.7 = 1.67, below the stated range, but no kernel tests incidence-rate ratios, and person-years are not printed. (b) Table 6 prints significance daggers on some intervals that exclude 1 but not on others: HFrEF women, Model 2, 0.54 (0.34-0.87); HFmrEF HDL, Model 2, 0.62 (0.41-0.93) and Model 3, 0.65 (0.43-0.99). The text relies on the HDL association for HFmrEF. No p-values are printed, so the kernel cannot test the marking. (c) The text lists male sex as a significant HFrEF predictor. Table 6 Model 3 gives women versus men 0.62 (0.39-1.01), which includes 1; Model 2 excludes 1 without a dagger. (d) Table 1 and Table 2 no-HF columns differ by 0.1 in two SDs (total cholesterol 39.4 and 39.3; fasting glucose 66.5 and 66.4). Each difference equals two half-units at one decimal, so it is within rounding.

## Limitations & Scope of Verdict

The verdict covers only printed numbers in the cached JATS text. No individual data, no supplementary tables, and no figure images were available. The incidence rates and person-years, which would allow checking the 9.5 per 1,000 figure, are in Table S2 and were not available. Significance claims were tested only through the printed confidence intervals, because no p-values are printed for the hazard ratios. The kernel's CI midpoint test is lenient and does not detect every interval inconsistency, so a passing row is evidence of log-scale symmetry only.

The two matched findings and the contingency finding concern a single printed value each. They do not test the validity of the risk model, its calibration (Brier scores were not printed), or the internal validation (bootstrap results were not printed). The audit makes no statement about the clinical use of the model.
