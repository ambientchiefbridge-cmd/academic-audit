# Audit Report: Cigarette Smoking and Risk Perceptions During the COVID-19 Pandemic Reported by Recently Hospitalized Participants in a Smoking Cessation Trial

- Work ID: `appl-pmc8183588`
- Track: `applied-econ`
- DOI: `10.1007/s11606-021-06913-3`
- PMCID: `PMC8183588`
- Journal: Journal of general internal medicine

## Target Work & Canonical Source Anchors

The paper is a cross-sectional survey of 694 current and former daily smokers who had been hospitalized before the pandemic and enrolled in the Helping HAND 4 trial (NCT03603496). The survey was administered from May 18 to July 16, 2020, to 1257 eligible parent-study participants, and 694 completed it (55%, as printed). The audited sources are:

- `pmc_pmc8183588` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8183588&retmode=xml` (SHA-256: `9dbb373c559026fc72049250e4db9560c5d7cab290b1e83fe5fad7e7318db4f0`)
- `ctgov_nct03603496` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03603496` (SHA-256: `7a9b6566f55449e2ffa2d700c80049a2a41b2b93bbfca7dd9a797c9b50f473c0`)

The supplementary material (ESM 1, DOCX) was not retrieved, so Supplemental Table 1 and Supplemental Figure 1 are not tested. Figure 2 and Figure 3 were not read for counts. Every value below is printed in the JATS XML or the registry record, or is derived from printed values as stated.

## Audited Claims & Verbatim Quotes

The Results text and Table 1 give the survey-time tobacco-use counts as follows. The source text reads: "457 of respondents (66%) reported past 7-day cigarette smoking, 46 (6%) reported past 7-day e-cigarette use, and 214 (31%) reported neither (Table 1)." Table 1 prints the same counts under the header "Tobacco use status (at time of survey during COVID-19)": cigarette smoker 457 (66), e-cigarette user 46 (6), neither 214 (31), declined 7 (1).

Other audited passages were the sample composition in Table 1 (sex, race/ethnicity, education, study site and the income-change question), the COVID-19 history rows, the January 2020 tobacco-use rows, the quitting breakdown ("45 (11%, 95% CI, 8-14%) reported not smoking ... 43 (10%) neither smoked nor vaped; and 2 (0.5%) vaped only"), the relapse sentence ("Of 258 respondents who were not smoking in January 2020, 71 (28%, 95% CI, 22-34%) resumed smoking"), and the response-rate sentence ("Of 1257 participants available for this study, 694 (55% response rate) completed the supplemental survey"). The quotes in the bundle were extracted from the cached JATS XML; the tool renders en dashes as hyphens in the quoted text, and no bound value depends on a range.

Table 2 and Table 3 print adjusted odds ratios with 95% confidence intervals and p values. Their quoted text was checked against the printed values as described below.

## Deterministic Forensic Verification

Thirteen contingency checks were sealed, covering 34 printed rows. Twelve checks reproduce. One check fails: the survey-time e-cigarette row.

Passing checks, all run on the printed denominator of 694 unless stated: the sex split (280 and 414; 40% and 60%), the race/ethnicity split (543, 98, 42 and 11; 78%, 14%, 6% and 2%), the education split (368, 225 and 101; 53%, 32% and 15%), the study-site split (270, 183 and 241; 39%, 26% and 35%), and the income-change split (305, 48, 317 and 24; 44%, 7%, 46% and 3%). The four splits and the income split sum exactly to 694, and every printed percentage equals the exact value rounded to the printed decimals. The COVID-19 history percentages (13 at 2%, 63 at 9%, 35 at 5%, 95 at 14%), the January 2020 tobacco rows (427 at 62%, 48 at 7%, 238 at 34%, 12 at 2%), the survey-time cigarette, neither and declined rows (457 at 66%, 214 at 31%, 7 at 1%), the quitting breakdown (45 equals 43 plus 2, with 11%, 10% and 0.5% of 427), the relapse share (71 of 258 is 28%) and the response rate (694 of 1257 is 55%) also reproduce.

The e-cigarette row at enrollment prints 46 with 7% of the same 694, and 6.63% rounds to 7%, so that row reproduces.

Failing check: the survey-time e-cigarette row prints 46 with 6%. The exact value is 46 divided by 694, which is 6.63%, and that rounds to 7% under both half-up and half-even rounding. The printed 6% is reproduced only by counts of 39 to 45 over 694 (5.62% to 6.48%). The count 46 is printed in both the Table and the Results text, so the table and the text agree with each other and not with the printed denominator. The check is sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY with severity tier 2 (table arithmetic) and does not affect the headline.

