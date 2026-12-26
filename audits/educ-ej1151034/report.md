# Audit Report: Measuring Media Literacy for Media Education: Development of a Questionnaire for Teachers' Competencies

- Work ID: `educ-ej1151034`
- Track: `education-policy`
- Journal: Journal of Media Literacy Education (2017), 9(1), 99-115
- Source: open-access PDF of the article, text layer read from the PDF pages (source ID `pdf_educ-ej1151034`)

## Target Work & Canonical Source Anchors

The source is the open-access PDF of Simons, Meeus and T'Sas (2017), a scale-development study of a 24-item questionnaire on media-literacy competencies. The questionnaire has two perspectives (personal competencies, and pedagogical-didactic competencies), each with 12 items in three clusters. It was completed by 454 teachers and 219 student teachers in Flemish primary and secondary education and teacher education. The analysis is an exploratory factor analysis (EFA) with Varimax rotation in SPSS 20, reported in Tables 3 and 4, plus demographic profiles in Tables 1 and 2.

The text states that 3,164 teachers and 697 student teachers were invited, that 460 teachers and 220 student teachers returned the questionnaire, and that 454 teachers and 219 student teachers were used after correction for missing answers. The response rates printed in the text are 14.3% (teachers) and 31.4% (student teachers). Both reproduce from the counts: 454/3,164 = 14.349%, which rounds to 14.3%, and 219/697 = 31.42%, which rounds to 31.4%. The text also states that 6 teachers and 1 student teacher were removed for one or more missing answers, which gives 460 - 6 = 454 and 220 - 1 = 219.

The cached PDF was compared with the work title in the priority profile. The first page of the PDF carries the same title, authors and journal, so the cached document is the intended paper.

## Audited Claims & Verbatim Quotes

The sealed checks use three verbatim passages from the PDF. Table 1 teacher profile, page 8: "n (= 454) % Gender - female - male 313 137 69.4% 30.6% 72.9% 27.1%". Table 1 educational level, page 8: "Educational level - primary education - secondary education 169 233 37.2% 51.3%". Table 1 age, page 8: "Age - 20-29 - 30-39 - 40-49 - 50-59 - +60 33 106 142 117 10 8.1% 26% 34.8% 28.7% 2.5%". Table 2 subjects taught, page 8: "Other 124 83 32 24 18 9 7 101 27.3% 18.3% 7.0% 5.3% 3.9% 2% 1.5% 22.2%".

The missing-data statement, page 9, is quoted as the basis for treating the teacher sample as complete: "Subsequently, we eliminated all the respondents with one or more missing answers (i.e. 6 teachers and 1 student teacher)." The sample size statement, page 7, is "After correction for missing answers, 454 questionnaires from teachers and 219 questionnaires from student teachers were used in the study."

The claims in the text that were compared with the tables are the Cronbach alpha bounds for each factor (Factor 1 alpha above .708, Factor 2 above .789, Factor 3 above .633), the KMO minimum (above .832), and the explained variance range by component (5.8% to 33.1%). Each of these matches the lowest or highest printed value across Tables 3 and 4, so none is a finding.

## Deterministic Forensic Verification

Precheck found two tables, no test statistics that the scanner could parse, and no leads from the count and percentage scanner. Because the tables are not in the XML source, the checks were run on the PDF text layer, and the tables were read by hand from that text.

Five checks were sealed. Four fail (chk-1, chk-3 and chk-4 with the contingency kernel, chk-5 with the whole-count kernel) and one reproduces (chk-2).

Check chk-1, teacher gender row: counts 313 and 137 against the printed total of 454 (margin) and the printed percentages 69.4% and 30.6%. The counts sum to 450, not 454. The printed percentages do not reproduce on 454 (68.9% and 30.2%) or on 450 (69.6% and 30.4%). No whole-number denominator gives both printed values from these two counts. Tier 2 (table arithmetic). Headline impact: does not affect the headline.

Check chk-2, teacher educational level percentages: 169/454 = 37.2% and 233/454 = 51.3%, as printed. This check reproduces. The two counts sum to 402 and the two printed shares add to 88.5%, so the table itself shows 52 teachers in neither row. The paper does not say that primary and secondary education are the only levels, so the count sum was not tested as a total.

Check chk-3, teacher age row: counts 33, 106, 142, 117 and 10 against the printed total of 454. The counts sum to 408, a gap of 46. The printed age percentages (8.1, 26, 34.8, 28.7, 2.5) reproduce on 408 (8.1, 26.0, 34.8, 28.7, 2.5) and do not reproduce on 454 (7.3, 23.3, 31.3, 25.8, 2.2). The percentages therefore fit the block's own sum and not the n = 454 printed at the head of the column. Both the shortfall and the five percentages are in the sealed check. Tier 2. Headline impact: does not affect the headline.

Check chk-4, Table 2 cultural sciences cell: 18 respondents with printed 3.9%. The computed value is 18/454 = 3.96%, which rounds to 4.0%. The printed 3.9% needs a count between 17.5 and 17.9, which no whole number gives. Tier 3 (minor rounding). Headline impact: does not affect the headline.

