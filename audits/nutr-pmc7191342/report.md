# Audit Report: Patient Perceptions of Video Visits Using Veterans Affairs Telehealth Tablets: Survey Study.

- Work ID: `nutr-pmc7191342`
- Track: `nutrition-epi`
- DOI: `10.2196/15682`
- PMCID: `PMC7191342`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

The target is Slightam and colleagues' survey study of Veterans Affairs telehealth tablet users, published in the Journal of Medical Internet Research. The canonical source is the PMC JATS XML, recorded as `pmc_pmc7191342` with SHA-256 `ae4bbb066ab9bd09033bf244ea977803db0ca63ecbd6674347837a6f5dea803a` in `source_snapshot.json`. The editorial metadata records receipt on 2019-07-29, acceptance on 2019-12-19 and publication on 2020-04-15, with Gunther Eysenbach as handling editor.

The survey cohort is 764 baseline and follow-up respondents. A baseline-only column (530 respondents) appears beside it in Table 1. Table 1 gives demographics, Table 2 chronic conditions, Table 3 self-reported access barriers with a two-factor analysis, and Table 4 adjusted odds ratios for a preference for video appointments (N=558). The precheck reported four tables, two figures, zero retracted references and no prior-scrutiny notice. The two figure images were not read.

## Audited Claims & Verbatim Quotes

The following passages were extracted with `desk.py quote` and are the source locators used by the sealed checks.

- Respondent total: "Baseline and follow-up survey respondents (n=764)" (Table 1 header).
- Text denominators: "81.7% (624/764) of the respondents were men and 54.6% (412/754) lived in a rural location" (Results).
- Denominator rule: "The denominator for the proportions calculated is the total number of individuals with available data" (Table 1 footnote b).
- Unadjusted counts: "represents the unadjusted number of survey respondents" (Table 2 footnote a).
- Missing data: "the missing data rate was less than 5% for all variables included in the analyses; no adjustments were made for the missing data" (Methods).
- Mental health row under audit: "Any mental health condition 561 (73.1)" (Table 2).
- Mean age in text: "The mean (SE) age of the survey respondents was 56 (0.20) years" (Results), set against "Age (years) 58.6 (14.5)" in Table 1.

## Deterministic Forensic Verification

Sixteen checks were sealed in `proof.json`. Fifteen reproduce within rounding and one is the finding (chk-10). The sealed checks cover two Table 1 blocks whose denominators are printed (male, and rurality with the 754 total printed in the Results text), two Table 2 checks (the chronic-condition bands and the mental health row), eight Table 3 rows and four Table 4 odds ratios. Six further Table 1 blocks were recomputed outside the kernel, as described below.

Table 1 blocks: male (624 of 764) reproduces at 81.7 (chk-2), and rurality (412 of 754) reproduces at 54.6 (chk-5). Age (742), race (744), ethnicity (760), education (761), income (742) and hardship (757) use category-sum denominators that are not printed anywhere in the paper. The kernel binding rule cannot bind a derived sum to a printed cell, so these six blocks were recomputed outside the kernel and were not sealed. Each reproduces to one decimal over its category sum, which footnote b supports.

Table 2 chronic-condition bands (chk-9) sum to 764 and reproduce at 38.9, 44.4 and 16.8. The mental health row (chk-10) gives 561 / 764 = 73.43 percent against the printed 73.1. The miss is 0.28 point beyond the rounding bound of 73.15, and the kernel verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY.

Table 3 rows (chk-11 to chk-18) each have two counts whose sum equals the printed n, and each printed percentage reproduces. Table 4 rows chk-19 to chk-22 (VA technology use, substance use diagnosis, uncomfortable or uneasy, and total number of conditions) pass the log-scale CI midpoint and p-consistency test.

Rows recomputed outside the kernel and not sealed: the six overall-column Table 1 blocks with category-sum denominators; all 33 Table 2 count rows; the seven baseline-column blocks of Table 1, each reproducing with its category sum as denominator; and the other 21 Table 4 rows. The 21 Table 4 p values were recomputed from the printed CIs using the normal approximation implied by the CI width, with the odds ratio and each CI bound varied by 0.005. All 25 printed p values fall inside the resulting envelope.

