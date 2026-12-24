# Audit Report: Compulsive Internet Pornography Use and Mental Health: A Cross-Sectional Study in a Sample of University Students in the United States

- Work ID: `psyc-pmc7835260`
- Track: `psych-behavior`
- PMCID: `PMC7835260`
- Journal: cross-sectional survey study (JATS metadata)

## Target Work & Canonical Source Anchors

The target is a cross-sectional online survey of undergraduate and graduate students at one private university. The authors report 1,031 analysed respondents, from 1,172 original responses, after exclusions. The survey used demographic items, items on pornography use, the 13-item modified Compulsive Internet Use Scale (mCIUS), an emotional and sexual states questionnaire (EmSS), and the 21-item Depression, Anxiety and Stress Scale (DASS-21). The sealed canonical source is the PMC JATS XML for PMC7835260, with SHA-256 `e07a9c3a5f66085684deb55690905cb8b6c52308747e7ea47878dbedbd4beee5`. No registry record applies to this study.

The supplementary tables (Supplementary Tables 1 and 2) and the supplementary figure (Supplementary Figure 1) are not in the cached source. The figure images (Figures 1 to 5) were not read, so no value in this report was read off a figure.

## Audited Claims & Verbatim Quotes

The audited claims are count reconciliations in the sample description and response breakdowns, which print both counts and percentages. Four were sealed. The first is the sex split: the Figure 1A caption reads "( N = 1031; Male: n = 347; Female: n = 684)". The second is the exclusion sequence, which ends with "was 1031 (out of the original 1172 total respondents, i.e., 88%)". The third is the form of pornography most often accessed, where the text reads "41 participants responded Other (please specify) , making up 8.4% of the total respondents to this question." The fourth is the first-exposure form, where the text reads "Of the total respondents, 33 (7.0%) selected Other (please specify)."

The regression tables and the chi-square tests on proportions were checked by hand and are reported below. The chi-square and regression values were not sealed for the reasons given in the Deterministic section.

The Methods sentence used as the falsification anchor is: "Chi squared or Fisher’s exact test were conducted, as appropriate, to analyze differences in proportions across various factors associated with pornography use."

## Deterministic Forensic Verification

Rows sealed: 4. Each is a `claim_consistency` check in mode `flow`, which tests that disjoint, exhaustive parts sum to a printed total. All four pass.

- chk-1, sex split: 347 + 684 = 1031, the printed N in the Figure 1A caption. Percentages in the Table 1 header reproduce: 347 / 1031 = 33.66% (printed 34%) and 684 / 1031 = 66.34% (printed 66%).
- chk-2, exclusions: the seven parts are the final sample 1031 and the exclusion counts 2, 4, 15, 73, 23 and 24. They sum to 1172, the printed original N. The exclusion counts sum to 141, which equals 1172 minus 1031. The printed 88% reproduces as 1031 / 1172 = 87.97%.
- chk-3, form accessed: 447 named responses plus 41 Other = 488, the printed N for that question in the Figure 2B caption. 41 / 488 = 8.40%, printed as 8.4%.
- chk-4, first-exposure form: 437 named responses plus 33 Other = 470, the printed N in the Figure 3 caption. 33 / 470 = 7.02%, printed as 7.0%.

The flow mode is exact, with no rounding tolerance. Each part and total is bound to a printed token in the cited passage.

Sibling-variable run for the sex-split conservation check. Before counting any conservation check, the same check was run on every sibling variable of Table 1. There are 16 male and female row blocks: age, class, online-only, transfer, semesters completed, living status, share room, and relationship status. Every male row sums to 347 and every female row sums to 684. Every printed percentage reproduces to one decimal. No sibling failed, so none is listed as a failure. These 16 rows were checked by hand and were not sealed row by row.

Rows run and not sealed. The following items were checked by hand and are not substantive checks.