Check chk-5, student-teacher programme share: the text prints 56.0% of the student teachers in the lower-secondary programme, and the sample is 219. The nearest counts give 122/219 = 55.7% and 123/219 = 56.2%, so no whole count gives 56.0%. The two sibling shares reproduce on 219 (55 is 25.1% and 40 is 18.3%). The remaining 124 would be 56.6%, and 25.1 + 56.6 + 18.3 = 100.0, while the printed shares add to 99.4. Tier 3. Headline impact: does not affect the headline.

Passing rows, recomputed by hand and not sealed: Table 2 cells 124 (27.3%), 83 (18.3%), 32 (7.0%), 24 (5.3%), 9 (2.0%), 7 (1.5%) and 101 (22.2%) all reproduce on 454. The age percentages reproduce on 408 (see chk-3). The educational-level percentages reproduce on 454 (see chk-2). The student-teacher gender counts 177 (80.8%) and 42 (19.2%) reproduce on 219.

Not sealed, Tables 3 and 4 explained variance. The header values (62.5%, 60.2%, 60.5% and 64.8%) do not equal the sums of the component percentages printed under each table (53.8%, 52.8%, 27.9% and 30.0%). In addition, each printed component percentage equals its eigenvalue divided by 15 (Table 3) or 18 (Table 4), not by the 12 items per perspective. The paper does not state these denominators. No kernel in the repository tests explained-variance arithmetic, so the discrepancy is reported here and not sealed.

Not sealed, reliability. The Cronbach alpha values in Tables 3 and 4 cannot be recomputed, because the item correlation matrix is not printed. The text's alpha bounds are reproduced as minimum values as described above.

Checks in the bundle: 5, of which 4 fail and 1 reproduces. The 7 other subject cells were recomputed by hand and reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a denominator mismatch in the teacher sample profile. The printed total of 454 is used as the denominator for the gender and educational-level percentages and for the subject percentages. The counts in the gender and age rows do not sum to that total. The gender percentages do not reproduce on any common denominator.

Sensitivity: for the gender row, the two counts give 68.9% and 30.2% on 454, and 69.6% and 30.4% on 450. The printed values (69.4% and 30.6%) differ from the 454 values by 0.5 and 0.4 percentage points, and from the 450 values by 0.2 points each. For the subject cell, the printed 3.9% differs from 3.96% by 0.06 points, which is just over the 0.05 half-unit at one decimal. Counts that would produce 3.9% on 454 do not exist, so the printed value cannot be reproduced by any whole count at this denominator.

Derived values in this section are the ratios and sums above. Printed values are the counts, totals and percentages in Tables 1 and 2 and the text. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Missing data. The paper removes respondents with missing answers in the analysis stage and reports 454 and 219 as the completed questionnaires. This statement is the basis for treating the counts as complete, and it is quoted in each sealed check. If the removal applied only to the item analysis, the demographic shortfalls could reflect unanswered demographic items. The paper does not print a count of unanswered demographic items, so this alternative is not ruled out by the paper, and the shortfall findings should be read with that limit in mind.

Denominator alternatives. For the gender row, the denominator 450 is the sum of the two printed counts. It fails the same way as 454. For the education row, the printed percentages reproduce on 454. For the age row, the printed percentages reproduce on the sum of the age counts (408), which is an alternative denominator. This alternative explains the percentages but not the 454 total printed in the table header, so the total-to-counts gap stays a finding.

Alternative denominators for chk-4. The count 18 gives 3.9% only for denominators from 456 to 467. The table header prints n = 454 and no larger denominator is stated, so these alternatives are not rerun as benign explanations. Rounding. The subject cell gap (3.96% against 3.9%) is larger than the half-unit at one decimal, so it is not treated as rounding tolerance. Other printed subject percentages reproduce on 454, which supports 454 as the denominator for that table.

Multi-select items. Table 2 lists subjects taught, and the text says 22.2% of respondents teach a second or third subject. The subject counts therefore are not a partition of the sample, and their sum (398) is not compared with 454. Only the per-cell percentages are tested.

Student-teacher programme shares. Two smaller denominators, 175 and 191, fit all three printed shares. The paper prints neither. The paragraph describes the 219 student teachers and gives the shares as percentages "of the student teachers", so 219 is the stated base, and two of the three shares reproduce on it.

Explained variance and reliability. These are reported as unsealed because no kernel tests them. The header values differ from the component sums, and the denominators of the printed percentages are not the 12 items per perspective. A reader who wants to test the factor solution would need the item-level data or the correlation matrix.

## Limitations & Scope of Verdict

The verdict covers the five sealed checks only: the teacher gender, education and age rows, the Table 2 cultural sciences row and one student-teacher programme share. It does not assess the validity of the questionnaire, the factor structure, or the reliability coefficients. The verdict is FINDING_CONFIRMED because the sealed discrepancies are deterministic and reproducible from the printed counts. The effect on the paper's headline claims is judged not to apply, since those claims rest on the factor analysis.

The tables were read from the PDF text layer, not from a rendering of the pages, because a page renderer was not available. The check for the Table 2 cell depends on the 454 denominator printed in Table 1. The paper's missing-data statement is the only basis for treating the demographic counts as complete. Supplementary material, raw survey data, and the item-level correlation matrix were not available, so the explained variance and alpha values were not recomputed.
