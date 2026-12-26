# Audit Report: You Have One Hour: Developing a Standardized Library Orientation and Evaluating Student Learning

- Work ID: `educ-ej1152395`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: Education Libraries

## Target Work & Canonical Source Anchors

The target is a 2017 case-study article by Elizabeth Brown in *Education Libraries*, volume 40, issue 1, 12 PDF pages. It describes a standardized one-hour library orientation for first-year students at one university and reports the results of a five-question postquiz. The canonical source is the open-access PDF `pdf_educ-ej1152395` (`oa_pdf`, `https://files.eric.ed.gov/fulltext/EJ1152395.pdf`, SHA-256 `68bf909bf201c2b4590118e032dd6686e315d14ff2646bd06a66cf44eab14318`). The title and author on the first page match the cached work record. Prose figures were taken from the PDF text layer. The five figure pages were rendered and read as images to confirm the bar labels. Supplementary material, the raw postquiz data and any publisher-formatted tables were not retrieved.

## Audited Claims & Verbatim Quotes

Three printed statements were checked against the figures and the methods text:

- Methods (page 5): "The data presented in the results represents responses from 1,062 students."
- Question 4 text (page 8): "the more you add to your search, the fewer results you will get didn't seem to convince the 418 students who didn't choose it."
- Question 4 figure (page 7), bar labels read from the rendered figure: "Select "peer reviewed" articles only" 927, "Select additional subject terms" 645, and "Add more keywords to your search" 882.

The text also states that students "chose adding subject terms less than their other options" (page 8). The bar labels support this ordering: 645 is below 882 and 927. The quotations above are verbatim from the PDF text layer. Bar values are printed inside the figures and were read from the rendered pages.

## Deterministic Forensic Verification

Twenty-one count rows were examined across five figure tables: Table 2 (five bars), Table 3 (five bars), Table 4 (three bars), Table 5 (three bars) and Table 6 (five bars). Three printed text statements tied to counts were also checked, along with the methods total of 1,062 respondents.

Table by table, with derived sums marked as derived:

- Table 2, Question 1: 3 + 27 + 87 + 47 + 898 = 1,062 (derived). The sum equals the stated respondent total. The paper does not state that this item is single-answer, so the sum was not sealed as a partition.
- Table 3, Question 2 (check all that apply): 803, 862, 795, 825 and 23. The item is multi-select, so the counts are not a partition of the respondents and no sum check applies.
- Table 4, Question 3 (check all that apply): 1,011, 335 and 10. The item is multi-select, so no sum check applies. The text value "335 responses" matches the bar.
- Table 5, Question 4 (check all that apply): 927, 645 and 882. For the subject-terms option, the 645 bar and the 418 non-choosers stated in the text sum to 1,063 (derived). The stated respondent total is 1,062. This is the one failing check, sealed as chk-1.
- Table 6, Question 5: 1,038 + 1 + 3 + 16 + 4 = 1,062 (derived). Not sealed for the same reason as Table 2.

Checks sealed: 1 (chk-1, `supplement_conservation`, denominator_conservation). Count-sum checks run but not sealed: 2 (Tables 2 and 6). Substantive checks available: none, because the paper prints no percentages, p-values, confidence intervals or test statistics. For that reason REPRODUCED_CLEAN is not reachable, and the overall verdict rests on chk-1 alone.

Rows that miss or sit near a threshold: the Table 5 subject-terms subgroup misses conservation by one unit. The Table 3 "range of 67" statement is listed below as not deterministic. No other row is near a threshold.

