# Audit Report: The Impact of Preoperative Depression and Health State on Quality-of-Life Outcomes after Anterior Cervical Diskectomy and Fusion.

- Work ID: `appl-pmc4868578`
- Track: `applied-econ`
- DOI: `10.1055/s-0035-1562932`
- PMCID: `PMC4868578`
- Journal: Global spine journal

## Target Work & Canonical Source Anchors

The audited article is a single-institution retrospective cohort of 106 adults who underwent anterior cervical diskectomy and fusion (ACDF) for cervical radiculopathy between 2009 and 2011, with quality-of-life outcomes at baseline and one year. The article was published in 2016. The canonical source is the PMC JATS XML record, retrieved through the NCBI E-utilities efetch endpoint, with SHA-256 `bc426c65803e153d0fd0427137f42fe40fb5a61fa2c415fbf593c36aa7ad70ef` as recorded in the source snapshot.

The cached XML contains four printed tables: Table 1 (preoperative characteristics, n = 106), Table 2 (preoperative and one-year outcomes), Table 3 (univariable and multivariable linear regression on change in EQ-5D) and Table 4 (logistic regression for successful surgery). The cached XML contains no figures and no supplementary file, and none was retrieved. The article's own title, abstract and Results text were compared with the tables. Precheck found no retraction notice, no expression of concern and no registration identifier.

Counts in this report come from three sources. Printed values are numbers the article prints. Derived values are computed from printed values by the audit code or by hand, and each derivation is stated where it is used. No value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The Table 1 caption and body state the cohort size and the counts that the audited checks use. The caption reads "Preoperative characteristics of 106 patients who underwent ACDF for cervical radiculopathy." The laterality and level rows read "Bilateral 48 (45%) Unilateral right 36 (34%) Unilateral left 22 (21%)" and "C3-C4 5 (5%) C4-C5 30 (28%) C5-C6 49 (46%) C6-C7 22 (21%)." The sex and smoking rows read "Male sex 66 (62%)" and "Smoking history 67 (63%)."

The Statistical Analysis section states: "Continuous data was expressed as the mean ± standard deviation (SD) whereas categorical data was expressed as count (percentage). The changes in scores for the four QOL measures were assessed by paired t tests." The Results text repeats the 106 sample size and the Table 1 percentages in the sentence "62% male (66/106)."

The abstract's principal quantitative claims are PDQ total 78.5 versus 57.9, PHQ-9 9.7 versus 5.3, EQ-5D 0.55 versus 0.68, and a PHQ-9 coefficient of −0.006 with 95% confidence interval −0.014 to 0.001. Each of these values is printed identically in Table 2 or Table 3. The Results text gives the anxiolytic coefficient as −0.115 with p = 0.02 and the EQ-5D baseline coefficient as −0.532 with p < 0.0001, which also match Table 3.

## Deterministic Forensic Verification

Three contingency checks were sealed, covering all 13 printed percentage rows of Table 1. The first check covers radiculopathy laterality: the printed counts 48, 36 and 22 sum to 106, the printed sample size. The derived percentages are 45.28, 33.96 and 20.75, which round to the printed 45, 34 and 21. The second check covers spinal levels: the printed counts 5, 30, 49 and 22 sum to 106. The derived percentages are 4.72, 28.30, 46.23 and 20.75, which round to the printed 5, 28, 46 and 21. The third check covers the six binary characteristics. The derived percentages of 106 are 62.26 (male sex, printed 62), 63.21 (smoking, printed 63), 15.09 (diabetic, printed 15), 39.62 (antidepressant, printed 40), 16.98 (anxiolytic, printed 17) and 65.09 (narcotic, printed 65). All 13 rows pass.

Table 2 contains six change rows with printed p values. Three of them could not be sealed because they depend on an unstated sample size, as described under falsification below. The VAS change of −0.7 with SD 2.7 gives a derived paired t of −2.67 and two-sided p of about 0.009 at n = 106, which rounds to the printed 0.01. The printed means for VAS, PHQ-9 and EQ-5D differ from their printed changes by no more than the rounding of the printed means. The printed means for the three PDQ rows do not.

Table 3 contains 14 univariable rows and 6 multivariable rows with a printed coefficient, a printed 95% CI and a printed p value. Univariable rows print no confidence interval and no standard error, so no kernel check could recompute their p values. For the six multivariable rows, the standard error implied by the printed CI (width divided by 3.92) and the normal or t reference were used to recompute the two-sided p across the rounding bounds of every printed number. All six printed p values fall inside the resulting ranges: smoking 0.57 (range 0.572 to 0.594), income 0.46 (0.14 to 0.74), anxiolytic use 0.02 (0.0144 to 0.0164), EQ-5D 0.0001 (about 2e-7), PHQ-9 0.10 (0.069 to 0.178) and VAS 0.62 (0.583 to 0.717). Because the standard error is derived rather than printed, these rows are reported as consistent by hand and were not sealed.