Benign alternatives were rerun, as required before sealing a failing check. The denominators 671 (the n of the perceived-risk model), 687 (694 minus the 7 respondents who declined), 423 and 427 (the smokers in January 2020) and 1257 (the parent-study participants available) give 6.86%, 6.70%, 10.87%, 10.77% and 3.66% for the count 46. None reproduces 6%. Reproducing 6% from 46 would need a denominator between 708 and 836, and no such total is printed in the paper. Rounding by truncation would give 6%, but the same table prints 12 of 694 (1.73%) as 2%, which is rounding and not truncation, so truncation does not explain the printed value.

Rows run and sealed: 34 printed rows were run. They were sealed as 12 passing checks plus one failing check, which is the number of checks in the bundle (13). Rows run but not sealed are listed in the Falsification section.

The paper's count-only reconciliations were also checked and reconcile: 1409 enrolled minus 40 deaths, 45 withdrawals and 67 without valid contact gives 1257, and 1021 texted plus 236 phoned gives 1257. These are count sums without printed percentages, so they are not tested as checks.

Table 2 and Table 3 adjusted odds ratios were recomputed by hand for all 25 printed rows. Each estimate was checked against the geometric midpoint of its printed interval, and each printed p value was compared with the p value implied by that interval on the log scale, with the rounding of every printed value taken into account. All 25 rows are consistent with a Wald-type log-scale interval. For example, Table 3 female sex gives a range of 0.0038 to 0.0045 against the printed 0.004, and Table 3 black non-Hispanic gives 0.870 to 0.895 against the printed 0.89. The paper does not state the interval method, and the regression kernel works on the linear scale, so these rows were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the single arithmetic path. The printed count of 46 divided by the printed sample of 694 gives 6.63%, which prints as 7%. The printed 6% would correspond to a count between 39 and 45 over the same sample, or to a denominator between 708 and 836 for the count of 46.

Sensitivity was tested only on the denominator and the rounding rule, which are the two parameters the printed value can depend on. No other stated denominator changes the conclusion. The decision for this check does not depend on the choice of half-up or half-even rounding. The finding does not reach the abstract, the key results, the conclusions or the perceived-risk, quitting and relapse results, which are all reported from other rows.

The printed value that would reproduce the stated percentage is therefore either a count of 39 to 45, or a denominator of 708 to 836. Which printed number is wrong cannot be determined from the printed values alone. The enrollment row of the same table pairs the same count of 46 with 7%.

## Falsification Checks & Alternative Explanations

The Methods define the survey-time question as "Respondents were asked about past 7-day use of cigarettes and nicotine-containing e-cigarettes" and the tobacco-use rows as the answers to that question, so the e-cigarette row uses the same question and the same sample as the rows that reproduce. Table 1 footnotes were checked: footnote b (demographic factors assessed at enrollment), footnote c (years smoked and cigarettes per day, not used in modeling), footnote d (retrospective reporting of January 2020 use) and footnote e (survey dates). None of the footnotes describes missing data for the e-cigarette row. The table prints a separate declined row (7 at 1%) inside the same 694.

Alternative explanations considered. First, a different denominator: none of the printed totals reproduces 6% from 46. Second, rounding convention: half-up and half-even both give 7%. Third, a different count: the count 46 is printed in both the table and the text. Fourth, missing data: the paper prints no non-response for the e-cigarette question. The printed numbers therefore do not support 6%.

Inconclusive items, not sealed:

- Of 258 respondents not smoking in January 2020. Table 1 gives 694 minus 427 equals 267 respondents who did not report cigarette smoking in January 2020, which includes 238 neither, 12 declined and 17 e-cigarette-only users implied by the overlap. The paper does not state how 258 is derived, so the 258 denominator cannot be tested.
- Table 1 January 2020 rows: cigarette users (427), e-cigarette users (48), neither (238) and declined (12) overlap, and the overlap is not printed. The rows are not a partition, so their total was not tested. Their percentages reproduce individually.
- Interval estimates, such as 68% (95% CI 65-72%), 11% (8-14%) and 28% (22-34%). The numerators are not printed for these rows and the interval method is not stated, so the intervals cannot be recomputed deterministically.
- The abstract gives a mean age of 53, while Table 1 prints 52 (SD 12) at enrollment. Footnote b says age was corrected to the survey date for modeling, and the survey came a mean of 12 months after enrollment, so 53 fits age at the survey. This is not a mismatch.
- Table 1 places the stress and financial-worry rows under the enrollment header, while the Methods state that these covariates were assessed at the survey. The printed values cannot test the time point.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the JATS XML version of the paper. It does not cover the supplementary material, the figures read for counts, or any raw survey data, none of which was available to the audit. The finding concerns one printed percentage, its denominator and its count. It does not state whether the e-cigarette count or the percentage is the intended value, and it does not establish any cause for the difference. The sample is a non-population-based group of trial participants, and the audit does not test the representativeness of the sample. The Table 2 and Table 3 odds ratios were checked on the printed values only, under an assumed log-scale interval, and are reported as consistent, not sealed. The verdict is FINDING_CONFIRMED on a single arithmetic mismatch, with severity tier 2 and no effect on the headline results.