Printed, derived and figure-read values are kept separate. Printed in the text: 1,062, 418, 47, 335, 354 and 1,662. Read off the figure images: every bar value in Tables 2 through 6. Derived: every sum, complement and difference in this report, including 1,062 minus 645 = 417, 1,062 minus 418 = 644, 645 plus 418 = 1,063 and 862 minus 795 = 67.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a one-unit difference in one count. If the subject-terms bar is 644, the two subgroups sum to 1,062 and the conservation residual is zero. If the non-chooser figure is 417, which is the value implied by the 645 bar and the 1,062 total, the residual is also zero. Either one-unit change alone closes the sum, and no other value needs to change. The kernel residual for this check is minus one unit, so the sensitivity threshold is one unit in either subgroup.

Under either correction, the paper's comparison holds. The subject-terms option (644 or 645) remains the least-chosen of the three search options, below 882 and 927.

Benign alternatives were rerun by hand, because the kernel arithmetic is exact for whole-number counts:

- Denominator of 1,063 instead of 1,062: the residual becomes zero. The paper states 1,062 respondents, and its Table 2 and Table 6 bars each sum to exactly 1,062, so this base is not supported by the paper.
- A declared missing or excluded count of 1: the paper declares no item-level exclusion for Question 4. A count of 1 would have to be inferred from the same sum, so it was not set.
- Rounding tolerance: the counts are whole numbers and the printed values carry no rounding, so no half-unit tolerance applies.

None of these alternatives is stated in the paper, so none clears the check. The check is therefore sealed as a provisional finding.

## Falsification Checks & Alternative Explanations

For chk-1, the required falsification fields are recorded as follows.

- Supplement footnotes: the paper has one author footnote on page 1 and no table notes for Questions 1 through 5. None of them changes the Question 4 count.
- Missing-data rule: the paper states that quizzes were untimed and that some instructors did not require the postquiz. Those are section-level differences (54 sections taught in the fall, postquiz data from 32), and the 1,062 figure already reflects them. The paper does not state any item-level non-response or exclusion for Question 4.
- Methods quote: "The data presented in the results represents responses from 1,062 students."

Alternative explanations were considered in turn. First, a denominator other than 1,062 is not stated by the paper and conflicts with its two exact sums. Second, Question 4 is check-all-that-apply, but the subject-terms comparison is a complement for one option: each respondent either chose that option or did not, so the two groups cannot sum above the respondent total. Third, the bar-to-label mapping was confirmed by rendering the figure, and the text ordering statement agrees with it. Fourth, the peer-reviewed (927) and keyword (882) options have no printed complement counts, so no conservation check could run on them.

Items listed as not sealed, each with its reason:

- Table 2 and Table 6 sums (each exactly 1,062): the paper does not state that these items are single-answer, so the sums were not sealed as partitions. They are count-only and do not count as substantive checks.
- Table 3 statement that the greatest range is "67 students who didn't identify all the correct indicators": 67 equals 862 minus 795, the gap between two printed counts. Table 3 is multi-select, and its printed counts do not give the number of respondents who missed any indicator. The statement is not deterministic from the table.
- Discussion statement that the librarians "reached 1,662 students" in 2015/16: the paper describes a different population (students reached across the academic year) from the 1,062 postquiz respondents (fall postquiz data from 32 of 54 sections). The two numbers are not the same quantity, so no comparison is made.
- Literature review quotation "94% of students who attended" from Kasowitz-Scheer (2006): that study was not retrieved, and this paper prints no counts from which the 94% can be recomputed.
- No percentages or p-values are printed, so no `nhst` or `contingency` check was applicable.

## Limitations & Scope of Verdict

This verdict covers the arithmetic of the printed counts in this article and nothing else. It rests on one count-level failure of one unit in the Question 4 subgroup. The paper prints no percentages, test statistics or confidence intervals, so no statistical reproduction was possible. Figure values were read from bar labels on rendered pages; bar lengths were not measured. The raw postquiz data, the item-level responses and the quiz answer key were not retrieved, so the item-level status of Question 4 cannot be confirmed from the source. The overall verdict is FINDING_CONFIRMED, provisional, at severity tier 2 (table arithmetic), and the finding does not affect the paper's comparative statement about search options.
