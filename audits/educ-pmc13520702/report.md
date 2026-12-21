# Audit Report: Assessment, feedback, and grading practices and philosophies of introductory biology instructors

- Work ID: `educ-pmc13520702`
- Track: `education-policy`
- DOI: `10.1128/jmbe.00261-25`
- PMCID: `PMC13520702`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

The target is a qualitative interview study published 2026-08-01. The audit anchor is the cached JATS XML, `pmc_pmc13520702` (`jats_xml`, SHA-256 `b7efa528cc19b9e1c2801a8a8cf5735ca52a5b5b7204ad82768699b81a4fd83b`). The authors selected 27 introductory biology instructors for interviews from a survey sample of 297 respondents, as stated in the Methods section ("Participant recruitment and selection"). The paper contains six printed tables and no figures. Table 1 lists participant backgrounds and Table 2 lists teaching context; neither prints totals. Table 3 prints coded assessment and feedback practice counts as percentages under the header "n = 27". Tables 4 to 6 define thematic codes and give example quotes. Precheck found no retraction, no registry identifier, no NHST or GRIM leads, and no figure content. The two supplement files (Appendix S1 and S2, the prescreening and interview questions) were not needed for any check.

## Audited Claims & Verbatim Quotes

The audit tested one kind of claim: that each percentage printed in Table 3 reproduces, at whole-percent precision, from the count of instructors that the Results text prints for the same practice and the denominator of 27 printed in the table header. The table header quote is "TABLE 3 Assessment and feedback practices a Assessment practice codes Instructors b , n = 27 Summative exams 93 Assignments done during" (`.//table-wrap[@id='T3']`).

Examples of the text counts used, all verbatim from the Results section:

- "Some instructors ( n = 9) specifically described work done prior to class" (preclass work, printed 33)
- "Some instructors ( n = 6) described reflective assessments" (reflection exercise, printed 22)
- "Many ( n = 22) interviewees reported using quizzes/mini exams, and 14 interviewees described the use of in-class polling" (quizzes printed 81; in-class polling printed 52)
- "The largest number ( n = 15) of instructors described offering written feedback on exams" (written feedback, printed 56)
- "verbal feedback during class ( n = 11) and in office hours ( n = 6)" (verbal feedback printed 41; office hours printed 22)

The Results text also prints "two categories of assessments reported the most (25/27 interviewees)" for summative exams and assignments together. That sentence gives one joint count for two rows, so it was not used as a per-row count.

## Deterministic Forensic Verification

Rows run: 15 printed Table 3 percentages that have a printed text count. Rows sealed: 15, in two `contingency` checks. Check `chk-1` covers the assessment block (4 rows: quizzes, in-class polling, preclass work, reflection exercise). Check `chk-2` covers the feedback block (11 rows: written feedback, verbal feedback, TA and learning assistants, answer key, exam corrections, office hours, peer feedback, discussion board, class-time review, draft feedback, reflection feedback). Each check is a two-column table of the printed count and 27 minus that count, with `reported_row_totals` of 27 and a percentage check at 0 decimals. The complement column is derived, so the row totals are 27 by construction and are not a separate test. The test that carries weight is the percentage reproduction. Both checks returned REPRODUCED_CLEAN with no anomalies.

Exact values, computed by the audit (count divided by 27, times 100): quizzes 22 gives 81.48 (printed 81); in-class polling 14 gives 51.85 (printed 52); preclass work 9 gives 33.33 (printed 33); reflection exercise 6 gives 22.22 (printed 22); written feedback 15 gives 55.56 (printed 56); verbal feedback 11 gives 40.74 (printed 41); TA and learning assistants 8 gives 29.63 (printed 30); answer key 7 gives 25.93 (printed 26); exam corrections, office hours, and peer feedback 6 each give 22.22 (printed 22); discussion board 5 gives 18.52 (printed 19); class-time review 4 and draft feedback 4 each give 14.81 (printed 15); reflection feedback 2 gives 7.41 (printed 7). All 15 printed values reproduce.

Rows that sit near a rounding edge. Four rows sit within 0.1 point of a rounding boundary, so they reproduce but with little margin. Quizzes (81.48, 0.02 below the 81.5 edge), discussion board (18.52, 0.02 above the 18.5 edge), written feedback (55.56, 0.06 above the 55.5 edge), and reflection feedback (7.41, 0.09 below the 7.5 edge). None misses.

Rows not run. Summative exams and assignments (each printed 93) were not run, because the paper prints no per-row count for either. Their joint count of 25/27 is printed, but it does not fix either row. No row misses. Everything else in the paper (Tables 1, 2, 4, 5, 6) is descriptive text or codes with no printed totals or statistics, and was not run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Source classes. The counts come from the Results text (printed). The percentages come from Table 3 (printed). The ratios, the rounding windows, and the sensitivity figures below are computed by the audit. No values were read from a figure image, because the paper has no figures.

Sensitivity. Each printed percentage has a rounding window of width 1 point at whole-percent precision. Scanning every integer count from 0 to 27 (computed), each printed percentage's window contains exactly one count, namely the count printed in the text. For example, 81 is reached only by 22 of 27. A one-unit change in any count moves the percentage by 3.70 points, so an off-by-one count would fail every row by more than the rounding window. The kernel's rounding test uses a half-unit window of plus or minus 0.5 at decimals 0. The stated flag threshold of 2 times the half-unit (1.0 point) is wider, so each row passes under either standard.

Counterfactual values. Using the printed percentages as the target, the count that would reproduce each one is the printed text count. No alternative count reproduces any row, so the mechanism is the printed count alone.

## Falsification Checks & Alternative Explanations

Methods support. The Methods section states that the authors "coded for practices by identifying and quantifying different recognizable approaches in the interviewees’ responses." This supports reading the Table 3 values as interview-level tallies out of the same 27 people, which is the denominator the check uses.

Alternative denominators. A reader could ask whether the percentages use a denominator other than 27, for example the number of instructors who answered a given question. The table header prints n = 27 for every block, so this alternative is ruled out by the paper's own header. No other denominator was tested.

Non-partition rows. Table 3 rows are not mutually exclusive, because one instructor can be coded into several practices. The check therefore does not sum rows across a category or test a partition. The derived complement column is set per row and does not claim that the practices exhaust a category.

Unrun sibling rows. The summative exam and assignment rows (93 each) were not run, as stated above. They were not counted, and the verdict does not rely on them.

Observed but not counted. The Table 1 institution-type labels tally to 27 across six categories (9, 8, 4, 3, 2, and 1 by my count of the printed rows). Table 1 prints no totals, so this does not reconcile against any printed value and was not counted. No printed inferential statistic (t, F, chi-square, or p) appears in the paper, so no NHST check was possible. The kernel's chi-square output on the constructed tables was not reported or interpreted.

Discrepancies not counted. None of the printed Table 3 values disagreed with the text counts. The two unrun rows are the only gap.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the 15 Table 3 percentages that have a printed text count. It does not assess the qualitative coding, the thematic conclusions in Tables 4 to 6, or the Discussion. The paper reports a qualitative interview study with no inferential statistics, means, or p-values, so little in it can be recomputed deterministically. The 297-respondent survey is referenced as submitted elsewhere, and its data are not in the audited source, so no survey total was checked. The two checks both draw on Table 3, and the orchestrator should judge whether two checks on two blocks of one table count as two independent substantive checks, which the REPRODUCED_CLEAN threshold requires. The auditor's view is that they do, because each block is a separate set of printed statistics, but this is a judgment call. The mechanism diagram is schematic.