Discrepancies seen and not counted:

1. Table 1 marital status. The counts 450, 287 and 17 sum to 754, but the printed percentages reproduce only over 764 (450 / 754 = 59.7, printed 58.9). Ten respondents are not assigned to a category and no missing category is printed. Over the 764 base the percentages reproduce, so this row was reported and not sealed.
2. Table 1 driving distance, 756 (98.9). 756 / 764 = 98.95 exactly to two decimals, which misses the rounding bound by 0.003 point. This is below the 0.2 point threshold.
3. Table 2 substance use disorder, 121 (15.9). 121 / 764 = 15.84 percent, a miss of 0.012 point. This is below threshold.
4. Results mean age, 56 (SE 0.20). Table 1 prints 58.6 (SD 14.5) for the same 764 respondents. At n=764 the printed SD implies an SE of 0.525, and the text SE implies an SD of 5.53. The mean and the spread both differ. The paper does not state which analysis the sentence uses, so this was not counted.

Near-threshold rows that reproduce: Table 2 TBI 34 (4.5) (exact 4.4503), PTSD 348 (45.5) (exact 45.5497), chronic band 128 (16.8) (exact 16.7539), drug use 63 (8.2) (exact 8.2461), and schizophrenia 21 (2.7) (exact 2.7487). Table 4 VA technology use p = .16 (central value 0.153) and total number of conditions p = .03 (central value 0.036) both reproduce only inside the envelope. No significance decision changes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the single failing row. Printed values are 561 and 73.1 with a respondent total of 764. The printed total is supported by the chronic-condition band sum in Table 2 (297 + 339 + 128 = 764) and by the Table 1 header.

Derived values: 561 / 764 = 73.43 percent. A printed 73.1 over 764 requires a count in the interval 558.07 to 558.81, which contains no whole number. The nearest counts give 558 / 764 = 73.04 (prints 73.0) and 559 / 764 = 73.17 (prints 73.2). Under the kernel tolerance (a row flags only when the derived and printed values differ by more than 2 times the half-unit, here 0.10 point), the mental health row differs by 0.33 point and flags. Under the same tolerance, the driving distance row (0.05 point) and the substance use row (0.06 point) do not flag.

Values printed in the paper are 561, 73.1, 764, and the Table 2 band counts. The 73.43 figure and the count intervals are derived. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The finding was rerun under each benign alternative the paper does not rule out.

- Alternative denominator. Scanning integer denominators from 500 to 899 for the count 561 gives one value that prints 73.1: 767. That base exceeds the 764 respondents shown in Table 1 and in the Table 2 band sum, so it is not a plausible base for this table.
- Alternative count. Scanning integer counts from 500 to 599 over 764 gives none that prints 73.1.
- Alternative base from missing data. The Methods state that missing data were below 5 percent and not adjusted. Removing respondents from the base raises the percentage (561 / 753 = 74.5), so a smaller base cannot reconcile the printed 73.1.
- Weighted values. Table 2 footnote a states that the n (%) values are unadjusted. Weighted differences are in Multimedia Appendix 2, which is not in the cached text. The paper does not print a weighted value for this row, so the unweighted reading was tested.
- Footnotes. Table 2 footnotes a to d were read. None defines a different base for the mental health row.

No benign alternative passes under the plausible bases. The finding is therefore recorded with the 764 base stated. The data do not show which digit or which count was entered in error, and no intent is inferred.

## Limitations & Scope of Verdict

The verdict covers the arithmetic consistency of the printed tables and the printed CI and p values. The survey data were not available, so the logistic models in Table 4 were not refitted, and the poststratification-weighted analyses in Multimedia Appendix 2 were not available and were not tested. The two figure images were not read and no value was taken from them. The sealed checks total 16, with 15 reproducing and one finding. The finding is classed as table arithmetic (tier 2) and is marked as not affecting the headline result, because the Results text does not restate the mental health row and Table 4 does not use that row as a variable. The verdict is limited to the printed values in this article.