- Male and female user counts. The printed 87.6% of 347 implies 304 males who used pornography, and the printed 40.9% of 684 implies 280 females. Each count is the only integer that prints as its percentage. Together they give 584, the count the text states for respondents who reported having used pornography. These counts are implied, not printed, so no kernel binding exists.
- Chi-square for sex and lifetime use. Using the implied counts in a 2x2 table with Yates correction gives 202.3, which matches the printed value. Without the Yates correction the value is 204.2, which does not match. The correction is not stated in the paper, so this result depends on an unstated choice and was not sealed.
- Chi-square for lifetime use versus never use, printed as chi-square(1, N = 1031) = 35.9. The paper does not state which test was used. Comparing 584 of 1031 with 447 of 1031 as if they were two separate samples, with Yates correction, gives 35.88, which matches the printed value. That reading counts each respondent twice (2,062 in total). A one-sample test of the same 584 and 447 against an equal split gives 18.2, or 17.9 with Yates correction. The p-value is below 0.001 on either reading. The row was not sealed because the test is not stated and no kernel mode covers it.
- Figure 5 sample counts. The sums 278 + 594 = 872, 250 + 226 = 476 and 124 + 407 = 531 all reproduce, but no percentages are printed for those splits, so they are not substantive.
- Methods of access. 8 Other responses of 488 is 1.64%, printed as 1.6%. This is a single count with a percentage, not a partition, so it is not substantive.
- Last-viewed distribution. The printed percentages 43.4, 20.1, 12.6, 9.4, 12.3 and 2.2 sum to 100.0. No counts are printed, so this is not substantive.
- mCIUS severity. The printed 16.6% and 40.4% sum to the printed 57.0%. No counts are printed, so this is not substantive.

Item with an ambiguous denominator, not sealed. The first-exposure exposure-occurred question reports 12 Other responses (2.6%). Both 12 / 458 (2.62%) and 12 / 470 (2.55%) print as 2.6%, and the paper does not state which denominator applies to that question. For that reason the check was not sealed.

Regression tables. Tables 4 and 5 print standardized beta, p and R2 for each DASS-21 model. No standard errors or t statistics are printed, so the regression_consistency mode tests only CI containment, and these rows are not substantive. Table 2 and Table 3 print factor loadings without standard errors and have no kernel mode.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, if the male count were 348 instead of 347, the parts would sum to 1032 against the printed 1031, a difference of 1, and the flow check would fail. The printed 34% admits male counts from 346 to 355 on its own, so the percentage does not fix the count. The sum check, together with the printed female count of 684, is what fixes it at 347.

For chk-2, a change of one in any exclusion count would make the parts sum to 1173 or 1171 against the printed 1172, and the flow check would fail. The printed 88% admits final samples from 1026 to 1037 out of 1172 on its own, so the percentage does not fix the count at 1031. The sum check does.

For chk-3, the printed 8.4% of 488 admits only 41 as the Other count (the range 40.75 to 41.24 contains one integer). A change of one in the named count (446 or 448) would make the parts sum to 487 or 489 against the printed 488, and the flow check would fail.

For chk-4, the printed 7.0% of 470 admits only 33 as the Other count (the range 32.7 to 33.1 contains one integer). A change of one in the named count (436 or 438) would make the parts sum to 469 or 471 against the printed 470, and the flow check would fail.

## Falsification Checks & Alternative Explanations

Category exclusivity. The sex split, exclusion sequence, and response-form categories are presented as disjoint groups, and their printed counts sum exactly to the printed totals. An overlapping reading would make some sums exceed the printed totals, which does not happen. The exclusive reading is therefore the one consistent with the printed values.

Denominator of the Other percentages. For chk-3 and chk-4, the paper describes the Other percentages as percentages of the total respondents to that question. The totals used (488 and 470) are the N values printed for those questions in the figure captions, so the denominator is stated.

Exclusion sequence. The exclusion counts are listed as sequential criteria. The sum of the excluded counts plus the final sample equals the printed original N only if each respondent is counted under one criterion. That is the reading the printed numbers support.

Test choice for the chi-square tests. The Methods say chi-square or Fisher tests were used "as appropriate" without naming the test or any correction for each comparison. The Yates-corrected value reproduces 202.3, and the uncorrected value does not. For 35.9, the two-sample reading with Yates correction reproduces the printed value and the one-sample goodness-of-fit reading does not. These alternatives are reported, and the chi-square results were not sealed on that basis.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the four sealed count-sum reconciliations: the sex split, the exclusion sequence, and two response-form breakdowns. Each checks that printed parts sum to a printed total, and each printed percentage reproduces by hand. The verdict does not assess the regression tables, factor analyses, DASS-21 severity percentages, the chi-square tests on proportions, or the mCIUS and EmSS item-level results. Those either print no standard errors or depend on unstated tests or on counts that are only implied.

The supplementary material and the figure images were not read. This audit makes no statement about the validity of the survey instruments, the sampling frame, or the conclusions drawn from the regressions.
