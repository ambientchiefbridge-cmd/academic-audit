# Audit Report: Active learning not associated with student learning in a random sample of college biology courses

- Work ID: `educ-pmc3228657`
- Track: `education-policy`
- DOI: `10.1187/cbe.11-07-0061`
- PMCID: `PMC3228657`
- Journal: CBE life sciences education (2011)

## Target Work & Canonical Source Anchors

- `pmc_pmc3228657` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3228657&retmode=xml` (SHA-256: `db88955abd7597e73469a0253f5b0849647529f7b6ece27b9412518249f2937d`)

Andrews, Leonard, Colgrove, and Kalinowski (2011) studied the relationship between active-learning instruction and student learning gains in natural selection across introductory college biology courses in the United States. The authors sampled 77 institutions from the two largest public institutions per state and the top 50 institutions in the 2009 U.S. News & World Report rankings, inviting 88 introductory biology instructors to participate. Thirty-three instructors ("fully participating instructors") teaching 29 courses at 28 institutions contributed pre- and post-course student assessments (Conceptual Inventory of Natural Selection-Abbreviated, CINS-abbr, scored out of 10; and the open-ended "cheetah question", scored out of 9 across a subsample averaging 42 students per course, with 29 courses retained after excluding 4 courses). Twenty-two additional instructors completed a nonresponse survey ("partially participating instructors"). Using general linear regression controlling for instructor experience, class size, attendance, misconception targeting, and student perceptions, the authors reported no positive association between weekly active-learning frequency and Cohen's d learning gains on either the CINS-abbr (p = 0.058) or the cheetah question (p = 0.669).

## Audited Claims & Verbatim Quotes

All checked claims in `proof.json` are anchored verbatim to the canonical JATS XML (`pmc_pmc3228657`).

1. **Table 2 activity-frequency rows (`T2`)**:
   > "(%) Activities in which students use data to answer questions while working in small groups 5.7 2.9 34.3 57.1 Student discussions in pairs or small groups to answer a question 17.1 17.1 22.9 42.9 Individual"
   > "their own thinking a 0 3.1 28.1 68.8 Clicker questions that test conceptual understanding 34.3 11.4 5.7 48.6 Classroom-wide interactions that require students to apply principles presented in class to"
   > "class to a novel question 8.6 20.0 37.1 34.3 Other small group activities 5.7 8.6 25.7 60.0 a n = 32; for all others n = 33."

2. **Methods sample and nonresponse percentages (`body`)**:
   > "Of the 88 instructors from 77 institutions we invited to participate in our study, 33 (38%) agreed to participate fully; these instructors are hereafter referred to as “fully participating instructors.”"
   > "We were able to collect data from an additional 22 instructors, which represents 25% of the entire random sample of instructors and 44% of the instructors who did not agree to fully participate in this study."

3. **Table 3 general active-learning counts (`T3`)**:
   > "More than once per class 12 36.4 Once per class 8 24.2 Once per week 9 27.3 Never (or almost never) 4 12.1"

4. **Instructor active-learning means and correlation tests (`body`)**:
   > "Instructors reported using a mean of 8.03 (SD = 6.65) exercises per week"
   > "instructors reported using a mean of 2.88 (SD = 1.43) active-learning exercises."
   > "There was a strong correlation between the total essay score awarded by the two researchers ( r = 0.93, p < 0.0001)."
   > "strongly correlated with their reports of using active learning in teaching natural selection ( r = 0.52, p = 0.002)."
   > "correlated with both the number of years an instructor had taught college biology ( r = 0.50, p = 0.002) and class size ( r = 0.49, p = 0.004)."

5. **Table 5 regression rows and Table 4 footnotes (`T5`, `T4`)**:
   > "Weekly active learning -0.02 [-0.04, 0.00] -0.000 [-0.024, 0.016]"
   > "Course difficulty (student-rated) c 0.29 [0.20, 0.57]* -0.003 [-0.292, 0.286] Student interest in course 0.33 [0.06, 0.60]*"
   > "CINS-abbr posttest b 4.29 8.80 6.52 1.20 ... a Out of 10. b Out of nine."

## Deterministic Forensic Verification

Running the deterministic verification kernels across the anchored claims produced two confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` findings and nine `REPRODUCED_CLEAN` checks:

