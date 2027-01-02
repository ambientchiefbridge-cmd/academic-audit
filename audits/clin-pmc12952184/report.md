# Audit Report: Effectiveness of behavioural tobacco cessation interventions with and without pharmacotherapy among people living with HIV in Viet Nam: a three-arm pragmatic randomised controlled trial.

- Work ID: `clin-pmc12952184`
- Track: `clinical-trials`
- DOI: `10.1016/s2214-109x(25)00451-6`
- PMCID: `PMC12952184`
- Journal: The Lancet. Global health

## Target Work & Canonical Source Anchors

- `pmc_pmc12952184` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12952184&retmode=xml` (SHA-256: `e055157c59b24695295a10902a43fce4d54cbdcbbfdc99bbe53970d04cffce10`)
- `ctgov_nct05162911` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05162911` (SHA-256: `b813ada1fd96b0408f1f257d3816b8382dffd8394328d0f64ab958316a110bfc`)

The article is an open-label, three-arm pragmatic randomised controlled trial in 13 outpatient HIV clinics in Hanoi, Viet Nam, registered as NCT05162911. Of 672 randomly assigned adults, 221 were allocated to proactive Quitline referral, 225 to six tailored counselling sessions plus text messages, and 226 to the same counselling plus 6 weeks of 2 mg nicotine gum. The primary outcome is carbon monoxide-confirmed 7-day point-prevalence abstinence at 6 months, analysed by intention to treat with conditional logistic regression, a clinic fixed effect, and Tukey adjustment for the three pairwise comparisons. The audited sources are the JATS full text and the cached ClinicalTrials.gov record. The trial flow figure is an image and was not retrieved. The supplementary PDF listed in the media manifest was not retrieved. No value in this report was read from a figure.

## Audited Claims & Verbatim Quotes

The audit covers every printed count and percentage in Tables 1, 2 and 4, the percentages in the Results text, the pairwise odds ratios and confidence intervals in Tables 3 and 5, the participant-flow sentence, and the raw subgroup means of Table 1. The Table 1 rows that fail are quoted below in the form the source prints them.

- Table 1, gum column: "Men 212 (96%) 217 (96%) 218 (97%) 647 (96%) Women 9 (4%) 8 (4%) 8 (3%) 25 (4%)".
- Table 1, education: "Less than high school 96 (44%) 108 (48%) 90 (40%) 294 (44%)" and "Vocational training, college, university, or graduate degree 45 (20%) 37 (16%) 42 (18%) 124 (18%)".
- Table 1, income and marriage: "Household income ... in the past 12 months* 192 (88%) 200 (91%) 197 (88%) 589 (88%)" and "Married 117 (53%) 120 (53%) 129 (57%) 366 (55%)".
- Table 1 footnote: "The sample for household income is 662 because ten participants had missing data."
- Results, Quitline and counselling paragraph: "393 (98%) in the Counselling + SMS and Counselling + SMS + gum groups received text messages during the trial period, and 317 (79%) of them reported that they usually or always read those messages."
- Results, participant flow: "Initial screening yielded 1678 patients who met the criteria as a current smoker (figure). Among these patients, 828 declined to receive further information about the study (figure). The final study cohort consisted of 672 participants."

## Deterministic Forensic Verification

Counts. The script that ran the rows counted 89 printed count and percentage pairs (Tables 1, 2 and 4 and the Results percentages). 78 reproduce within the half unit at the printed decimals. Eleven do not: six are sealed as findings, three are the per-arm household-income percentages and two are the text-message percentages, which are not sealed (see the falsification section). Five raw subgroup means were tested as weighted means with the arm n values as weights: age (weighted 44.40 against printed 44.4), cigarettes per day (14.53 against 14.5), nicotine dependence (4.87 against 4.9), years living with HIV (12.30 against printed 12.31) and waterpipe use per day among dual users (10.08 against 10.1). All five fall inside the rounding bounds. The printed 12·31 and 9·30 carry an extra decimal; this does not change any result.

Sums. Arm totals reproduce: 221 + 225 + 226 = 672 for sex, education, marriage, health, smoking-type and depression rows. Cigarette-only and dual users sum to the arm n in every column (for example 111 + 110 = 221). The Table 2 abstinence counts sum to 109 (28 + 40 + 41), and the Table 4 complete-case n of 543 equals 672 minus the 129 participants with missing outcome data (93 + 36).

Odds ratios. All six printed odds ratios lie inside their printed intervals. The geometric midpoints of the intervals (square root of lower times upper) are 1.4805, 1.6354 and 1.1045 for Table 3, and 1.3768, 1.5666 and 1.1383 for Table 5. For each odds ratio, the range of values its rounding allows overlaps the range of midpoints allowed by the rounding of its interval limits. No odds-ratio check was sealed.

P values. The six printed pairwise p values were not sealed. The Methods state that the analysis was adjusted with Tukey's method, and the nhst kernel tests unadjusted values only. Unadjusted Wald p values from the printed intervals are 0.23, 0.13 and 0.73 for Table 3 (printed 0.33, 0.17 and 0.91) and 0.34, 0.19 and 0.69 for Table 5 (printed 0.49, 0.26 and 0.88). A Tukey-family approximation for three means with infinite degrees of freedom gives 0.45, 0.29 and 0.94 for Table 3 and 0.61, 0.38 and 0.92 for Table 5. Neither set reproduces the printed values, and the conditional model's standard errors are not printed, so these values are reported as unsealed.

