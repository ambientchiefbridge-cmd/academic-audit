# Audit Report: Exposure to Phenols, Phthalates, and Parabens and Development of Metabolic Syndrome Among Mexican Women in Midlife.

- Work ID: `nutr-pmc7952420`
- Track: `nutrition-epi`
- DOI: `10.3389/fpubh.2021.620769`
- PMCID: `PMC7952420`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc7952420` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7952420&retmode=xml` (SHA-256: `9a40a44f604296576f9bcd87b600f4919515c37d7623bd4e90c9a02bd9ef8015`)

The target is a prospective pilot by Zamora and colleagues on urinary phthalate metabolites, phenols and parabens and metabolic syndrome (MetS) in midlife Mexican women. Exposures were measured in spot urine collected in 2008 from the ELEMENT cohort. Outcomes (MetS by the ATP-III definition and its five components) were assessed in 2017. The analysis includes 73 women: 48 without MetS and 25 with MetS (Table 1). Table 1 reports characteristics by MetS status, Table 2 reports the distribution of creatinine-adjusted exposures, and Table 3 reports adjusted odds ratios per interquartile range for 14 exposures and 6 outcomes. The canonical source is the PMC JATS XML listed above. The published PDF and the datasets (stated to be available on request) were not retrieved, so all checks are made on the printed text and tables.

## Audited Claims & Verbatim Quotes

The audit tested the following printed claims.

1. Prevalence. The Results text reads "Thirty-four percent (34.3%; n = 25) of the women had MetS." The abstract gives the same prevalence. The Sensitivity Analysis reports the count 25 of 73 as 34.2%.
2. Sample size. "Among the 73 women included in the present study" (Results), matching the Table 1 caption "Population characteristics by Metabolic Syndrome status ( n = 73). Non-MetS ( n = 48) MetS ( n = 25)".
3. Table 1 continuous rows and overall values. The Results text gives the overall means and SDs for waist circumference ("92.1 (11.0) cm"), systolic blood pressure ("117.8 (17.7) mmHg") and fasting glucose ("88.4 (44.1) mg/dL"). The Table 1 rows for the same variables are "Waist Cir. (cm) 89.5 (11.1) 97.2 (1.8)", "Systolic BP (mmHg) 113.8 (13.4) 125.2 (14.0)" and "Fasting glucose 86.2 (50.3) 92.7 (21.2)".
4. Odds ratio for MCOP and hypertension. The Results text reads "the odds of hypertension were 4.18 (95% CI: 0.98, 17.81, p < 0.10) times higher." Table 3 prints "4.18 (0.98, 17.71)" for the same cell.
5. Significance markers in Table 3 and the text (for example "p < 0.10" for several odds ratios). These were tested as described under the falsification section.
6. Detection statements (the 100 percent detection list, the "≥75 percent" analytes and the list of analytes below that threshold). These were compared with the "% < LOD" column of Table 2 and are consistent with it.

## Deterministic Forensic Verification

Run counts: 8 subgroup conservation checks (one per continuous Table 1 variable, each under sample and population SD conventions), 84 Table 3 odds-ratio cells through the log-ratio CI midpoint kernel, 2 contingency runs (prevalence at 34.3 and at 34.2), and 1 matched claim comparison. Six checks were sealed as FINDING_CONFIRMED. The remainder passed or were left unsealed for the reasons given below.

Subgroup weighted mean and pooled SD (Table 1, raw means, two groups, total n = 73). The implied pooled means match every printed overall mean within the two-half-unit tolerance (largest gap 0.096 for systolic blood pressure, against a tolerance of 0.10; the other gaps are 0.007 to 0.06). For the pooled SD identity:

- Age (6.3), BMI (4.9), triglycerides (87.9) and HDL cholesterol (7.7) pass under both SD conventions.
- Waist circumference (printed 11.0; implied 9.69 to 9.81 with sample SD, 9.71 to 9.83 with population SD) fails under both. Sealed.
- Systolic blood pressure (printed 17.7; implied 14.50 to 14.63, or 14.58 to 14.71) fails under both. Sealed.
- Fasting glucose (printed 44.1; implied 42.51 to 42.61, or 42.69 to 42.79) fails under both. Sealed.
- Diastolic blood pressure (printed 11.8; implied 11.32 to 11.44 with sample SD) fails with sample SD. With population SD the implied range is 11.39 to 11.51, which also excludes the lowest value that prints as 11.8 (11.75); the kernel passes that rerun only through its own 2 percent padding. Sealed.

