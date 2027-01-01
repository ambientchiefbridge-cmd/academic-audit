# Audit Report: Using a QuantCrit Approach to Develop and Collect Evidence of Validity for a Measure of Community Cultural Wealth

- Work ID: `educ-pmc11659857`
- Track: `education-policy`
- DOI: `10.1187/cbe.24-01-0028`
- PMCID: `PMC11659857`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The target is a measurement-development paper. It reports five waves of think-aloud cognitive interviews with undergraduate STEM majors at one institution, and a 100-item measure on a 6-point agreement scale. The canonical source is the PMC JATS XML, source id `pmc_pmc11659857` (SHA-256 `6cdbd41380b0a43152dc5d02b3cc8092c73e06b3e57243b9b8860001c944420b`). The audit used the three tables and the body text of that XML. The Supplemental Material (positionality statements, screening survey, interview script and the full item list) was not retrieved, so nothing in this bundle depends on it.

The paper reports no inferential statistics. No p values, test statistics, confidence intervals or regression estimates are printed. The checkable content is therefore the counts and percentages in Table 1 (academic majors, 50 students), the counts in Tables 2 and 3 (salient identities and experiential knowledge, no percentages), and the interview counts in the Results text. The body states that the study used 50 total interviews, in five waves of 10, 9, 11, 8 and 12 interviews.

## Audited Claims & Verbatim Quotes

Claim 1, sample size (Methods, Results): the body states the sample as 50 total interviews. Quote: "which occurred after five waves of cognitive interviews (50 total interviews)".

Claim 2, Table 1 majors: each printed percentage is the printed count divided by 50 (for example "Life sciences 11 (22)"). Quote: "Life sciences 11 (22) Environmental Science 2 Plant and Soil Science 1 Cellular and Molecular Biology 2 Natural". Quote: "Biochemistry 1 Social sciences 10 (20) Political Science 1 Psychology 3 Personal Financial Planning 1 Criminology 1 Human Sciences 3 Engineering 8 (16) Mechanical Engineering 2 Environmental Engineering 1 Electrical Engineering". Quote: "Civil/Construction Engineering 1 Industrial Engineering 1 Engineering 1 Computer Science 13 (26) Renewable Energy 1 (2) Mathematics 1 (2) Architecture 1 (2) General studies 1 (2) Not disclosed 2 (4)".

Claim 3, sample description (Methods): the majors are described as "The STEM majors for participating students", and the participant paragraph reads "We intentionally recruited undergraduate students in STEM ( Table 1 )".

Claim 4, wave sizes (Results): the text gives 10 interviews in wave 1, nine in wave 2, 11 students in wave 3, eight in wave 4 and 12 in wave 5.

## Deterministic Forensic Verification

Checks sealed: 5 (the verify output lists 5). Two are failing `supplement_conservation` denominator checks, which carry the FINDING_CONFIRMED verdict. Three pass: one `contingency` check on the nine percentages, and two `supplement_conservation` checks on the Life sciences and Engineering blocks.

Percentage rows: nine printed percentages in Table 1 were tested as whole-number rounding of count/50 and sealed as chk-major-percentages, which passes. Rows run: 9. Rows passing: 9. Each printed percentage matches its count at N = 50 exactly (22, 20, 16, 26, 2, 2, 2, 2 and 4). A scan of denominators from 1 to 399 finds that 50 is the only denominator at which all nine printed percentages reproduce. The printed percentages therefore fix the denominator at 50.

Top-level conservation (sealed, chk-major-total-50): the nine printed counts sum to 48 (derived: 11 + 10 + 8 + 13 + 1 + 1 + 1 + 1 + 2). The printed denominator is 50 (derived from the percentages and from the Methods sentence). The gap is 2 students (derived). The row "Not disclosed 2 (4)" is already included in the 48, so it does not account for the gap. The kernel returns a gap of minus 2 at N = 50.

Sibling parent blocks (run on every parent row that has subdisciplines, as the conservation rule requires):
- Life sciences: parent 11, subdisciplines 2, 1, 2, 1, 2, 1, 1, 1 (sum 11). Gap 0. Passed, sealed as chk-life-subdisciplines.
- Social sciences: parent 10, subdisciplines 1, 3, 1, 1, 3 (sum 9). Gap minus 1. Failed, sealed (chk-social-subdisciplines).
- Engineering: parent 8, subdisciplines 2, 1, 1, 1, 1, 1, 1 (sum 8). Gap 0. Passed, sealed as chk-engineering-subdisciplines.
- Computer Science, Renewable Energy, Mathematics, Architecture and General studies have no subdisciplines and are counted only at the top level.

Tables 2 and 3 (count-only, no percentages; not sealed). Sums of printed sub-rows against their printed parent, derived by script:
- Ethnic identity, Latino 16 against subrows 7, 3, 1, 1, 4 (sum 16): gap 0.
- Ethnic identity, African 6 against subrows 1, 1, 1, 3 (sum 6): gap 0.
- Ethnic identity, Arab 2 against subrows 1, 1 (sum 2): gap 0.
- Gender identity, four printed rows 29, 19, 1, 1 (sum 50): equals N = 50, gap 0, count-only.
- Experiential knowledge, Multilingual 38 against subrows summing to 40: gap plus 2.
- Neurological and physical variability 14 against subrows summing to 19: gap plus 5.
- Nontraditional family structure 14 against subrows summing to 19: gap plus 5.
- Financial hardship 12 against subrows summing to 13: gap plus 1.
- International student 12 against subrows summing to 11: gap minus 1.
- Mental health 9 against subrows summing to 12: gap plus 3.
- Religious identity 8 against subrows summing to 9: gap plus 1.
- First-generation 9 against subrows summing to 10: gap plus 1.

