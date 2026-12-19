# Audit Report: Current Approaches for Integrating Responsible and Ethical Conduct of Research (RECR) Education into Course-based Undergraduate Research Experiences: A National Assessment

- Work ID: `educ-pmc8715818`
- Track: `education-policy`
- DOI: `10.1187/cbe.20-08-0179`
- PMCID: `PMC8715818`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC8715818, retrieved from the NCBI eutils efetch endpoint with SHA-256 `ddd7dd1f5c57ab4d835c1425a286d9df49fc4c8305eba0a452c429f1f854d42f`, as recorded in `source_snapshot.json`. The study is a sequential mixed-methods report on responsible and ethical conduct of research (RECR) education in biology course-based undergraduate research experiences (CUREs). A national online survey produced 66 analyzable responses, and 13 survey participants then took part in semistructured phone interviews. The Methods report 113 initiated surveys, 44 excluded as incomplete, and three excluded for topic or course type, leaving the 66 retained responses. Data were collected from April 24, 2018 to August 8, 2018.

The PMC media manifest lists one supplementary file, cbe-20-ar38-s001.pdf (the survey instrument), which was not opened. The three figure images were not read. No value in this report comes from a figure.

## Audited Claims & Verbatim Quotes

The central audited statement is the sample description in the Results: "Participants ( N = 66) predominantly self-identified as white (79%) and female (70%; Table 1 )." Table 1 reports each demographic and CURE characteristic block as a count with a rounded percentage. The audit tests two things: whether the counts in each single-response block sum to the stated sample of 66, and whether each printed percentage matches its count at that denominator.

The Methods flow is quoted from the JATS text as: "A total of 113 surveys were initiated during the data acquisition period. Forty-four were incomplete with less than 20% of the questions answered and, therefore, were not included in our analysis. An additional three surveys were excluded." The retained-sample sentence reads "The remaining 66 surveys pertained to CUREs in the biological sciences". The arithmetic 113 minus 44 minus 3 equals 66, which reproduces. It is recorded here and was not sealed as a check.

The Table 1 blocks used as check sources are role of respondents, gender of respondents, academic level of the CURE, and average number of students per CURE section. Each block's verbatim quote is stored in its check in proof.json.

## Deterministic Forensic Verification

Table 1 has six row blocks. Four single-response blocks were run as denominator-conservation checks at N = 66 with zero declared missing or excluded responses: Role of respondents (7 rows, counts sum to 66), Gender (2 rows, sum 66), Academic level of the CURE (8 rows, sum 66), and Average number of students per section (5 rows, sum 66). All four pass, and all four are sealed as the substantive checks.

The Race and/or ethnicity block (5 rows, counts sum to 66) was not run as a conservation check, because its header does not state that its categories are mutually exclusive. The CURE topic block is labelled multi-select in its footnote. Its counts sum to 86 against 66, and it is not a partition, so it was not run.

Percentage recomputation: for the 27 percentage rows in the five single-response blocks (Role 7, Race 5, Gender 2, Academic level 8, Class size 5), each derived percentage was computed as count divided by 66, times 100. Printed values are the whole-number percentages in Table 1. Under the kernel tolerance for integer-printed percentages (2 times a half unit, or 1.0 point), a row flags only when the derived and printed values differ by more than 1.0 point. No audited row exceeds 1.0 point; the largest difference is 0.82 points. Twenty-one of the 27 rows match standard rounding exactly. The other six sit near a threshold and are listed below.

Interview tables: the 23 count-percentage pairs in Tables 2, 3, 4 and 5 (n = 13) were recomputed by hand as count divided by 13, times 100. Every printed integer matches standard rounding. These pairs were not sealed as checks, because interview responses are multi-coded and the rows are not partitions.

Rows run and sealed: four conservation checks run and four sealed. Percentage rows recomputed: 27. Interview rows recomputed: 23.

Rows that miss standard rounding or sit near the kernel threshold (difference of 0.45 point or more):

| Block | Row | Count | Derived (%) | Printed (%) | Difference (points) | Outcome |
|---|---|---|---|---|---|---|
| Role | Developer and instructor | 14 | 21.21 | 22 | 0.79 | within tolerance, not flagged |
| Academic level | Freshman | 12 | 18.18 | 19 | 0.82 | within tolerance, not flagged |
| Academic level | Junior | 3 | 4.55 | 4 | 0.55 | within tolerance, not flagged |
| Academic level | All levels | 3 | 4.55 | 4 | 0.55 | within tolerance, not flagged |
| Average class size | 26 to 30 | 3 | 4.55 | 4 | 0.55 | within tolerance, not flagged |
| Race (not run) | Multiracial/multiethnic or other | 3 | 4.55 | 4 | 0.55 | not run |
| Race (not run) | Prefer not to indicate | 1 | 1.52 | 2 | 0.48 | not run |

