# Audit Report: Effect of flipped classroom approach in the teaching of a hematology course

- Work ID: `educ-pmc9022851`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0267096`
- PMCID: `PMC9022851`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The paper reports a 2022 comparison of two cohorts of third-year medical laboratory science students in an undergraduate hematology course. Cohort 1 (n = 30) followed a traditional lecture-based course in 2018-2019. Cohort 2 (n = 24) followed a course in which the theoretical half of the topics was taught with a flipped classroom in 2019-2020. The outcomes are a final theoretical examination, final course grades, cumulative grade-point averages, and an end-of-course five-point Likert survey completed by cohort 2.

The canonical source is the PubMed Central JATS XML record for PMC9022851, retrieved from NCBI E-utilities and pinned by hash:

- `pmc_pmc9022851` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9022851&retmode=xml` (SHA-256: `96a9851ad645374dbb088cf92cbfcfd86c1f8abae519787bbbb1d1d90073cd8e`)

The source contains four tables and one figure. Figure 1 (grade ranges and examination domain scores) is an image that was not retrieved, so no value was read from it. Supplementary files were not downloaded. Every number below is either printed in the JATS XML, derived from printed numbers by the stated arithmetic, or recomputed by the deterministic kernel named in each check.

## Audited Claims & Verbatim Quotes

The audit covers the three printed tables that carry counts or percentages (Table 1, Table 2, Table 4), the survey reliability table (Table 3), and the text statements that restate table values.

Sample sizes and survey response. The methods state the cohort sizes: "Cohort 2 included 24 students (20 students were female and 4 students were males)". The survey section states: "100% of students in cohort 2 responded." The survey answers were recorded on a scale whose definition is: "their answers were on a 5-point Likert-type scale (5 = strongly agree, 4 = agree, 3 = neutral, 2 = disagree and 1 = strongly disagree)."

Table 1 (gender by cohort) prints: "Female 90% (27) 83.33%(20) Male 10% (3) 16.67%(4) Total 100% (30) 100%(24)".

Table 4 (survey, n = 24) has four response columns, Strongly agree, Agree, Neutral and Disagree, and no column for Strongly disagree. Its caption reads "Survey about students' perceptions of the flipped classroom as a teaching strategy (n = 24)." Two rows print counts that sum to 23 rather than 24: "Flipped classroom session reduces the amount of time needed for study when compared to lectures 33.33% (8) 25.00%(6) 33.33%(8) 4.17%(1)" and "Flipped classroom session develops logical thinking 45.83% (11) 20.83%(5) 20.83%(5) 8.33%(2)".

Table 2 prints cohort means, standard deviations and p values: grade 72.93 (15.15) against 80.71 (7.93), p printed as "< 0.0193" and given in the text as p = 0.0193; knowledge 52.26 (11.7) against 82.55 (10.6), p < 0.0001; cognitive 50.00 (5.28) against 82.45 (6.47), p < 0.0001; grade-point average 3.92 against 3.94, p = 0.459 with no standard deviation printed.

Table 3 prints Cronbach's alpha 0.989, Cronbach's alpha based on standardized items 0.991, and 15 items. The text states: "For consistency and reliability of items in the survey, Cronbach's alpha was 0.991 (Table 3)."

## Deterministic Forensic Verification

Two `contingency` checks were sealed and both reproduce: the survey percentages in Table 4 (`chk-t4-survey-pct`) and the gender table (`chk-t1-gender`).

Table 4 has 14 statement rows and four printed columns, which gives 56 printed percentages. All 56 reproduce exactly as count / 24 at two decimals (sealed as `chk-t4-survey-pct`). Twelve of the 14 rows print counts that sum to 24, the stated survey n. Two rows print counts that sum to 23:

- "reduces the amount of time needed for study": 8 + 6 + 8 + 1 = 23. The printed percentages sum to 95.83%.
- "develops logical thinking": 11 + 5 + 5 + 2 = 23. The printed percentages sum to 95.82%, which is 23/24 after rounding.

The scale defined in the Methods has five options and the table prints four of them. The four printed columns are therefore not a complete partition of the 24 answers, and a total of 23 is not an error by itself. No check was sealed on these row totals.

Table 1 has four percentages, all of which reproduce: 27/30 = 90%, 3/30 = 10%, 20/24 = 83.33%, 4/24 = 16.67%. The column counts sum to the printed cohort totals (27 + 3 = 30; 20 + 4 = 24). This is sealed as `chk-t1-gender`.

Table 2 was checked by recomputation, not sealed. The grade comparison (Welch unequal-variance t = 2.43, df = 45.5, two-sided p = 0.0192 at the printed inputs) falls in a range of 0.0190 to 0.0194 across the rounding bounds of the printed means and standard deviations, which contains the printed 0.0193. The equal-variance form gives t = 2.28, df = 52, p = 0.027, which does not reproduce the printed value. The paper names the test only as an unpaired t-test, so the unequal-variance form is the one that reproduces the printed p. The knowledge comparison (Welch t = 9.96) and the cognitive comparison (Welch t = 19.85) both give p far below 0.0001, which agrees with the printed values. The t statistics are derived here rather than printed, so no `nhst` check could be bound to them. The grade-point average p of 0.459 cannot be tested because no standard deviation is printed.

