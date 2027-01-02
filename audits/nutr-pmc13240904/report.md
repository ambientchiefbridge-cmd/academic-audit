# Audit Report: Leveraging nonlinear relationships and interactions to improve 30-day pneumonia readmission machine learning models.

- Work ID: `nutr-pmc13240904`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0349804`
- PMCID: `PMC13240904`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited article is a 2026 research paper by Mortensen, Atuegwu and Sacco published in PLOS ONE (DOI 10.1371/journal.pone.0349804; PMC13240904). It reports a cohort of index pneumonia hospital encounters in which machine-learning models (logistic regression, gradient-boosted trees and a deep neural network) were used to predict 30-day readmission. The baseline table in the audited source (Table 1) describes 2,752 patients, of whom 271 (9.85%) were readmitted within 30 days and 2,481 (90.15%) were not. The model evaluation was repeated 100 times over random splits, and the averages are printed in Table 2. Table 3 compares features of labeled high-risk patients across the three models.

The canonical source is the PubMed Central JATS XML record for PMC13240904, retrieved from the NCBI E-utilities endpoint and identified by source id `pmc_pmc13240904` with the SHA-256 digest recorded in the bundle's source snapshot. The three tables are anchored to their published identifiers in that record, with Table 1 carrying the id `pone.0349804.t001`. The figures and the supplementary files were not retrieved, so nothing in this report depends on them.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages and p-values of Table 1. The header row reads, verbatim, "No of patients, % (n) 100.00 (2,752) 9.85 (271) 90.15 (2,481)". The biological sex block reads "Biological sex, % (n) 0.96 Male 50.94 (1,402) 51.29 (139) 50.91 (1,263) Female 49.06 (1,350) 48.71 (132) 49.09 (1,218)". The clinical utilization block reads "Clinical utilization history, % (n) Emergency 21.26 (585) 28.41 (77) 20.48 (508) 0.003 Inpatient 11.77 (324) 24.72 (67) 10.36 (257) <0.001 Observation 3.67 (101) 4.06 (11) 3.63 (90) 0.85 Outpatient 53.34 (1,468) 63.10 (171) 52.28 (1,297) 0.001". Each printed cell is quoted from the source, and each bound literal in the bundle appears inside the quote that locates it.

The only statement in the article about the tests used is in the methods, which say that features were screened "by conducting a series of Wilcoxon rank-sum tests or Fisher’s exact tests, as appropriate", with features at p < 0.10 after Benjamini-Hochberg adjustment entering the models. The article does not say which test produced the Table 1 p-values. That sentence is quoted in the bundle as the methods quote for every check.

## Deterministic Forensic Verification

Nine contingency checks were sealed, and all nine reproduce. The first, `chk-n01-patient-count-pct`, recomputes the header row: 271 of 2,752 is 9.85%, 2,481 of 2,752 is 90.15%, and the total is 100.00%. The next eight cover the categorical blocks of Table 1. Four checks (biological sex, race and ethnicity, insurance type and marital status) hold every category's counts against the readmitted and not-readmitted column totals (271 and 2,481) and carry the block's printed p-value. Four further checks cover the clinical-utilization rows (emergency, inpatient, observation and outpatient) and recompute the three printed percentages of each row from its counts. Every percentage is the count over its column denominator, rounded to two decimals, and the three printed percentages of each category (of total cohort, of readmitted, of not readmitted) were checked.

Across the nine checks, 54 printed percentage cells were recomputed, and all 54 reproduce at the printed precision. The four block-level p-values were sealed with the chi-square variant that reproduces them. The sex table is 2x2, and its p-value reproduces with the Yates-corrected test, 0.955 (printed 0.96). The race, insurance and marital-status tables have more than two rows, and the uncorrected test reproduces their printed values: 0.0987 (printed 0.10), 0.4433 (printed 0.44) and 0.2286 (printed 0.23). The four clinical-utilization p-values were recomputed offline the same way, with the Yates-corrected test for their 2x2 tables: emergency 0.00313 (printed 0.003), inpatient below 0.001, observation 0.850 (printed 0.85) and outpatient 0.00088 (printed 0.001). They reproduce, but they are not sealed, for the reason given in the limitations section.

The four 2x2 utilization rows each have a printed percentage for the total cohort, readmitted patients and non-readmitted patients. The column totals of every block sum to 271 and 2,481, so the blocks are internally consistent with the header row.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentages are simple ratios, so their sensitivity is easy to state. A one-patient change in the readmitted column moves a printed percentage by about 0.37 points (1 of 271), and a one-patient change in the not-readmitted column moves it by about 0.04 points (1 of 2,481). Every printed value in Table 1 is consistent with the printed counts and column totals, so no single-count change is needed to make a printed value reproduce.

The p-values are more sensitive to the choice of test. For the four 2x2 utilization rows and the sex row, the uncorrected and Yates-corrected chi-square values differ by up to 0.13 (observation: 0.720 uncorrected, 0.850 corrected). Under the two-sided Fisher exact test, the sex row gives 0.949, the emergency row 0.0037, the observation row 0.733 and the outpatient row 0.00067. Fisher's test reproduces the outpatient and inpatient rows but not the sex, emergency or observation rows. Under uncorrected chi-square, the emergency row gives 0.0024 and the observation row 0.720, so only the Yates-corrected version reproduces all four 2x2 p-values at their printed precision. None of the differences between tests changes a decision at the 0.05 level for any row.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the Table 1 p-values were produced by the test the methods name, Fisher's exact test. Under that test, five of the eight printed categorical p-values do not reproduce at their printed precision: sex (0.949 against 0.96), emergency (0.0037 against 0.003), observation (0.733 against 0.85), insurance (0.451 against 0.44) and marital status (0.223 against 0.23). The last two are Fisher-type values from two million simulated tables each; race gives 0.105, which agrees with 0.10. These gaps are not sealed as findings because the test used for the table is not stated. The methods sentence refers to the feature-screening step, not to Table 1, and the article never names the test used for the table. All eight printed values match one rule: chi-square with the Yates correction for 2x2 tables and without it for larger ones. That is the default of the chi-square function in R, the software the paper names, so the table most likely used it. No printed decision changes under either test.

The second alternative is that the percentages use a different denominator, such as patients with complete data. The printed column totals (271 and 2,481) sum to the header row, and every printed percentage reproduces on those totals, so no alternative denominator is needed. The table carries no footnote describing missing data, and none was found in the source.

The third alternative is that rounding explains the small differences. Every percentage in the checked set reproduces at the printed precision under the usual half-up rounding, and the p-values that differ from the printed value do so by more than the rounding half-unit, so rounding does not account for the Fisher discrepancies.

The fourth alternative is that the printed percentages come from a different version of the table. The figures and supplementary files were not retrieved, so a different version cannot be ruled out for material outside Table 1. Within the audited source, the table is internally consistent.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 percentages and the header row, and the four block-level categorical p-values, checked by arithmetic and by the chi-square variants described above. The four clinical-utilization p-values are not sealed. Each needs a 2x2 table whose not-readmitted cell is the printed total of 2,481 minus the row count, and the printed total carries a thousands separator that the verifier cannot use as an operand, so the derivation cannot be bound. Those four values were recomputed offline and reproduce as stated above. It does not cover the continuous p-values for age (0.25) and index stay length (0.09), because only medians and interquartile ranges are printed and no test statistic can be bound. It does not cover Table 2, whose model metrics are averages over 100 repeated splits and whose intervals cannot be recomputed from the printed values. It does not cover Table 3, whose significance stars are defined only as thresholds with no named test and no printed statistic. The figures and supplementary material were not retrieved.

The verdict describes arithmetic consistency of the printed values only. It makes no claim about the validity of the model, the quality of its predictions, the cohort's design, or the clinical interpretation of the results. The Fisher-versus-chi-square question is a reporting gap in the article's methods and is stated above; it is a gap in the description, and every printed value reproduces under one standard test.
