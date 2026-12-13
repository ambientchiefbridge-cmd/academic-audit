# Audit Report: Factors associated with sexual and reproductive health stigma among adolescent girls in Ghana.

- Work ID: `psyc-pmc5880390`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0195163`
- PMCID: `PMC5880390`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5880390` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5880390&retmode=xml` (SHA-256: `03ddadb70e0fa2e48c2e97a7f4e07c3ad08e2ea94f6608f64d454537c9fdd587`)

The target is a cross-sectional survey analysis published in PLoS ONE in 2018. The analytic sample is 1,063 females aged 15 to 24 recruited at community and clinic sites in Accra and Kumasi, Ghana, as stated in the Methods. The outcome is a 20-item Adolescent Sexual and Reproductive Health Stigma Scale scored as a count of agreed items, with a published mean of 13.11 and SD 3.78. Table 4 reports four multivariable linear regression models with printed N values of 1057, 1053, 1005 and 1055.

The precheck on the cached XML found four tables, no figures, no trial registration identifiers, no supplementary files and no retracted references. The citation lookup in the precheck returned an HTTP error and checked zero references, so no citation claim is audited in this report.

## Audited Claims & Verbatim Quotes

The audit tested the printed subgroup means in Table 3 for four binary splits whose counts appear in Table 1, and the Model 4 estimates in Table 4 that the Abstract restates. Each quote below was obtained through the quote tool and is recorded in `proof.json` with its XPath.

- Table 3, pregnancy row (xpath `.//table-wrap[@id='pone.0195163.t003']`): "Ever pregnant Yes 13.35 0.043 No 12.88".
- Table 3, city row (xpath `.//table-wrap[@id='pone.0195163.t003']`): "City Accra 13.54 0.000 Kumasi 12.69".
- Table 3, religion row (xpath `.//table-wrap[@id='pone.0195163.t003']`): "Religious affiliation Muslim 13.73 0.046 Christian/Other 13.03".
- Table 3, insurance row (xpath `.//table-wrap[@id='pone.0195163.t003']`): "Health insurance status Insured 13.18 0.300 Uninsured 12.90".
- Table 4, Model 4 sexual intercourse row (xpath `.//table-wrap[@id='pone.0195163.t004']`): "-1.32 (-2.10, -0.55) **".
- Table 4, Model 4 pregnancy row (xpath `.//table-wrap[@id='pone.0195163.t004']`): "1.53 (0.51, 2.56) **".
- Results text, Methods: "Our analytic sample included 1,063 of the 1,080 participants (98.5%) who completed 60% or more of survey items, including all SRH stigma items."
- Results text, item agreement: "15 of the 20 items having >60% agreement."
- Results text, sub-scales: "mean sub-scale scores highest for enacted stigma (4.55, SD 1.82, range 0-7) and similar for internalized (4.28, SD 1.42, range 0-6)".
- Methods, item counts: "Internalized Stigma 6-items; Enacted Stigma 7-items; Stigmatizing Lay Attitudes 7-items".

The Table 2 item rows, the Table 1 counts and the Table 4 footnotes were also extracted and used in the derived computations below.

## Deterministic Forensic Verification

Six kernel checks were run; the seal step records their verdicts. Four are `table_ratio_and_subgroup` checks in the `subgroup_weighted_mean_conservation` mode. Each takes the two printed subgroup means and counts from Tables 1 and 3, computes the sample-weighted mean, and compares it with the printed total mean of 13.11 using the kernel's 0.01 tolerance for 2-decimal means. The total N of 1063 equals the subgroup counts in all four splits, so no missing-data adjustment was used.

- Ever pregnant (522 / 541): weighted mean 13.1108, gap to 13.11 +0.0008. Clean.
- Accra / Kumasi (536 / 527): weighted mean 13.1186, gap to 13.11 +0.0086. Clean.
- Muslim / Christian-other (129 / 934): weighted mean 13.1149, gap to 13.11 +0.0049. Clean.
- Insured / uninsured (807 / 256): weighted mean 13.1126, gap to 13.11 +0.0026. Clean.

Two `regression_consistency` checks confirmed that the Model 4 point estimates for sexual intercourse (-1.32) and pregnancy (1.53) lie inside their printed 95% intervals. No standard error or t statistic is printed, so the kernel did not test the interval width.

Derived checks outside the kernel verdicts. These use printed values only and are labelled as derived. (a) The 20 Table 2 item percentages were recomputed as agree n divided by (agree n plus neutral/disagree n). All 20 reproduce to the printed 2 decimals, with the largest absolute difference 0.005 (item 15). (b) The sub-scale means equal the sums of item agreement proportions: items 1 to 6 give 4.2803 (printed 4.28), items 7 to 13 give 4.5545 (printed 4.55) and items 14 to 20 give 4.2773 (printed 4.28). The printed full-scale mean 13.11 equals the sum of the three values (13.1121). (c) For all 43 Table 4 rows, the midpoint of the printed interval differs from the printed beta by at most 0.005, consistent with symmetric intervals. (d) Using the interval-implied SE and a two-sided normal p, 43 of 43 rows agree with the printed significance stars. These p values are approximations and do not reproduce the clustered standard errors.