Table 4 contains four logistic odds ratios with printed CIs and p values. The EQ-5D row (OR 0.01, CI 0.0001 to 0.32, p = 0.02) gives a derived Wald p between 0.0067 and 0.060 across rounding, which includes the printed value. The smoking row (OR 2.56, CI 0.83 to 8.22, p = 0.10) gives a derived Wald p between 0.1063 and 0.1098 across rounding, which lies outside the range that rounds to 0.10. The article names JMP Pro 10 but does not state whether its p values are Wald or likelihood-ratio tests, nor how the CI was computed, so the smoking row was not sealed.

Rows run in total: 13 in Table 1 (all sealed), 6 change rows in Table 2 (none sealed), 20 rows in Table 3 (none sealed) and 4 rows in Table 4 (none sealed). Sealed checks: 3, covering 13 rows.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three sealed checks and the unsealed Table 2 rows. The sensitivity question for the unsealed rows is which paired sample size would reproduce each printed p value under the paired t test that the Statistical Analysis section names. The derived answers are as follows. For the PDQ functional component (change −10.6, SD 23.3), a paired n of about 67 gives a two-sided p of about 0.0004. For the PDQ psychosocial component (change −6.8, SD 13.3), a paired n of about 66 gives p of about 0.0001. At n = 106 the same formulas give p of about 8.6e-6 and 7.5e-7, respectively. These sample sizes are sensitivity values only. The article does not print the paired sample size, so neither the printed p values nor the implied n can be confirmed from the article.

The PDQ total change (−19.9, SD 29.6) gives p below 0.0001 at n = 106, which matches the printed "< 0.0001". Its printed change still differs from the difference of printed means (post minus pre = −20.6), so the same unstated-sample question applies to it.

The rounding bounds of the printed means show the difference between the change rows and the printed means is not explained by rounding. The printed PDQ functional means, 48.1 and 35.1, can differ by at most 0.2 from their true values on the difference, giving a range of −13.1 to −12.9, while the printed change is −10.6.

## Falsification Checks & Alternative Explanations

The methods quote required for each sealed check is the Statistical Analysis sentence stating that categorical data was expressed as count (percentage). It supports the reading that the printed percentages are whole-number rounded proportions of the stated denominators.

The main alternative explanation for the Table 2 PDQ discrepancies is a paired sample smaller than 106. If patients were missing one or more PDQ subscale scores at either time point, the printed pre and post means and the printed change could each be computed on different patients, and the change would then not equal the difference of means. The article does not mention item-level missing data for the PDQ, so this explanation can be neither accepted nor excluded from the printed values. The same explanation would not be needed for VAS, PHQ-9 or EQ-5D, whose changes are consistent with their means within rounding.

A second alternative is a different test for the change rows, for example a Wilcoxon signed-rank test or a test on a transformed scale. The article names paired t tests, so this alternative was not used to clear any row.

A third alternative for Table 4 is a likelihood-ratio p value with a profile-likelihood CI. This is common in JMP output and would explain the printed smoking p value of 0.10 against a Wald value of about 0.108. The article does not say which test was used, so the smoking row remains inconclusive.

For Table 3, the univariable p values could not be tested because no standard error, CI or t statistic is printed. The Results text says that the rows with p below 0.2 entered the multivariable model. The printed univariable p values are consistent with that statement on reading: the rows named in the text (smoking, income, anxiolytic use, EQ-5D, PHQ-9, PDQ total and VAS) all print p below 0.2, and the other rows print p of 0.24 or higher.

Items not sealed, with reasons. Table 2 PDQ functional, psychosocial and total change rows: the change is not the difference of the printed means, and the paired n is not stated. Table 4 smoking odds ratio: the test type is not stated, and the Wald p from the printed CI lies just outside the range that rounds to the printed value. Table 3 multivariable rows and Table 2 VAS, PHQ-9 and EQ-5D change rows: consistent by hand, but the implied standard error or t statistic is derived rather than printed, so no kernel check was run. Table 3 univariable rows: no standard error, CI or t is printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the three sealed contingency checks on the printed counts and percentages of Table 1. Those checks show that the printed counts sum to the printed sample size of 106 and that the printed percentages follow from those counts. The verdict does not extend to the regression tables, the logistic table or the change-score p values, which were examined by hand and are reported above as inconclusive or untested.

The unresolved Table 2 PDQ change rows remain open. A reader who obtains the article's paired data, or an author statement of the paired sample size for each PDQ component, could settle whether the printed changes and p values agree with the printed means. Without those, the article's PDQ change rows can be described only as inconsistent with the printed pre and post means under the assumption that all 106 patients have every PDQ subscale score at both time points.

The audit used only the cached JATS XML. The cached text contains no individual-level records, no supplementary file and no analysis code. The article's own statistical software is named as JMP Pro 10, and the audit did not attempt to reproduce its outputs. The results of this audit concern the printed values only. They say nothing about the clinical merits of the study or about the causal interpretation of the depression findings.
