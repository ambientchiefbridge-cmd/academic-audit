# Audit Report: Influence of Pre-treatment CA 125 Levels on Survival Outcomes Across Ethnic Groups in Ovarian Cancer Patients.

- Work ID: `nutr-pmc13496472`
- Track: `nutrition-epi`
- PMCID: `PMC13496472`
- Journal: Journal of community hospital internal medicine perspectives

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML of the article, `pmc_pmc13496472` (`jats_xml`), whose SHA-256 is recorded in `source_snapshot.json`. The study is a population-based retrospective cohort of 16,466 US patients diagnosed with ovarian cancer between 2010 and 2017, drawn from the SEER 18 registries (November 2020 submission). Crude and adjusted Cox proportional hazards models were fitted for overall mortality (OM) and cancer-specific mortality (CSM). Variables with univariate P < 0.1 entered the multivariate models. The Methods state that analyses were run in STATA 18 and that the significance threshold is P < 0.05.

The article contains four tables. Table 1 gives the cohort's characteristics. Table 2 gives crude hazard ratios, Table 3 gives adjusted hazard ratios, and Table 4 gives interaction hazard ratios for CA-125 level by race. The article has no figures in the XML. The audit covers the counts, percentages, hazard ratios and confidence intervals printed in the tables, the footnotes, and the Abstract, Results and Discussion text.

## Audited Claims & Verbatim Quotes

Table 1 reports 13 blocks of counts and percentages against the total 16,466. Each block was tested on its own: the counts were summed against the total and each printed percentage was recomputed as count divided by 16,466 and compared at two decimals. Every block sums exactly to 16,466 and every printed percentage reproduces.

Two printed hazard ratios do not fit their intervals. The first is in Table 2, in the cancer-related mortality column for the year 2016. The table prints "2016 0.93 (0.85–1.02) 0.91 (0.93–1.00)". The point estimate 0.91 lies below its own printed interval, which starts at 0.93. The log-scale midpoint of the interval is 0.96 (derived, the square root of 0.93 times 1.00, which is 0.9644).

The second is in Table 3, in the overall mortality column for age 40–59, printed as "1.15 (1.10–1.32) *". The log-scale midpoint of that interval is 1.205 (derived, the square root of 1.10 times 1.32), not 1.15.

The Results text quotes 23 hazard ratio and confidence interval pairs (13 crude, 8 adjusted and 2 interaction). Each one matches the corresponding table value. Examples are the crude overall-mortality HR for distant stage, "7.79 (95% CI 6.97–8.69)" against Table 2, the adjusted overall-mortality HR for age 80 and over, "2.59 (95% CI 2.22–3.02)" against Table 3, and the Table 4 interaction HRs for borderline CA-125 in Hispanic patients, "5.71 (95% CI 1.49–21.94)" and "7.05 (95% CI 1.70–29.27)". The Results text also states the cohort percentages "61.0%", "68.2%", "14.7%", "65.1%", "88.6%", "99.3%" and "81.1%". Each of these rounds from the corresponding count in Table 1.

## Deterministic Forensic Verification

Sealed checks: 15. Of these, 13 are `contingency` checks with `reported_percentages`, one per printed block of Table 1 (REPRODUCED_CLEAN, each summing to 16,466). The remaining two are findings, both `table_ratio_and_subgroup` checks in log_ratio_ci_midpoint mode: `chk-t2-2016-csm-estimate-outside-ci` (point outside CI) and `chk-t3-age40-59-om-ci-asymmetry` (estimate off the centre of its CI). The overall verdict is FINDING_CONFIRMED.

Row count run by the kernel: 184 hazard ratio and CI pairs across Tables 2, 3 and 4 (88 in Table 2, 88 in Table 3, 8 in Table 4) were run through `log_ratio_ci_midpoint` by script, using the same kernel function. Two were flagged and both are sealed: the 2016 CSM row in Table 2 (point outside CI and log-asymmetry) and the 40-59 OM row in Table 3 (log-asymmetry, z of 1.00 as derived by the kernel). All other pairs passed. The III other row in Table 4 (6.53e-18 and 4.30e-20) prints no CI and could not be tested.

Table 1 blocks: 57 printed rows in 13 blocks, run through `verify_contingency` as reported_percentages. All 57 counts and 57 percentages reproduce, and all 13 block sums equal 16,466. Three blocks have rounded percentages whose printed sums are 100.01 (living area), 99.99 (tumor grade) and 99.99 (CA-125 level). These are rounding artefacts. Each printed value is reproduced exactly when the count is divided by 16,466.

