# Audit Report: Sitting and Active Meditation Practice: Utilization and Associations with Outcomes in Naturalistic and Clinical Trial Data.

- Work ID: `clin-pmc12971069`
- Track: `clinical-trials`
- DOI: `10.1007/s12671-026-02787-w`
- PMCID: `PMC12971069`
- Journal: Mindfulness

## Target Work & Canonical Source Anchors

- `pmc_pmc12971069` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12971069&retmode=xml` (SHA-256: `be0ed486cf5668c95c7dc92c8dea24369eb539643879e74e91bfd8e2a908f957`)
- `ctgov_nct04426318` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04426318` (SHA-256: `a4320bc031cb7d487281253086705a49d025fa2b80ee4480d9996222ac5907ac`)

The paper analyzes two samples of users of the Healthy Minds Program (HMP) meditation app. Sample 1 is a public-user sample of N = 26,532 people who completed at least two practice sessions, drawn from 65,755 identified users (text, Methods). Sample 2 is the intervention arm of a randomized trial of the HMP app in school system employees, N = 248, registered as NCT04426318 (text, Methods). The paper examines the share of practice sessions completed as active (walking or other daily-activity) practice, called Active Proportion, against demographics, psychological distress, and app utilization over the first 30 days.

The canonical sources are the PMC JATS full text and the ClinicalTrials.gov record for NCT04426318. The cached PMC full text contains seven tables and no figure elements, as recorded by the precheck run. The cached ClinicalTrials.gov JSON was present but was not compared field by field against the paper in this audit; no registry-endpoint check was run.

All tables and text values in this report are taken from the cached JATS XML. Values labelled printed appear verbatim in a table or sentence. Values labelled derived were computed in this audit from printed values. No figure image was read, and no value in this report was read off a plot.

## Audited Claims & Verbatim Quotes

Five quantities were selected for deterministic recomputation because each has a printed sample size, test statistic, degrees of freedom, or interval that can be checked without the raw data. Each quotation below was retrieved with the desk quote tool and is verbatim from the JATS source.

1. Sample 2 mean of practice sessions, from the Results: "= 6.92) for Sample 1 were lower relative to mean number of meditation practice sessions ( M = 19.35, SD = 8.64; β = - 0.09, p < 0.001) and days of app utilization ( M = 14.96, SD = 7.37; β = - 0.09, p".

2. Sample 2 mean of active days, from the Results: "practice sessions ( M = 19.35, SD = 8.64; β = - 0.09, p < 0.001) and days of app utilization ( M = 14.96, SD = 7.37; β = - 0.09, p < 0.001) in Sample 2. The Proportion Active in Sample 1 was 38.0% and in Sample".

3. Table 3 caption, which sets the Sample 2 denominator: "Table 3 Sample demographics and utilization metrics for Sample 2 ( N = 248) Variable Mean SD n % Min Max Skew Kurtosis Sum Practice 19.35 8.64 2 33 - 0.52".

4. Quadratic Active Proportion term predicting T3 psychological distress: "association with the quadratic Active Proportion term ( β = - 0.40, 95% CI [- 0.72, - 0.08], t (210) = - 2.43, p = 0.016), indicating a non-linear relationship. Model-based predicted values showed that individuals".

5. Demographic model result for race unknown, Sample 2: "demographic variables and T1 Psychological Distress as the predictors (Table 6 ). There was a significant positive association between Active Proportion and individuals whose race was unknown ( β = 0.17, 95% CI [0.04, 0.29], t (231) = 2.57, p = 0.011). Sensitivity analyses assessed"; the reported statistics are "t(231) = 2.57, p = 0.011".

6. Table 6 footnote on the correction threshold: "coefficient. For 30 days of engagement, the sample size when examining > 1 practices was 248. A Bonferroni correction was applied such that only p -values which were smaller than 0.007 were interpreted".

7. Methods text on the same threshold: "Given the inclusion of seven variables, we utilized a Bonferroni correction to reduce the likelihood of type I error."

The Results text also gives "NL White (n = 223, 89.3%)" for Sample 2, while Table 3 prints 223 with 89.9 percent. The text and table statements are recorded in the discrepancy list below.

## Deterministic Forensic Verification

Five checks were recorded in `proof.json`. Their inputs are printed values, and their outcomes are summarized here from the kernel results at the time of sealing.

- chk-1, `grim`: n = 248, reported mean 19.35, decimals 2, items per score 1. Derived: the integer totals whose mean rounds to 19.35 are 4798, 4799 and 4800, so the printed mean is arithmetically possible. Sum Practice is a count of sessions, so integer totals apply. The paper's Table 3 uses the unwinsorized Sum Practice row, so the winsorized Table 2 row was not used.
- chk-2, `grim`: n = 248, reported mean 14.96. Derived: integer totals 3709, 3710 and 3711 are consistent with the printed mean.
- chk-3, `regression_consistency`: beta -0.40, 95% CI [-0.72, -0.08], t = -2.43, df = 210, p = 0.016. Derived: the printed interval implies a standard error of 0.1623 and an absolute t of 2.46. Across the rounding bounds of beta and the interval endpoints, the implied absolute t ranges from 2.40 to 2.53, which contains the printed 2.43. Derived two-sided p at t = 2.43 and df 210 is 0.0159, matching the printed 0.016 after rounding.
- chk-4, `nhst`: t = 2.57, df = 231, two-tailed, printed p = 0.011. Derived: recomputed p is 0.0108, and across t from 2.565 to 2.575 it ranges from 0.0107 to 0.0110. The printed value is consistent.
- chk-5, `nhst`: t = 2.03, df = 210, two-tailed, printed p = 0.043. Derived: recomputed p at the printed t is 0.0436, about 0.0006 above the printed value. Across the rounding interval of t the recomputed p ranges from 0.0431 to 0.0441, so the printed p is consistent only for unrounded t above about 2.031.