None of the Table 2 and Table 3 rows is sealed. The caption of Table 3 describes the entries as experiential knowledge "mentioned" during interviews, and the rows are not stated to be mutually exclusive, so a student can appear under more than one subcategory. Sums above a parent are therefore not findings. The one shortfall (International student, 11 of 12) falls in a block the paper says is not available for all students, so skipped answers explain it.

Text arithmetic (not sealed, text only): the five wave sizes 10, 9, 11, 8 and 12 sum to 50, which matches "50 total interviews". The text also gives three third-culture individuals in words ("Two students" and "One student"), which matches the printed count of 3 in Table 3. Numbers printed as words cannot be bound to a numeric input, so these are recorded here only.

Item arithmetic (not sealed, not deterministic): the initial measure had 122 items and the final measure has 100. The paper prints 22 removals in wave 4 and two removals in wave 5, which gives 98. The two additional items needed to reach 100 are described only in part: one wave 2 item was replaced by two (net plus 1), and one wave 3 addition is named with "such as", which does not list every change. The reconciliation therefore cannot be tested without the full revision log. The three surveys are described as containing "approximately 40" items each, which is not a printed count.

Rows run in total: 9 percentage rows, 4 kernel conservation checks, 12 Table 2 and Table 3 blocks or totals (not sealed), and 2 text-arithmetic comparisons (not sealed). Rows sealed: 5 checks. Passing: chk-major-percentages, chk-life-subdisciplines and chk-engineering-subdisciplines. Failing: chk-major-total-50 and chk-social-subdisciplines.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed percentages set the counts exactly. At N = 50, a printed integer percentage p corresponds to a count c with |2c - p| at most 0.5, so c lies in a window of width 0.5 students. Each printed count is the only integer in its window (derived), so rounding cannot move any count by one student. Under this bound, the top-level gap of 2 students cannot come from rounding. The Social sciences parent, printed as 10 (20), is fixed at 10 by the same bound. Its five subdisciplines sum to 9, so the paper's own list is one student short of the parent.

The two findings are independent. Assume the Social sciences list is missing one student's subdiscipline (the parent remains 10). The top-level sum still uses the printed parent of 10, so it is still 48, and the two-student gap remains. Conversely, if the Social sciences parent were 9 to match its list, the top-level sum would fall to 47 and the gap would widen to 3. The value that would reproduce N = 50 at the top level is a total of 50 across the printed rows, which requires two further students in rows that are not printed. No printed row or sentence identifies them.

Sensitivity values (all derived): top-level gap minus 2 at N = 50; Social sciences gap minus 1 against the parent 10; the percentage total 96 (derived from printed percentages, which leaves 4 percent unassigned, matching the 2 students). The printed values used are 50 (Methods and percentage denominators), 10, 11, 8, 13, 1, 2 and the percentages 20, 22, 16, 26, 2 and 4. No value was read from a figure image. No rounding slack was assumed.

## Falsification Checks & Alternative Explanations

Alternative denominator. The kernel was run with N = 50, which is the only denominator that reproduces all nine printed percentages (scan over 1 to 399). A denominator of 48 would give 23 percent for Life sciences (11 of 48 is 22.9), so it does not match the printed 22.

Declared exclusion. Setting the declared missing or excluded count to 2 at the top level would close the gap, and setting it to 1 for Social sciences would close that gap. The paper states no excluded or missing participants for Table 1. The value would be chosen from the same sum, so the test would pass by construction. It was not applied.

Unlisted subdisciplines. A missing subdiscipline would explain the Social sciences gap only if the list were incomplete. The table header says that the unbolded rows are the subdisciplines within each major, and the Life sciences and Engineering lists close their parents exactly. The list is therefore presented as complete. The top-level gap is not explained by this alternative, because it uses the printed parent value.

Double counting. A student with two majors would raise the row counts, not lower them, so double counting cannot produce a shortfall.

Multi-mention blocks in Tables 2 and 3. Sub-rows that sum above their parent are consistent with students appearing under more than one subcategory, as the caption's word "mentioned" indicates. These are not findings. Sub-rows that sum below their parent (International student, 11 of 12) are consistent with skipped answers, which the table caption attributes to self-disclosure that is not available for every student.

Tests not run. The paper reports no p values, test statistics or confidence intervals. No nhst, regression_consistency, grim or claim_consistency check was applicable. The item-count reconciliation is not deterministic from the printed text.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of the three printed tables and the interview counts in the body text. It does not assess the psychometric validity claims, the measurement model or the QuantCrit framing, none of which involves a printed statistic. The Supplemental Material was not retrieved, so any table or count that appears only there is outside this audit.

Both sealed findings are table arithmetic in a descriptive sample profile. Neither touches the paper's headline claims, and both are recorded with headline impact does_not_affect_headline and tier 2 (table arithmetic). The two unassigned students and the one-student Social sciences shortfall could reflect a printed-table omission or a typographical error, and the audit cannot tell which from the printed text. The audit does not infer either cause.
