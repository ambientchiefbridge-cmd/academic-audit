# Audit Report: Why Students Struggle in Undergraduate Biology: Sources and Solutions

- Work ID: `educ-pmc9582825`
- Track: `education-policy`
- DOI: `10.1187/cbe.21-09-0289`
- PMCID: `PMC9582825`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc9582825` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9582825&retmode=xml` (SHA-256: `79366a3c66c1fbe455d18149b7dcc3df0c5a649a8144d0c0af7192f7691928cd`)

The paper reports a Qualtrics survey posted at the end of the semester to students in six sections of three introductory biology courses (Course 1 in Fall 2019; Courses 2 and 3 in Spring 2020) at one public university. The quantitative analysis used 960 responses, after five were removed from 965 received. The qualitative analysis used 707 responses. The body text and the single table (Table 1: section, instructor, semester, course, participating students, total students) were read in full. The six figures and the supplementary files were not retrieved, so no value was read from a figure image and no supplementary count was used.

## Audited Claims & Verbatim Quotes

The audited numbers are printed in four places:

1. The Methods and Results state that the enrolled population is 1453 students and that 965 survey responses were received. The text ties the enrolled population to "the cumulative six sections", which are the six rows of Table 1.
2. Table 1 prints participating students per section (205, 107, 135, 172, 137, 209) and total students per section (327, 159, 260, 237, 194, 376). The table has no total row.
3. The Results give the percentages of the 960 quantitative responses (253 did not encounter struggle, 26%; 707 did, 74%), of the 707 responses with struggle data (190 did not overcome, 27%; 515 overcame, 73%; 2 did not respond), of the 707 qualitative responses (560 struggled, 79%; 147 did not, 21%), and of the 560 who struggled (412 overcame, 74%; 148 did not, 26%).
4. The Limitations state 130 students with duplicate entries (260 of 965 entries). This is consistent with 130 students times two entries, derived.

Verbatim passages used as source locators in the bundle are the sentence "Of the 1453 students enrolled, we received 965 total survey responses" (Results, Methods), the Table 1 rows, and the sentence that ties the enrolled population to "the cumulative six sections".

## Deterministic Forensic Verification

Kernel rows run: 6. Rows that reproduce: 5. Rows that fail: 1. Rows sealed: 6. Both `supplement_conservation` rows use the same check on the two sibling columns of Table 1, so that no passing split is counted without its failing sibling.

| Check | Kernel and mode | Printed value | Derived value | Result |
|---|---|---|---|---|
| chk-1 | supplement_conservation, denominator_conservation | 1453 enrolled (text) | 1553 = 327 + 159 + 260 + 237 + 194 + 376 | Gap +100. Sealed as FINDING_CONFIRMED (SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY). |
| chk-2 | supplement_conservation, denominator_conservation | 965 survey responses (text) | 965 = 205 + 107 + 135 + 172 + 137 + 209 | Conserved. Sealed as REPRODUCED_CLEAN. |

Percentage rows (contingency, one row per sentence, sealed as REPRODUCED_CLEAN):

| Count of denominator | Derived percentage | Printed value | Result |
|---|---|---|---|
| 253 of 960 (printed 26%) | 26.35% | 26 | reproduces |
| 707 of 960 (printed 74%) | 73.65% | 74 | reproduces |
| 190 of 707 (printed 27%) | 26.87% | 27 | reproduces |
| 515 of 707 (printed 73%) | 72.84% | 73 | reproduces |
| 560 of 707 (printed 79%) | 79.21% | 79 | reproduces |
| 147 of 707 (printed 21%) | 20.79% | 21 | reproduces |
| 412 of 560 (printed 74%) | 73.57% | 74 | reproduces, 0.07 above the 73.5 boundary |
| 148 of 560 (printed 26%) | 26.43% | 26 | reproduces, 0.07 below the 26.5 boundary |

Additional sums: 253 + 707 = 960; 190 + 515 + 2 = 707; 560 + 147 = 707; 412 + 148 = 560. All reproduce.

Denominator check for the 707 struggle-data responses: with 705 as the denominator (excluding the two non-responses), 190 gives 26.95% (rounds to 27) and 515 gives 73.05% (rounds to 73). Both denominators pass, so the choice does not change the result.

Rows not sealed, with the reason for each:

