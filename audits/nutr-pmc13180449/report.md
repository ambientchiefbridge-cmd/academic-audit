# Audit Report: Rurality and long-term outcomes after critical illness.

- Work ID: `nutr-pmc13180449`
- Track: `nutrition-epi`
- DOI: `10.1093/annalsats/aaoag063`
- PMCID: `PMC13180449`
- Journal: Annals of the American Thoracic Society

## Target Work & Canonical Source Anchors

- `pmc_pmc13180449` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13180449&retmode=xml` (SHA-256: `3ddad2160cff870e0f0325946d50f6304234702bc00704d62d5bafa97195aaf0`)
- `ctgov_nct00392795` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00392795` (SHA-256: `ac7d39e385ec5b5a632a853d4e9fd4585c2bb69715747206f446511a2fc69e41`)
- `ctgov_nct00400062` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00400062` (SHA-256: `2408a7b1373d796639b3d50baae1f1419aa9fd701a3c58c1159172588d213fc5`)

The target is a 2026 Annals of the American Thoracic Society multicenter cohort study of 781 adults who survived critical illness, with the primary exposure being rurality coded by Rural-Urban Commuting Area (RUCA). Outcomes were disability in basic and instrumental activities of daily living, global cognition, executive function, and physical and mental health-related quality of life at 3 and 12 months. The cached record contains two data tables (Table 1, cohort characteristics; Table 2, regression associations), two figures, and a supplement reference (Figure S1). The two ClinicalTrials.gov records are listed as source anchors because the paper states that inclusion criteria were published for the parent cohorts. Figure images and the supplement were not in the cache, so no value was read from a figure image in this audit.

## Audited Claims & Verbatim Quotes

The audit tested the arithmetic internal to Table 1. Table 1 reports categorical counts with whole-number percentages for three variable groups, and each group's counts should sum to the cohort total of 781 with percentages that reproduce from the counts. The methods statement that categorical variables were summarized as number and percentage per category is the falsification anchor for these checks.

Quote for the hospital-type split, from which check 1 was built: "Civilian 636 (81) Veterans Affairs 145 (19)".

Quote for the discharge-location split, from which check 2 was built: "Home 456 (58) Facility 325 (42)".

Quote for the primary-diagnosis distribution, from which check 3 was built: "Sepsis or acute respiratory distress syndrome 236 (30) Cardiogenic shock, myocardial infarction, or dysrhythmia 134 (17)".

The methods anchor is the statement "for categorical variables, we used number and percentage per category," taken from the Statistical analysis section.

The paper's regression findings (Table 2, and the Discussion statements about the 12-month mental health result and the 12-month Katz ADL result) were read and compared with the printed intervals. They were not recomputed as checks, for the reasons given in the verification section.

## Deterministic Forensic Verification

All three checks use the contingency kernel with a single column. Each takes the printed category counts as rows, the cohort total of 781 as the column total, and the printed whole-number percentages with their denominator of 781. The counts and the total are printed; the percentages are printed; the audit derived the counts' sum and each percentage. No value was read from a figure.

Check 1 (Table 1, hospital type): the counts 636 and 145 sum to 781, the printed total. The derived percentages are 81.43 and 18.57, which round to the printed 81 and 19 at zero decimals. The kernel returned REPRODUCED_CLEAN with no anomalies.

Check 2 (Table 1, discharge location): the counts 456 and 325 sum to 781. The derived percentages are 58.39 and 41.61, which round to the printed 58 and 42. The kernel returned REPRODUCED_CLEAN.

Check 3 (Table 1, primary diagnosis at admission): the ten printed counts (236, 134, 128, 86, 83, 54, 22, 10, 10, and 18) sum to 781. The derived percentages are 30.22, 17.16, 16.39, 11.01, 10.63, 6.91, 2.82, 1.28, 1.28, and 2.30, which round to the printed 30, 17, 16, 11, 11, 7, 3, 1, 1, and 2. The kernel returned REPRODUCED_CLEAN.

The Table 1 medians and interquartile ranges, and the continuous-variable summaries, were not checked, because a median and an interquartile range do not determine a mean or a total count. The female sex row (318, 41%) was also not used as a check, because the complementary male count is not printed and would have to be derived.

Table 2 was examined but not recomputed as a check. For the odds-ratio rows the printed point estimates lie inside their intervals and sit at or within 0.01 of the geometric midpoint of the interval, which is consistent with a symmetric log-scale interval. The p values for the regression rows do not reproduce from the printed intervals under a single-coefficient Wald test, and the reason for that is covered in the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the contingency checks, a percentage is flagged only when it does not round to the printed value at the stated number of decimals. Under that rule the printed percentages in all three checks are reproduced, so no counterfactual count changes the verdict. For a whole-number percentage, the rounding interval is plus or minus 0.5 points. For hospital type, against the 781 denominator, a count of 629 to 636 rounds to the printed 81, so the printed count of 636 sits near the upper end of the range that reproduces the printed percentage; a count of 628 or fewer, or 637 or more, would have been flagged.

For the regression rows, the sensitivity question is different. A single-coefficient Wald p value is a function of the printed interval, so a reader can test whether the printed p is compatible with the printed CI. The derived values are shown in the falsification section. None of the regression p values changes a significance decision except the 12-month mental health row, and that row is explained by the methods, as described below.

## Falsification Checks & Alternative Explanations

The falsification anchor is the methods statement quoted above. It establishes that categorical variables were summarized by counts and percentages, which is the premise the three checks depend on.

Regression p values were compared with the printed intervals. The methods state that all continuous variables were allowed a nonlinear relationship with the outcome using restricted cubic splines, that robust standard errors were used, and that multiple imputation with 15 imputations and inverse probability of attrition weighting were applied. Under a spline model, a reported p value may be a global test across several spline terms, while the printed confidence interval describes a single contrast between the 25th and 75th percentile of RUCA. The paper states this explicitly for the 12-month Katz ADL result (global P = .03, with an interval that crosses 1.0). For the other regression rows the paper does not repeat the statement, but the same model is stated in the methods.

Using a normal approximation from the printed interval, the single-contrast Wald p values are as follows. Katz ADL at 3 months (OR 2.16, 95% CI 1.27 to 3.67) gives a log-scale z of 2.85 and p of about .004, against the printed .02. Katz ADL at 12 months (OR 1.25, 0.82 to 1.92) gives p of about .30, against the printed .03. The FAQ rows give p of about .12 at 3 months and .88 at 12 months, against printed .29 and .49. Among the linear rows, the Wald p values are .14 (RBANS, 3 months, printed .27), .86 (RBANS, 12 months, printed .95), .56 (Trails B, 3 months, printed .87), .88 (Trails B, 12 months, printed .56), .06 (SF-36 physical, 3 months, printed .08), .14 (SF-36 physical, 12 months, printed .31), and .71 (SF-36 mental, 3 months, printed .30). None of these pairs changes a significance decision at the .05 level, so none is counted under the rule for p mismatches that do not change a decision.

The one pair that does change a decision is the SF-36 mental component at 12 months: the printed difference is 4.18 with a 95% CI of -0.24 to 8.61, which includes zero, and the printed p is .03. The normal-approximation Wald p from the printed interval is about .06. The paper describes this estimate as significant and also as nonlinear, imprecise, and below the minimal clinically important difference. The most plausible explanation is the global spline test described in the methods, which a single-contrast interval would not reproduce. The printed table does not state which test produced the p value for this row, and the spline terms and covariance matrix are not printed, so the audit cannot verify the global test. Under the audit rules a p value that matches under a different test scheme the paper does not rule out is not a finding, and the paper does not rule this scheme out. The row is recorded here and not counted.

Two other notes were recorded. The Results describe the adjusted odds ratio of 2.16 as "2 times more likely" to have worse disability. An odds ratio is not a risk ratio, and the phrase overstates the printed quantity. This is a wording point, not a table value, and it is not counted. The two figures were not read, and the supplement (Figure S1) was not in the cache, so statements about those displays are not tested here.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for three contingency checks on the categorical counts of Table 1. The verdict says that these printed counts and percentages are arithmetically consistent with the printed cohort total of 781. It does not assess the regression models, the spline specification, the inverse probability weights, the imputation procedure, the choice of RUCA vintage, the selection of covariates, or whether the associations are causal.

The audit had no access to the individual-level data, the analysis code, the imputed datasets, the figures, or the supplement. Regression coefficients, odds ratios, and p values were not recomputed, because the printed inputs do not determine them. The discrepancies in the regression p values were compared against single-contrast Wald approximations only, and those approximations are not the paper's models. The Wald values given in this report are derived by the audit from the printed intervals and are not printed values.

The ClinicalTrials.gov records were retrieved as source anchors and were not used as a registry-comparison check, because the paper's registered and published primary outcomes were not compared in this audit. Discrepancies listed above were not counted; they are reported so a reader can check them against the published article.
