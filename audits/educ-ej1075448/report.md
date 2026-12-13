# Audit Report: Innovating with HOTS for the ESL Reading Class

- Work ID: `educ-ej1075448`
- Track: `education-policy`
- DOI: `10.5539/elt.v8n8p10`
- Journal: English Language Teaching (2015, vol. 8, no. 8)

## Target Work & Canonical Source Anchors

The target is a 2015 quasi-experimental education study in English Language Teaching. It reports two reading-response tasks (online and offline) given to 30 undergraduate ESL students at one Malaysian university, a descriptive comparison of their essay grades in Table 2, and a structured interview summarized in Table 3. The canonical source is the open-access PDF cached for this work (eight pages, sha256 as recorded in the bundle). The article states that the interview was given to "a selected number of 10 students" (Section 3 and the abstract). Figure images were not used. Every value below comes from the cached PDF text.

## Audited Claims & Verbatim Quotes

Two claims were tested. The first concerns the descriptive grade statistics in Table 2. The printed row for Task 1 reads "TASK 1(Online) 30 3.00 8.00 155.00 5.1667 1.14721", and the row for Task 2 reads "TASK 2 (Offline) 30 4.00 8.00 168.00 5.6000 1.03724". The text repeats the means and SDs as "Mean = 5.1667; SD = 1.14721" and "Mean = 5.6000; SD = 1.03724". The Table 2 caption and the text state that the grades use a maximum score of 10.

The second concerns the interview sample. The article states that "A selected number of 10 students were then subjected to a set of structured interview session." Table 3, titled as interview responses in frequencies and percentages, then reports counts that depend on a base of 30. Its first row reads "Understood about HOTS 18 60", its second reads "Partially understood about HOTS 9 18", and its third reads "No idea about HOTS 3 10". The same table reports "Highly recommended 30 100", which is a count of all 30 students.

## Deterministic Forensic Verification

Three checks are counted. The first two are grimmer checks on the Table 2 pairs, using n = 30 and a 0 to 10 scale. Both pairs are feasible with integer scores. Mean 5.1667 with n = 30 implies a score sum of 155, and SD 1.14721 implies a sum of squares of 839 (derived; the variance computed from integer sum 839 gives SD 1.147211 against printed 1.14721). Mean 5.6000 implies a sum of 168, and SD 1.03724 implies a sum of squares of 972 (derived; SD 1.037238 against printed 1.03724). The integer-score assumption is not stated in the article, and it is the reason these checks establish feasibility only.

The reviewer also examined the Table 3 percentages, and this comparison is reported as an uncounted discrepancy. Each printed percentage was compared with the count divided by a denominator of 30, rounded to the nearest integer. Of the 29 printed rows in Table 3, 28 are consistent with that denominator. The exception is "Partially understood about HOTS 9 18". Nine of 30 is 30.0 percent (derived), and the printed value is 18. The printed categories for comprehension (18, 9, and 3) sum to 30 and carry printed percentages of 60, 18, and 10, which sum to 88 rather than 100. The article's own text gives 30 percent for this category ("30 percent of the students admitted that they had little knowledge"), so the printed table cell and the text disagree. Because the text and the other 28 rows support 30 percent, this cell is treated as a single-cell transcription difference and was removed from the counted checks.

The third counted check compares the stated interview sample with the tabulated counts. The three mutually exclusive comprehension categories total 30 respondents (derived: 18 + 9 + 3). The stated sample is 10. Under a stated sample of 10, a count of 18 would be 180 percent of the sample, which is not possible, so the tabulated counts cannot all come from the 10 interviewed students as the text describes. The check flags this as a margin inconsistency. It does not establish which number is correct.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 3 percentage cell, the printed 18 would be reproduced by a denominator of 50 (9 divided by 50 is 18 percent), not 30. The 30 percent that the text gives for that category matches a denominator of 30 directly. The printed table's other 28 rows are consistent with 30, so a single-cell typing error is the simplest reading of the cell, but the cached text cannot confirm that.

For the sample-size inconsistency, the counts would be consistent with a stated interview sample of 10 only if the interview had been given to 10 of the 30 students and the table reported responses from all 30. The article does not describe that design, and the table caption and the text both attribute the summarized responses to the interview. Under that alternative, the percentages would still use base 30, and the stated sample would be wrong instead. The two readings produce different conclusions about the study, and the cached text does not decide between them.

The Table 2 values are not sensitive to this issue. Their feasibility depends only on the integer sums and sums of squares derived above.

## Falsification Checks & Alternative Explanations

For the percentage cell, the alternative explanation is that the printed 18 is a transcription error for 30. This reading is consistent with the other 28 cells and with the text's 30 percent, and it is the most likely explanation from the printed material. A second alternative is a different denominator for that category alone, which would be inconsistent with the other categories of the same item.

For the interview sample, the alternative explanations are a subset design (10 interviewed, responses reported from 30) and a misstatement of the sample size in the text. The article's statement "10 items" for the interview questionnaire is consistent with either reading and does not resolve the conflict. The table has no footnote that defines the base, and the cached PDF text shows no missing-data statement.

The grimmer checks on Table 2 could fail if the scores were not integers, or if the scale were not 0 to 10, but the printed minimum and maximum values (3 to 8 for Task 1, 4 to 8 for Task 2) lie inside the 0 to 10 scale. The article does not report the individual grades, so those checks cannot be extended beyond feasibility.

## Limitations & Scope of Verdict

The overall verdict FINDING_CONFIRMED rests on one counted inconsistency: the stated interview sample of 10, given in both the abstract and the Methods, against 30 tabulated respondents in Table 3. The Table 3 percentage cell is reported as a transcription difference and is not counted. Neither item was checked against the original data, which were not available. The authors may have a documented explanation for the 10 and 30 counts, such as a separate interview subset, that is not in the cached text. The grimmer checks show only that the Table 2 pairs are feasible; they do not verify the grades themselves. The article's test of significance-based claims does not apply here, because the study reports no inferential test statistics. The audit did not evaluate the instructional claims, the choice of sample, or the quality of the tasks. The scope of this verdict is the printed descriptive statistics and the counted consistency check described above.