- **Table 2 denominator contradiction (`chk-table2-denominator-impossibility`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Footnote `a` in Table 2 states `n = 32; for all others n = 33.` Row 3 (`Individual writing activities`) sums cleanly to `n = 32` (`[0, 1, 9, 22]`). By contrast, every one of the five remaining rows labeled `n = 33` reports one-decimal percentages corresponding uniquely to integer counts summing to `n = 35`: Row 1 (`[2, 1, 12, 20]`), Row 2 (`[6, 6, 8, 15]`), Row 4 (`[12, 4, 2, 17]`), Row 5 (`[3, 7, 13, 12]`), and Row 6 (`[2, 3, 9, 21]`). Tested against the declared denominator `n = 33`, all 20 cells fail percentage conservation and all five rows violate the stated row total (`35 != 33`).
- **Methods nonresponse percentage discrepancy (`chk-methods-nonresponse-pct`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Removing 33 fully participating instructors from the 88 invited instructors leaves `88 - 33 = 55` non-full participants. The 22 partially participating instructors equal `22 / 88 = 25%` of all invited instructors (reproduced) and `22 / 55 = 40.0%` of non-full participants, contradicting the published `44%`.
- **Verified clean checks (`REPRODUCED_CLEAN`)**: Table 3 (`[12, 8, 9, 4]`, sum = 33; `36.4%`, `24.2%`, `27.3%`, `12.1%`), Table 2 Row 3 (`[0, 1, 9, 22]`, sum = 32), interrater reliability (`r = 0.93`, `df = 208`, `p < 1e-16`), course vs. natural-selection active learning (`r = 0.52`, `df = 31`, `p = 0.00192`), times taught vs. class size (`r = 0.49`, `df = 31`, `p = 0.00380`), GRIMMER feasibility for weekly exercise sum (`n = 33`, `8.03`, `SD = 6.65`, witness sum 265, sum of squares 3,543, exact `SD = 6.6496`) and natural-selection exercise count (`n = 33`, `2.88`, `SD = 1.43`, witness sum 95, sum of squares 339, exact `SD = 1.4309`), and Table 5 point-in-CI containment for `Student interest in course` (`0.33 [0.06, 0.60]`) and `Weekly active learning` (`-0.02 [-0.04, 0.00]`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To reproduce the 20 published percentages in Table 2 Rows 1, 2, 4, 5, and 6, the underlying respondent denominator must be `n = 35` rather than `n = 33`. Under `n = 33`, the closest achievable one-decimal percentages (for example `1/33 = 3.0%`, `2/33 = 6.1%`, `11/33 = 33.3%`, `12/33 = 36.4%`, `19/33 = 57.6%`, `20/33 = 60.6%`) fail to match any of the 20 printed cells (`5.7%`, `2.9%`, `34.3%`, `57.1%`, `17.1%`, `22.9%`, `42.9%`, `11.4%`, `48.6%`, `8.6%`, `20.0%`, `37.1%`, `25.7%`, `60.0%`) under either half-up or half-even rounding. Notice that in Results (`r = 0.50, p = 0.002` for times taught vs. years teaching), `df = 31` (`n = 33`) yields `p = 0.00305`, whereas `df = 33` (`n = 35`) yields `p = 0.00222` (rounding to `0.002`), suggesting that an earlier `n = 35` instructor survey dataset may have persisted in Table 2 after two instructors were excluded from the final `n = 33` sample.

For the Methods nonresponse figure, reproducing `44%` with 22 partial respondents requires a denominator of `50` (`22 / 50 = 44.0%`), or retaining `55` non-full participants requires `24` partial respondents (`24 / 55 = 43.64%`). Notably, Supplemental Material 1 Table S6 lists `16 + 8 = 24` partially participating instructors for the `Instructor position` row (`p = 0.06`, where recomputed two-sided Fisher's exact `p = 0.178`, whereas `16` and `6` summing to `22` yields `p = 0.056`), alongside `22` (`5 + 17`) for institution type and sampling list.

Two additional secondary discrepancies appear in the regression and descriptive tables outside the primary contingency checks. In Table 5, the CINS-abbr coefficient for `Course difficulty (student-rated)` is `0.29` with 95% CI `[0.20, 0.57]` and text `p = 0.040`. For `df = 20` (`n = 33` minus 13 parameters), `beta = 0.29` and `p = 0.040` imply `t = 2.197`, `SE = 0.1320`, and symmetric 95% CI `[0.015, 0.565]` (`[0.02, 0.57]`), indicating a likely digit transposition from `0.02` to `0.20`. Similarly, in the Cheetah model, `Weekly active learning` prints `-0.000 [-0.024, 0.016]` (`p = 0.669`), whose interval midpoint is `-0.004`. Finally, Table 4 places footnote `b` (`"Out of nine."`) on `CINS-abbr posttest`, whereas CINS-abbr has 10 questions and the cheetah rubric is out of 9 points (Table 1 footnote `c`).

## Falsification Checks & Alternative Explanations

Before confirming the Table 2 and Methods discrepancies, benign explanations were tested:

1. **Half-up vs. half-even rounding**: Testing all integer numerators `0..33` with `denominator = 33` under both rounding modes rules out rounding artifacts for all 20 cells in Table 2 Rows 1, 2, 4, 5, and 6.
2. **Multiple-choice / multi-select survey items**: Appendix 3 Question 10 records a single mutually exclusive frequency (`Never`, `Once per week`, `Once per class`, `More than once per class`) per activity, and each row sums to `100.0%`, ruling out multiple-selection denominators.
3. **Undisclosed exclusions in Methods**: The `44%` figure cannot be rescued by excluding 5 ineligible instructors from the denominator (`22 / 50 = 44%`), because the same sentence states `22` is `25%` of the entire random sample (`22 / 88 = 25.0%`), confirming all `88` invited instructors were in scope (`88 - 33 = 55`).
4. **Holm-Bonferroni adjustments**: For the pretest correlation checks in Results (`r = 0.51, p = 0.012` on CINS-abbr; `r = -0.62, p = 0.003` on cheetah), the text explicitly cites Holm-Bonferroni correction across the Table S3/S4 matrices, accounting for the difference from unadjusted `p = 0.0024` and `p = 0.00033`.

## Limitations & Scope of Verdict

This audit is limited to the canonical JATS XML article (`PMC3228657`), supplemented by inspection of the published supplemental PDFs (`CombinedSupMats1–5`) for context on Table S3–S6 and survey wording. Student-level raw assessment scores and instructor-level regression microdata were not deposited with the article, so the primary linear regression coefficients, residual diagnostics, and course-level Cohen's d values could not be re-estimated from raw observations. The confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` findings establish verifiable arithmetic and denominator-conservation inconsistencies in Table 2 and the Methods nonresponse reporting, and do not alter the paper's main null regression slope for active learning (`-0.02 [-0.04, 0.00]`).