Prevalence. 25 of 73 equals 34.247 percent. The printed 34.3 percent differs by 0.053 points and so is outside the half-unit tolerance of 0.05. The kernel returns percentage_mismatch. Sealed. The same count printed as 34.2 percent in the Sensitivity Analysis passes. The printed 65.8 percent for 48 of 73 reproduces when computed by hand (48 divided by 73 is 65.753); it was not run through the kernel and is not sealed.

Matched claim, upper confidence limit for MCOP and hypertension. The Results text prints 17.81 and Table 3 prints 17.71. The difference of 0.10 is far larger than the combined half-unit tolerance of 0.01 at two decimals. Sealed as CLAIM_CONSISTENCY_MISMATCH.

Table 3 odds-ratio cells. All 84 cells (14 exposures by 6 outcomes) passed the log-ratio CI midpoint kernel. The kernel found no point-outside-CI, asymmetry or CI-versus-p contradictions.

Table 3 significance markers. The Wald-implied two-sided p value was computed for each starred cell under rounding of the printed estimate and limits. The other starred cells are consistent with their markers: ΣDBP and hypertriglyceridemia (p 0.039 to 0.042, "**"), MEP and hypertriglyceridemia (p 0.046 to 0.049, "**"), 2,5-DCP and 2,4-DCP and hypertriglyceridemia (p 0.053 to 0.059), MCOP and hypertension (p 0.052 to 0.053), and ΣDEHP and hyperglycemia (p 0.093 to 0.115). Three starred cells are not consistent under rounding, and the kernel cannot test star-level p values, so they are unsealed (see falsification section). They are the triclosan and abdominal obesity cell (p 0.19 to 0.22), the propyl paraben and hypertension cell (p 0.103 to 0.105) and the MBzP and hypertriglyceridemia cell (p 0.1002 to 0.1077).

Table 1 categorical percentages and Table 1 p values were not sealed (see falsification section).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Waist circumference. Printed subgroup values are non-MetS 89.5 (SD 11.1, n = 48) and MetS 97.2 (SD 1.8, n = 25). The implied pooled mean is 92.14, against 92.1 printed. The implied total SD is 9.69 to 9.81 (sample SD) and 9.71 to 9.83 (population SD). Holding the non-MetS values fixed, a total SD of 11.0 would need a MetS-group SD of about 9.0 (sample) or 8.8 (population), against the printed 1.8. The paper does not indicate which printed value is wrong.

Systolic blood pressure. Printed subgroup values are non-MetS 113.8 (SD 13.4) and MetS 125.2 (SD 14.0). The implied pooled mean is 117.70 against 117.8 printed. The implied total SD is 14.50 to 14.63 (sample) and 14.58 to 14.71 (population). A total SD of 17.7 would need a MetS-group SD of about 22.3 (sample) or 22.0 (population), against the printed 14.0.

Fasting glucose. Printed subgroup values are non-MetS 86.2 (SD 50.3) and MetS 92.7 (SD 21.2). The implied pooled mean is 88.43 against 88.4 printed. The implied total SD is 42.51 to 42.61 (sample) and 42.69 to 42.79 (population). A total SD of 44.1 would need a MetS-group SD of about 29.2 (sample) or 28.2 (population), against the printed 21.2.

Prevalence. 25 of 73 is 34.247 percent. No integer count out of 73 rounds to 34.3: 25 gives 34.2 and 26 gives 35.6. The one-digit change that closes the gap is 34.2.

Odds ratio upper limit. A Wald-symmetric midpoint computed from the table limits (lower 0.98, upper 17.71) gives 4.166, with rounding bounds 4.155 to 4.177. The same computation with 17.81 gives 4.178, with bounds 4.167 to 4.189. The printed point estimate 4.18 lies inside the bounds for both, so the point estimate does not decide which upper limit is intended. The kernel does not flag the table cell.

## Falsification Checks & Alternative Explanations

Benign alternatives for the waist, systolic and glucose SD checks. Each was rerun with population SD in place of sample SD. Waist, systolic blood pressure and glucose still fail, with implied ranges that do not reach the printed totals even after the kernel's padding. The alternatives cannot be used to clear these checks. Missing data cannot explain them either: the printed n values (48 and 25) sum to the printed total of 73, and the kernel was run with missing_data_disclosed set to false. Some categorical rows imply unstated missing values, so this was tested further: the printed overall means fix the group weights close to 48 to 25, and at those weights the subgroup SDs do not give the printed totals.