The text statement that 15 of the 20 items exceed 60 percent agreement does not match Table 2. Counting items whose printed agreement exceeds 60 percent gives 14 (items 1, 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 17 and 18). This is recorded as a discrepancy and is not counted in the verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is arithmetic conservation: a total mean must equal the weighted average of its subgroup means within rounding. For the four exact-N splits the weighted means lie between 13.1108 and 13.1186, all inside the 0.01 tolerance around 13.11. The Accra and Kumasi split has the smallest margin, 0.0014. A shift of about 0.0014 in the weighted mean would have moved that split outside tolerance, so the check is sensitive to the printed second decimal.

The ever-had-sex split has 1056 printed cases (725 and 331), not 1063. Its weighted mean over those 1056 cases is 13.0920, a gap of -0.0180 to the printed total, which is outside the 0.01 tolerance. The paper does disclose that participants who completed 60 percent or more of items were included. Under that disclosure the seven cases can be treated as missing. For the printed total of 13.11 to hold, those seven cases would need a mean between 14.32 and 17.35 (derived from the rounding bounds of all printed values). This lies inside the 0 to 20 score range, so the printed numbers do not conflict with the total. The check was therefore not counted as a defect.

For the regression rows, the interval-implied standard error for age falls from 0.0740 in Model 3 to 0.0383 in Model 4, a ratio of 1.93. The Model 4 three-star annotation on age depends on that smaller value. The paper states that a recruitment-site cluster effect was used, but the cluster-robust variance cannot be reproduced from printed values, so this shift is recorded as an observation only.

## Falsification Checks & Alternative Explanations

Each kernel check carries a methods quote, which is the statement that the analytic sample is 1,063 participants or, for the regression checks, the statement that a multivariable linear model with a recruitment-site cluster effect was fitted. Alternative explanations for the subgroup results were considered in turn. Rounding of the printed means can explain every gap in the four exact-N splits, since all four gaps fall inside the tolerance. Missing data can explain the ever-had-sex mismatch, because the Methods disclose a completion threshold of 60 percent of items. Item-level missingness is visible in Table 2, where the denominators range from 1050 to 1062.

Several text-to-table discrepancies were observed and are not counted in the verdict. First, the Results paragraph labels the 4.55 sub-scale as enacted stigma with range 0 to 7 and the 4.28 sub-scale as internalized stigma with range 0 to 6. Table 2 labels 4.28 as enacted and 4.55 as internalized, and the item sums above match Table 2's grouping. Second, the Methods list six internalized items and seven enacted items, but Table 2 has six enacted items (1 to 6) and seven internalized items (7 to 13). Third, the Methods describe the everyday discrimination score as six-point items summed over five questions, which would give a range of 5 to 30, while the text and Table 1 give 0 to 25. Fourth, the Methods and the Results paragraph give the stressful-life-event index a range of 0 to 9, while the Table 1 footnote gives 0 to 14. Fifth, the Results report the analytic sample as 98.5 percent of 1,080, but 1,063 divided by 1,080 is 98.43 percent. Sixth, the Methods describe the stigma score range as 0 to 20 and the Results describe it as 1 to 20.

The family-planning item range is reported in the text as 31 to 65 percent. The printed values for items 3, 9, 10, 15 and 16 are 61.25, 45.37, 65.37, 31.39 and 46.37, which match that range after rounding. The text range for abortion items, 64 to 92 percent, also matches items 2, 8, 14 and 17.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the four subgroup-mean splits and the two Model 4 interval checks listed in `proof.json`, plus the derived arithmetic summarized above. It does not cover the full regression tables, because the printed tables contain no standard errors, no variance-covariance matrix and no description of the cluster-robust estimator. The regression checks confirm only that each point estimate lies inside its printed interval.

No raw survey data, analysis code or supplementary file was available. The precheck found no supplement files, so the audit relies on the printed tables and the JATS XML text. Reference-level citation checks were not completed because the lookup failed. The Table 1 and Table 3 p-values for the binary splits were not recomputed, because group standard deviations are not printed; the pooled overall SD of 3.78 would give approximate values only and was not used as a verdict input.

The discrepancies listed above are recorded for the reader and were not counted as defects. They concern the text, the item counts and the score ranges, not the printed table numbers that the kernel checks use. Changing the classification of any of them would not alter the subgroup-mean or interval results.