Checks that passed by hand. The Results text percentages were recomputed from Table 1 counts and match. The Results HRs and CIs match Tables 2 and 3 and Table 4, as listed above.

Severity. Both findings are tier2_table_arithmetic. They do not affect the headline findings: the text describes the year-of-diagnosis rows only as non-significant and does not cite the 2016 estimate, and the paper's conclusions on stage, race and CA-125 do not use the age 40-59 estimate.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: the 2016 CSM HR 0.91 and its CI 0.93 to 1.00, and the neighbouring 2015 row, 0.96 (0.88–1.05), and 2017 row, 0.92 (0.83–1.02). Derived values: the geometric midpoint 0.964, which rounds to 0.96, and the asymmetry z of 3.13 (derived by the kernel). Containment would hold if the printed estimate were at least 0.93, or if the printed lower limit were at most 0.91. The kernel's half-step tolerance at two decimals is 0.005. The gap between the estimate and the lower limit is 0.02, which is larger than the combined tolerance of 0.01, so the containment failure is not a rounding effect.

A benign-alternative rerun with `asymmetric_method_disclosed` set to true still flags the containment failure (point_outside_ci), so the result does not depend on the interval method. A point estimate outside its own interval cannot be produced by a profile-likelihood or a Wald interval. A lower limit of 0.83 would give a midpoint of 0.911 and close the row (derived).

For the Table 3 row, a lower limit of 1.00 in place of 1.10 gives a midpoint of 1.149, which rounds to the printed 1.15 (derived). With that lower limit the single star on the row also fits the footnote, whereas the printed interval implies a Wald p of about 0.003. Which printed value is wrong cannot be determined from the article.

## Falsification Checks & Alternative Explanations

Alternative 1, rounding. Under the printed precision the estimate lies between 0.905 and 0.915 and the lower limit between 0.925 and 0.935. These ranges do not overlap, so no rounding combination brings the estimate inside the interval.

Alternative 2, asymmetric interval method. The Methods do not state the interval method. The containment failure holds under any interval method, so this alternative does not clear the Table 2 check. The Table 3 row would pass if an asymmetric interval method were declared. No such method is disclosed, and the other 87 Table 3 intervals are all centred on their estimates within rounding, which is what log-scale Wald intervals from a Cox model give. One row from a different method is therefore not a supported reading, and the row is sealed.

Alternative 3, a transcription error in the table. This is not testable from the article. The printed value 0.91 equals the 2013 row's CSM estimate in the same column. Its interval is 0.84 to 1.00 and includes 0.91. The 2016 row's interval is the only one printed in this column that excludes its estimate. The report records both rows and makes no claim about how the value was entered.

Unsealed observations (reported, not sealed):

1. Table 2, crude CSM, Radiation "Yes": 0.29 (0.23–0.36) repeats the value of the Surgery row, while the overall mortality value for the same Radiation row is 1.65. Both rows pass the midpoint check and no kernel check tests a repeated value, so it is reported and not sealed.
2. Significance markers with no printed p (kernel cannot test markers): Table 2 CSM 2013, 0.91 (0.84–1.00), has no star, but the Wald p from the printed interval is about 0.034, which the footnote would mark "*". Table 2 CSM 2016 has no star, and its Wald p from the printed interval is about 3.5e-7, which would be "**". Table 3 OM, Clear cell, 1.73 (1.50–2.00), has no star, and its Wald p is about 8e-14, which would be "**". Table 3 OM age 40-59 has "*" where the Wald p is about 0.003. No printed statistic or p value exists for these rows, so the footnote markers are reported and not sealed.
3. Table 2 CSM rows for Malignant brenner and Carcinoma both print 7.57 (6.57–8.73). The kernel passes both rows. A duplicated value is not a kernel failure, so it is reported and not sealed.
4. Table 4, III other: OM 6.53e-18 and CSM 4.30e-20 have no CI and no reference label beyond the row label. They cannot be tested.
5. The interaction estimates in the text for non-Hispanic Black patients with elevated CA-125 ("not significantly associated") are consistent with Table 4, where the CIs (0.69–1.43 and 0.60–1.29) include 1.

## Limitations & Scope of Verdict

The verdict covers the printed tables, footnotes and text of the article XML. The SEER 18 extract, the analysis code and the STATA output were not retrieved, so the models cannot be re-fitted. The conclusions of the article about racial disparities and CA-125 are not evaluated. The audit does not check the claims in the Discussion about literature. The findings are one point estimate that lies outside its own printed interval and one that is off the centre of its interval. The marker and duplicate-row observations are listed as unsealed because the kernel cannot test them, and the remaining HR rows reproduce.