The t distribution values were computed by numerical integration of the Student t density in a standalone script, and the kernel results are those produced by the desk verification tools.

Discrepancies observed in the printed values but not counted toward the verdict (all derived from printed counts and percentages):

- Table 2, Sample 1, gender rows: the counts 8,244, 17,492, 397 and 301 sum to 26,434, which is 98 below the stated N = 26,532. The Unknown row prints 1.5 percent, while 301 of 26,532 is 1.13 percent.
- Table 2, Sample 1, race rows: the counts sum to 26,472, which is 60 below N. The Unknown count of 3,398 is 12.81 percent of N, printed as 13.0.
- Table 2, Sample 1, age rows: 8,132 of 26,532 is 30.65 percent, printed as 30.9. The Married count of 13,413 is 50.55 percent, printed as 50.7.
- Results text and Table 3: the text gives NL White as 89.3 percent of Sample 2; 223 of 248 is 89.92 percent, which matches Table 3's 89.9.
- Results text and Table 2: the text gives Sum Sitting SD as 7.68 and Sum Active SD as 6.31; Table 2 prints 7.78 and 6.36. The means in the two places agree.
- Table 6 footnote and Methods state a two-tailed threshold of p < 0.007 for the demographic model. The Results describe the race-unknown result, p = 0.011, as a significant positive association. This is recorded as a discrepancy between a stated decision rule and a described result. It is not scored as a DECISION_P_MISMATCH defect because that kernel compares the reported p-value to alpha levels of 0.05, 0.01 and 0.005 and does not evaluate significance language.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each check: printed values enter, rounding bounds are applied, the test statistic or integer constraint is recomputed, and the result is compared with the printed value. No value in the diagram was read from a figure.

For the two GRIM checks, the counterfactual is the set of integer totals. A printed mean of 19.35 with n = 248 would have been impossible if no integer total from 4797.6 to 4800.0 existed; three totals do exist, so the printed mean is not excluded. The same reasoning gives three totals for 14.96.

For the regression check, the printed beta and interval imply a t near 2.46, and the printed t is 2.43. The value that would reproduce the printed p exactly is a t between about 2.42 and 2.44 at df 210, which lies inside the implied range.

For the race-unknown result, the recomputed two-sided p is 0.0108 at t = 2.57. The Methods threshold of 0.05 divided by 7 is 0.00714. By bisection, a t of about 2.71 at df 231 would produce p = 0.00714. The printed t of 2.57 does not reach that threshold, so the discrepancy in the paper is between the stated threshold and the described significance, not between the printed t and p.

Sensitivity to rounding is small for the checks above. The largest rounding-derived spread is in chk-5, where the printed p of 0.043 is consistent only for unrounded t above about 2.031.

## Falsification Checks & Alternative Explanations

Each check records a methods quotation as its required falsification field. For the GRIM checks the methods quotation defines Sum Practice and Sum Days as counts of sessions and days, so integer totals apply. The alternative that the mean was computed on a winsorized series was tested by source reading: Table 3 has no winsorized row, and the winsorized series appears only in Table 2 and the Sample 1 analyses. For the regression check the methods quotation states that standardized betas were computed with the lm.beta function in R, which is consistent with the interval and t values printed. An alternative explanation for the small gap in chk-3 is rounding of the beta and interval endpoints; the rounding bounds above include the printed t.

For the two nhst checks, the methods quotation sets the test as two-tailed, so the tails parameter was set to 2. An alternative explanation for chk-5 is a one-tailed calculation, which would halve the p-value; that alternative is not consistent with the printed 0.043, so it was not adopted.

For the discrepancy about the race-unknown result, the alternative explanations are that the stated threshold of 0.007 is a typographical error, or that the significance language refers to the uncorrected 0.05 level. The paper does not state which applies. No conclusion about which is intended is drawn here, and the item is not counted toward the verdict.

The count and percentage differences in Table 2 may reflect rounding, unlisted categories, or print errors. The paper does not explain them. They are listed as observed differences only.

## Limitations & Scope of Verdict

This audit covers five deterministic recomputations and a set of printed-value consistency checks on one paper. It does not refit the regression models, because the raw data and analysis code (the paper cites an Open Science Framework repository) were not accessed and were not part of the cached source. The supplementary tables (Supplemental Tables 1 to 10) are cited in the text but were not in the cached JATS, so sensitivity analyses reported there were not checked.

The ClinicalTrials.gov record for NCT04426318 was cached but not compared with the paper's registered outcomes; no registry-endpoint check was run.

The verdict REPRODUCED_CLEAN means that the five recomputed quantities are consistent with their printed values within rounding, as recorded by the verification tools. It does not state that the analyses are valid, that the causal interpretation is supported, or that the study design supports the conclusions. The paper itself states that the associations are correlational.

The discrepancies listed under Deterministic Forensic Verification were observed and are reported, but they were not scored, because the kernels used here do not evaluate them. A reader who wants them evaluated would need the raw counts and the authors' Bonferroni rule applied to each table.