- Figure 5A to 5D and Figure 6 percentages, and the Classroom Factors percentages in the Results (for example Fall 2019 not-overcome: 38.9%, 22.2%, 21.1%; Spring 2020 no-struggle: 52.6%, 7%, 22.8%). These have no printed denominator for each semester and category. Supplementary Table S3 holds those sample sizes and was not retrieved. A small common denominator fits each block (for example 90 and 180 for the Fall not-overcome values, and 57 for the Spring no-struggle values; derived). Such a fit shows only that the printed values are compatible with some denominator. It does not establish which denominator was used, so the rows are not sealed.
- Percentages computed over multi-code responses (Figures 5A, 5C and 6; the "Study Habits" and "Prior Biology" shares). A response can carry more than one code, so the shares are not a partition and the sums are not a test.
- Coder percent agreement (69.5% and 69.8%). The number of code decisions behind each figure is not printed.
- Model effects (3.7 and 3.6 points; 0.66, 0.25, 1.1 and 1.4 multipliers). The text prints no standard error, confidence interval, test statistic or p value. Model tables S4 to S11 were not retrieved. The estimate-versus-interval scan found no leads.
- Principal component share of 76%. With two standardized measures, the first component's share of variance is (1 + |r|) / 2 (derived). That gives |r| = 0.52, but no correlation is printed, so the share cannot be tested.
- Duplicate-entry counts. Methods and Limitations say 130 students had duplicate entries, while Results also report three students who took the survey twice within one semester. The Limitations sentence is scoped to entries "between semesters", so the two statements define different sets. No kernel test applies.
- Instructor count. The text refers to five instructors, with two co-teaching as one, giving four units. Table 1 prints four instructor identifiers (1, 2, 3, 4). This is consistent and was not sealed.
- Enrollment range. The text gives 159 to 376 students per section. These equal the minimum and maximum of the Table 1 total column (derived). Consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The gap is 1553 minus 1453, which is 100 (derived). All six section totals and the text total are integer counts, so the kernel's rounding tolerance for a count is zero and no bound applies. For the six printed section totals to sum to 1453, 100 fewer enrollments would have to be counted across them. The paper does not say which section, if any, was counted differently.

The enrollment total enters only the denominator of a response rate, which the paper does not print. As a sensitivity figure: 965 divided by 1453 gives 66.4%, and 965 divided by 1553 gives 62.1% (both derived). The two denominators differ by 4.3 percentage points. The analysed counts (960 quantitative and 707 qualitative responses) and the participating-student column do not depend on the enrollment total, and all the percentages checked reproduce regardless of it.

## Falsification Checks & Alternative Explanations

Required falsification fields for the sealed conservation finding were checked as follows. The Table 1 footnote (a) concerns variation in student response rates and gives no enrollment total. The Methods describe enrollment as "the six classes participating in this study", and the Results describe the enrolled population as "the cumulative six sections". Neither passage gives an exclusion or a withdrawal count.

Benign alternatives that the paper does not rule out, and what each would require:

1. Double enrollment. A student enrolled in two of the six sections (one in Fall 2019 and one in Spring 2020) would be counted in both section totals. The sum would then exceed the number of distinct students by the number of double enrollments. The discrepancy closes only if exactly 100 students were double-enrolled. The paper's own overlap rules that out: it states that 130 students took the survey in both Fall 2019 and Spring 2020 for different courses. Each of them was enrolled in two of the six sections, so at least 130 students were double-enrolled and the number of distinct students can be at most 1553 minus 130 = 1423 (derived). The printed 1453 is above that ceiling for distinct students and below the 1553 enrollments, so it matches neither way of counting.
2. Withdrawals between census and analysis. If the text counts students at the end of the term and Table 1 counts students at census, the difference would be 100 withdrawals. The paper does not describe such a change.
3. A printed total that was rounded or approximated. The text gives 1453 as an exact count, not an approximation, and the gap is larger than any rounding unit for integer counts.

The first alternative conflicts with the 130 repeat respondents the paper prints. The other two are not stated in the paper, and each requires a count the paper does not print. For that reason the kernel was not rerun with an inferred value in declared_missing_or_excluded; that would only restate the gap. The conservation finding therefore stays sealed.

For the four percentage rows, the rerun used the alternative denominator 705 for the 190 and 515 values, which passes both ways. No p values are printed in the paper's descriptive statistics, so no test-variant rerun applies.

## Limitations & Scope of Verdict

The verdict rests on printed numbers only: the text total of 1453 and the six Table 1 totals. It does not assess the paper's conclusions, its coding, or its regression models. The supplementary files (Tables S1 to S11 and Figures S1 to S2) and the figure images were not retrieved, so the per-semester and per-category percentages, and the model estimates, were not tested. The finding is confined to the enrollment denominator. It does not affect the 965 survey responses, the 960 quantitative responses, or the 707 qualitative responses, all of which are reproduced as printed.

Neither a retraction notice nor a correction was found in the cached source. The finding classification is FINDING_CONFIRMED with headline_finding_impact does_not_affect_headline and severity tier 2 (table arithmetic). The authors may clarify which of the two enrollment figures is correct.