Run count: 56 survey percentages, 14 survey row totals, four Table 1 percentages and three Table 2 p values were examined. Sealed checks: two, both reproduced.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed percentages in the two short rows reproduce only with a denominator of 24. A denominator of 23 gives 8/23 = 34.78% and 6/23 = 26.09% in the first row, against printed values of 33.33% and 25.00%, so denominator 23 is rejected. With denominator 24, the printed counts leave one response per row outside the four printed columns, which is why the printed percentages in each short row sum to about 95.8% rather than 100%.

Derived counterfactual values: adding one response to any printed column of either row would give a total of 24 counts, but would change that column's percentage away from the printed value. For example, moving the missing response into Strongly agree in the "reduces the amount of time" row would give 9/24 = 37.50% against the printed 33.33%. The printed percentages therefore identify the missing response as falling in no printed column.

The paper states a five-point scale that includes Strongly disagree, and prints no Strongly disagree column. One Strongly disagree answer in each short row fits the printed percentages exactly and accounts for the whole gap. The table would be clearer with the fifth column or a note, but its printed numbers are consistent.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested. A denominator of 23 fails the printed percentages in both short rows (for example 11/23 = 47.83% against printed 45.83% in the second row). A denominator of 24 reproduces all eight printed percentages in the two rows.

Non-response was tested against the text, which states that 100% of cohort 2 responded, and the survey table is captioned n = 24. Non-response therefore does not explain the two row totals. The unprinted Strongly disagree option does, and no other reading is needed. For that reason the row totals were not treated as a discrepancy.

Text statements that restate survey items were compared with the table, and these were not sealed because no printed value matches the item they describe:

- "Approximately 80% of students agreed that they had a better understanding of the material." Table 4 item 1 gives 20 of 24 (83.33%) agreeing or strongly agreeing. The wording is approximate, so no kernel test applies.
- "almost 41% of students believed that the practical sessions should be conducted in flipped classroom sessions." Table 4 item 6 ("should include laboratory exercises") gives 41.67% strongly agreeing and 70.83% (17 of 24) agreeing or strongly agreeing. The text figure matches only the strongly-agree cell, not the agree-plus-strongly-agree total the sentence describes, so the quantity is not the same.
- "Nearly 83% of students agreed that such sessions required more time to prepare for the class and for the instructor to teach." The matching item, "requires a long time for preparation and conduction", gives 16 of 24 (66.67%) agreeing or strongly agreeing. The figure 83.33% (20 of 24) is the agree-plus-strongly-agree total for a different item, "should have allotted more time for each topic". The sentence and the item are not the same, so this is not sealed as a mismatch.
- "8% of students preferred the traditional approach." Table 4 item 5 prints 8.33% (2 of 24) disagreeing with the statement that the flipped session is preferred, which is consistent with the text.

Abstract. The abstract states that cohort 1 had "7 students" with a grade of F. The Results text lists six F grades for cohort 1, and its grade counts (six A, seven B, three C, eight D, six F) sum to 30. The text's 80% pass rate for cohort 1 is 24 of 30 passing, which also implies six failures. The abstract's count of 7 therefore conflicts with the Results text. The abstract's averages of 81% (cohort 2) and 73% (cohort 1) agree with the printed means after rounding. The kernel's matched-claim tolerance for integer counts is one count, so the kernel passes the 7-versus-6 difference and it is not sealed; it is listed here as a discrepancy the kernel does not flag.

Cronbach's alpha. The text reports 0.991, which equals the value printed for alpha based on standardized items in Table 3. The unstandardized alpha printed in Table 3 is 0.989. The text does not say which quantity it reports, so the two values are not the same quantity under the matched-claim rule and no claim check was sealed. The gap is 0.002, which is larger than the combined rounding of the two printed values.

Item count. Table 3 prints 15 survey items. Table 4 prints 14 statement rows for the same survey. The paper does not explain the difference, so the counts cannot be reconciled from the printed content and nothing was sealed.

Abstract count. The F count of 7 in the abstract against six in the Results text is not sealed, for the reason given above. The difference is one student, and the kernel's tolerance for integer counts is one count. Under exact counting it is a discrepancy, and a reviewer may decide whether a matched integer-count check should treat it as a failure.

Grade p value. The printed grade p is given as "< 0.0193" in Table 2 and as p = 0.0193 in the text. The inequality sign in the table is not a discrepancy, because the text gives the same value without it.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It covers the gender table and the percentages of the survey table, which are the two sealed checks. It does not extend to the discrepancies listed above that no kernel check can settle, chiefly the abstract count of seven F grades against six in the Results.

The grade and exam comparisons in Table 2 were recomputed from printed summary statistics and are consistent with the printed p values under the unequal-variance form. They are not sealed as checks because the test statistics are derived, not printed. The verdict does not address the study design, the instruments used to measure achievement, the validity of the difficulty index method described in the methods, or the comparability of the two cohorts, which were taught in different academic years.

Figure 1 and the supplementary files were not downloaded, so no value from them is reported. The JATS XML was used as the only source for printed values.