Discrepancies seen but not counted:

- The text says 43% of respondents' CUREs were open to freshmen. The Freshman (12), Freshman and sophomore (13) and All levels (3) rows sum to 28, which is 42.4% of 66. The text does not state which categories make up the 43%. The gap is 0.6 point, inside the tolerance. Not counted.
- Percentages attributed to Figures 1 to 3 in the Results were not checked, because their denominators are not printed in the text.
- The text percentages 58%, 18% and 24% (timing of RECR introduction) sum to 100 and match 38, 12 and 16 of 66 at standard rounding, but no denominator is printed. The 55% and 45% training split matches 36 and 30 of 66 on the same assumption. Neither was counted.
- The 76% reporting no assessment matches 50 of 66 (75.8%). The assessor percentages 50%, 44% and 38% match 8, 7 and 6 of the 16 assessors. These reproduce and were not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the path from the printed counts to the outcome. The counts in each sealed block sum exactly to 66, so the denominator reconciles. The printed percentages are then compared with the percentages derived from those counts under the kernel tolerance. Every sealed block passes the sum test, and no row exceeds the tolerance.

Counterfactual values. For the Developer and instructor row (printed 22%), no whole count out of 66 rounds to 22: a count of 14 gives 21.2% and a count of 15 gives 22.7%. For the Freshman row (printed 19%), no whole count rounds to 19: 12 gives 18.2% and 13 gives 19.7%. For the Junior and All levels rows (printed 4%), no whole count rounds to 4: 3 gives 4.5%, which rounds to 5, and 2 gives 3.0%. In these cells the printed value cannot be produced from any single corrected count at N = 66.

Alternative denominators. At N = 64, the Freshman row (12 of 64 = 18.75%) rounds to 19, but the Junior row (3 of 64 = 4.69%) rounds to 5, not 4. N = 64 and N = 65 were both tested, and neither reproduces all six near-threshold cells.

Sensitivity thresholds. Using the kernel rule (a row flags when the derived and printed values differ by more than 1.0 point), the Developer and instructor row would flag only if its printed value were 20 or lower, or 23 or higher. The Freshman row would flag only if its printed value were 17 or lower, or 20 or higher. For the 4.55% rows (Junior, All levels, and 26 to 30), a printed value of 3 or lower, or 6 or higher, would flag.

Rounding sums. The derived whole-number percentages of the Role block sum to 99, and those of the Academic level and Class size blocks sum to 101. The printed columns each sum to 100. This pattern is consistent with rounding adjusted to a total of 100, but the paper states no rounding convention. It is recorded as one possible explanation and is not asserted as a finding.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, a different subgroup denominator. The percentages were tested against the 66-respondent denominator stated in the Results. The alternatives tested (N = 64 and N = 65) do not reproduce every near-threshold cell, so no single alternative denominator accounts for the six rows.

Alternative explanation 2, overlapping categories. If respondents could be counted in more than one category within a block, the sums would exceed 66. The four sealed blocks sum to exactly 66, so overlap is not indicated in them. The CURE topic block is multi-select and sums to 86, but it is not used in any check.

Alternative explanation 3, duplicated rows. No whole-row duplication was found in Table 1. Rows that share a count, such as Senior and Junior and senior (both 10 (15)), differ in label and do not repeat a row.

Alternative explanation 4, undeclared missing responses. The sealed checks declare zero missing or excluded responses. The four blocks reconcile to 66 without any declared exclusion. The 47 exclusions in the survey flow (44 incomplete, three out of scope) occur before the 66 retained responses, so they do not change the Table 1 denominator.

Falsification outcome: the four sealed checks reconcile at N = 66 with zero declared exclusions. The near-threshold rows are within the kernel tolerance and are reported above without being counted as findings.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the Table 1 counts and percentages, the N = 66 sample statement, and the participant-flow arithmetic. It does not test the qualitative coding of the interviews, the reported Cohen's kappa (0.854), the figure values, the supplementary survey instrument, or whether the sample represents CUREs nationally. The paper itself cautions against overgeneralization. The sample is small, with 66 survey respondents and 13 interviewees. Interview percentages were checked only at integer rounding. The Race and CURE topic blocks were not used as conservation checks. The verdict recorded in proof.json is the outcome of the four sealed checks and is not a judgment of the study's conclusions.