Sealed pass. The primary row of Table 2 (28, 40 and 41 abstinent of 221, 225 and 226, with 109 of 672) reproduces exactly and is sealed as REPRODUCED_CLEAN, with the intention-to-treat Methods sentence as its falsification quote.

Sealed findings. Six contingency checks returned CONTINGENCY_MARGIN_IMPOSSIBILITY. They are listed with their printed and exact values in the next section: the gum-column men and women percentages, the Quitline and gum education percentages, the total married percentage, and the household-income total against the footnote denominator of 662.

Participant flow. 1678 minus 828 is 850, not 672. The Results text does not state the other exclusions, so the 178 participants between the two printed numbers are not accounted for in the text. The flow figure was not retrieved, and this gap was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed check the printed count is divided by the printed denominator, and the result is compared with the printed percentage using the half unit at 0 decimals. The counts that would reproduce each printed percentage, and the bases that do, are as follows.

- Gum column, men: 218 of 226 is 96.46%. The printed 97% needs 219 or 220. The pair 219 and 7 (or 220 and 6) would reproduce both printed percentages on the column total of 226, so the printed counts and the printed percentages cannot both be correct as they stand.
- Gum column, women: 8 of 226 is 3.54%. The printed 3% needs 6 or 7. No base up to 226 prints 3% for 8 participants.
- Quitline, less than high school: 96 of 221 is 43.44%. The printed 44% needs 97 or 98, which would make the education block sum to 222 or 223. On a base of 220 all three Quitline education percentages reproduce (96 gives 43.6%, 80 gives 36.4%, 45 gives 20.5%), but the printed counts sum to 221. The check is sealed on the block sum of 221.
- Gum column, vocational: 42 of 226 is 18.58%. The printed 18% needs 40 or 41, and 41 would make the gum education block sum to 225.
- Total, married: 366 of 672 is 54.46%. The printed 55% needs a count from 367 to 372. Bases from 660 to 671 would fit the married row, but the hazardous-drinking total of 386 prints 57% only at a base of 672 (at 671 it gives 57.53%).
- Total, household income: 589 of 662 is 88.97%. The stated footnote denominator gives 89%, and the printed 88% needs a count from 580 to 585. On the header base of 672, 589 gives 87.65% and reproduces. The footnote states 662 for this row, so the header base is not the row's stated denominator.
- Results, text messages (not sealed): 393 of 451 is 87.14% against a printed 98%, and 317 of 393 is 80.66% against a printed 79%. On a base of 401, 393 gives 98.00% and 317 gives 79.05%, so one base reproduces both.

Tier. The five discrepancies in the gum column, the Quitline and gum education rows and the married total lie 0.54 to 0.58 points from the exact value and are labelled tier 3. The income total (0.97 points from the footnote-based value) is labelled tier 2. None of these percentages is an outcome used in the primary comparison.

## Falsification Checks & Alternative Explanations

Missing data. The Table 1 footnote states that ten participants had missing household-income data, so the income denominator is 662. The three per-arm income percentages (88, 91 and 88) reproduce on arm bases of 218, 220 and 224 (total 662), and on other splits of the same ten missing participants. They are therefore not sealed. The total 88% is the one income value that does not reproduce on the footnote denominator, and it is sealed on that basis. The paper does not state that the footnote denominator is wrong.

Gum column. The men and women percentages of the gum arm cannot both reproduce on the column total of 226. Bases of 224 or 225 fit the men row but not the women row at any base up to 226. The one-count adjustment described above would reproduce both printed percentages, so the sealed findings are about the printed counts and percentages together.

Education. On a base of 220 all three Quitline education percentages reproduce, but the block counts sum to the column header of 221, so the header is the denominator that the row is tested against. On 226 the gum education percentages reproduce except the 18% for vocational training, which is sealed.

Results text. The Methods state that "Receipt of, and interaction with text messages, was assessed with the use of the 3-month end-of-treatment participant survey." The number of survey respondents in the two counselling groups is not printed. A base of 401 respondents out of 451 reproduces both the 98% and the 79%. The same paragraph's 402 (89%) and 438 (97%) count counselling sessions, which the Methods say were documented by the counsellors for everyone assigned, so those rows do not fix the survey base. The wording "317 (79%) of them" suggests a base of 393, but the shared fit at 401 points to the survey respondents. Because the base is not stated, neither percentage is sealed.

Adjusted p values. The pairwise p values are described as Tukey-adjusted. They are not sealed, so no conclusion about statistical significance is drawn from them here. All six intervals contain their printed odds ratios, and the printed p values lie above the unadjusted values for all six comparisons, which is the direction a multiplicity adjustment would move them.

## Limitations & Scope of Verdict

This verdict covers the printed values in the article text and tables, checked against each other and against the stated denominators. It does not cover the trial flow figure, which was not retrieved, or the supplementary PDF, which was not retrieved. The ClinicalTrials.gov record was cached but no registry comparison check was run. Individual-level data were not available, so the conditional logistic models were not refit and the adjusted p values and intervals were not recomputed. The per-arm income denominators are not printed, so those percentages were tested only for consistency with the printed total of ten missing participants. The six sealed discrepancies all concern descriptive percentages in Table 1. The primary counts (109 of 672, 16%) and the odds ratios reproduce, and none of the sealed checks changes the primary comparison.