Diastolic blood pressure (sealed). The printed total SD of 11.8 fails under sample SD (implied 11.32 to 11.44). Under population SD the implied range is 11.39 to 11.51, and the printed value passes only because the kernel's padding for SD is 2 percent of the total (0.24 units). The implied range excludes the printed value under both conventions once the padding is set aside, so the row is sealed. This is the smallest of the four SD gaps.

Table 1 categorical percentages (not sealed). The printed percentages cannot be bound to printed counts, because the table prints no counts. Each block was tested against the printed arm n. The non-MetS menopausal status (68.2 and 31.8 percent) cannot come from 48 women; it reproduces on 22, 44 or 66 women. The non-MetS physical-activity split (68.1 and 31.9 percent) reproduces on 47 or 69, not 48. The MetS physical-activity split (87.5 and 12.5 percent) reproduces on 8, 16, 24 or 32, not 25. The non-MetS smoking split (53.3, 20.0 and 26.7 percent) reproduces on 15, 30 or 45, not 48. The MetS smoking split (54.6, 13.6 and 31.8 percent) does not reproduce on any denominator at or below 25, and the smallest denominator that reproduces all three values is 280. The MetS menopausal split (60.0 and 40.0 percent) reproduces on 25. No missing-data footnote is printed, so these rows are inconclusive rather than findings. Their printed counts would be needed to bind them to the kernel.

Table 1 p values (not sealed). The footnotes list three tests (Student t, Wilcoxon rank and chi-square) without stating which applies to each row, and no counts are printed for the categorical rows. The age row (printed 0.0896) cannot be assigned to one test from the printed summaries. Not sealed.

Table 3 star markers (not sealed). The kernel's CI-versus-p check flags only cells whose CI excludes 1 while the reported p is at or above alpha, and it cannot bind a star to a numeric p. The Wald-implied p values for three starred cells fall outside the range implied by "p < 0.10", under rounding of the printed estimate and limits. The paper states logistic regression in SAS 9.4 but does not name the test for the p values, so the Wald form is an assumption. Triclosan and abdominal obesity (0.70, 0.40 to 1.21) gives 0.19 to 0.22. Propyl paraben and hypertension (3.77, 0.76 to 18.62) gives 0.103 to 0.105. MBzP and hypertriglyceridemia (1.72, 0.89 to 3.29) gives 0.1002 to 0.1077. The abstract and Results text print "p < 0.10" for all three cells, so the printed claim is the same in each place. They are reported with both values and are not sealed.

Table 2 detection statements. The paper states that the phthalate metabolites MECPP, MEHHP, MEOHP, MBzP, MBP, MEP and MiBP were detected in 100 percent of samples, that 2,5-DCP, 2,4-DCP, triclosan, BP3 and BPA were detected in 100, 98.6, 75.3, 98.6 and 83.6 percent, and that methyl and propyl parabens were detected in 100 percent. Table 2 reports the "% < LOD" values 0, 0, 0, 0, 0, 0, 0, 0, 1.4, 24.7, 1.4, 16.4, 0 and 0, which give the same detection rates. The threshold statements (analytes detected in at least 75 percent, and the listed analytes below it) are also consistent with the "% < LOD" column.

Two Table 2 values cannot come from a whole count out of 73 women: 75.2 for OH-MINCH (54 gives 74.0 and 55 gives 75.3) and 34.3 for ethyl paraben (25 gives 34.2). Table 2 prints no counts, so these are reported and not sealed.

Table 2 means and percentiles were not recomputed, because the raw data are not available.

## Limitations & Scope of Verdict

The verdict covers only the printed text, Table 1, Table 2 and Table 3 of the cached JATS XML. The published PDF, supplementary material and underlying data were not retrieved, so no check depends on them. Six findings are sealed. Each one is a mismatch between printed numbers that the paper's own arithmetic does not reproduce. None involves the regression estimates other than the single reported upper confidence limit. The sealed findings are descriptive (four SD values and one prevalence) or a single reported bound, and the audit does not establish how these numbers were produced. Several Table 1 percentages and three starred significance markers could not be bound to the kernel and are listed above as unsealed. Those are the main open items for a reviewer with the source counts. The audit makes no assumption about the intent behind any printed value.
